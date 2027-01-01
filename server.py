#!/usr/bin/env python3
"""HTTP server for the Lead Central RAG agent (stdlib only, no web framework).

Endpoints:
    GET  /            -> the ask page (ask.html)
    GET  /health      -> {"status": "ok", "mode": ..., "chunks": n}
    GET  /ask?q=...   -> JSON answer (stateless)
    POST /ask         -> JSON {"question": "...", "k": 4, "session_id": ...}
                         -> JSON answer. Conversation memory: omit
                         session_id to start a session (the response carries
                         one); send it back to continue the conversation —
                         follow-ups resolve against prior turns and every
                         answer keeps its citations.
    POST /reset       -> JSON {"session_id": ...} -> clears that session
    POST /transcribe  -> JSON {"audio_base64": ...} -> {"transcript": ...}
                         (Deepgram via the custom.deepgram connector)
    POST /speak       -> JSON {"text": ...} -> {"audio_base64": ..., "content_type"}
                         (ElevenLabs via the elevenlabs connector)

Answer JSON: {"question", "mode", "answer", "sources": [{source, section, score}]}
Session answers add {"session_id", "turn"}.

Run:  python server.py            (port 8000, or $PORT)
"""

import base64
import json
import os
import threading
import uuid
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import parse_qs, urlparse

import livedata
import voice
from rag import LeadCentralRAG

BASE_DIR = Path(__file__).resolve().parent
RAG = LeadCentralRAG()

# In-memory conversation sessions: session_id -> [{"question", "answer"}].
# Local-server state only; a restart starts every conversation fresh.
SESSIONS: dict[str, list[dict]] = {}
SESSIONS_LOCK = threading.Lock()
MAX_TURNS_KEPT = 20


class Handler(BaseHTTPRequestHandler):
    def _send_json(self, payload: dict, status: int = 200):
        body = json.dumps(payload).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def _answer(self, question: str, k: int, session_id: str | None = None):
        if not question.strip():
            self._send_json({"error": "question is required"}, status=400)
            return
        # Live-data questions (pricing, run counts) are answered from the
        # records themselves, not the corpus; everything else goes to RAG.
        live = livedata.try_answer(question)
        if session_id is None:
            self._send_json(live if live is not None else RAG.ask(question, k=k))
            return
        with SESSIONS_LOCK:
            history = list(SESSIONS.get(session_id, []))
        result = (
            live
            if live is not None
            else RAG.ask(question, k=k, history=history or None)
        )
        with SESSIONS_LOCK:
            turns = SESSIONS.setdefault(session_id, [])
            turns.append({"question": question, "answer": result["answer"]})
            del turns[:-MAX_TURNS_KEPT]
            turn_no = len(turns)
        self._send_json({**result, "session_id": session_id, "turn": turn_no})

    def do_GET(self):
        parsed = urlparse(self.path)
        if parsed.path == "/":
            html = (BASE_DIR / "ask.html").read_bytes()
            self.send_response(200)
            self.send_header("Content-Type", "text/html; charset=utf-8")
            self.send_header("Content-Length", str(len(html)))
            self.end_headers()
            self.wfile.write(html)
        elif parsed.path == "/health":
            RAG.ensure_index()
            self._send_json(
                {"status": "ok", "mode": RAG.mode, "chunks": RAG.chunk_count}
            )
        elif parsed.path == "/ask":
            params = parse_qs(parsed.query)
            question = params.get("q", [""])[0]
            k = int(params.get("k", ["4"])[0])
            self._answer(question, k)
        else:
            self._send_json({"error": "not found"}, status=404)

    def _transcribe(self, payload: dict):
        try:
            audio = base64.b64decode(payload.get("audio_base64", ""), validate=True)
        except (ValueError, TypeError):
            self._send_json({"error": "audio_base64 is not valid base64"}, status=400)
            return
        if not audio:
            self._send_json({"error": "audio is required"}, status=400)
            return
        try:
            transcript = voice.transcribe(
                audio, str(payload.get("content_type", "audio/webm"))
            )
        except voice.VoiceError as exc:
            self._send_json({"error": str(exc)}, status=502)
            return
        self._send_json({"transcript": transcript})

    def _speak(self, payload: dict):
        text = str(payload.get("text", "")).strip()
        if not text:
            self._send_json({"error": "text is required"}, status=400)
            return
        try:
            audio = voice.speak(text[:800])
        except voice.VoiceError as exc:
            self._send_json({"error": str(exc)}, status=502)
            return
        self._send_json(
            {
                "audio_base64": base64.b64encode(audio).decode("ascii"),
                "content_type": "audio/mpeg",
            }
        )

    def do_POST(self):
        parsed = urlparse(self.path)
        if parsed.path not in {"/ask", "/reset", "/transcribe", "/speak"}:
            self._send_json({"error": "not found"}, status=404)
            return
        length = int(self.headers.get("Content-Length") or 0)
        try:
            payload = json.loads(self.rfile.read(length) or b"{}")
        except json.JSONDecodeError:
            self._send_json({"error": "invalid JSON body"}, status=400)
            return
        if parsed.path == "/transcribe":
            self._transcribe(payload)
            return
        if parsed.path == "/speak":
            self._speak(payload)
            return
        if parsed.path == "/reset":
            session_id = str(payload.get("session_id", ""))
            with SESSIONS_LOCK:
                SESSIONS.pop(session_id, None)
            self._send_json({"session_id": session_id, "turn": 0})
            return
        session_id = payload.get("session_id") or uuid.uuid4().hex
        self._answer(
            str(payload.get("question", "")),
            int(payload.get("k", 4)),
            session_id=str(session_id),
        )

    def log_message(self, *args):  # keep stdout clean
        pass


def main():
    port = int(os.environ.get("PORT", "8000"))
    RAG.ensure_index()
    print(
        f"Lead Central RAG server on http://localhost:{port} "
        f"(mode={RAG.mode}, chunks={RAG.chunk_count})"
    )
    ThreadingHTTPServer(("0.0.0.0", port), Handler).serve_forever()


if __name__ == "__main__":
    main()
