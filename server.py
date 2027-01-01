#!/usr/bin/env python3
"""HTTP server for the Lead Central RAG agent (stdlib only, no web framework).

Endpoints:
    GET  /            -> the ask page (ask.html)
    GET  /health      -> {"status": "ok", "mode": ..., "chunks": n}
    GET  /ask?q=...   -> JSON answer
    POST /ask         -> JSON {"question": "...", "k": 4} -> JSON answer

Answer JSON: {"question", "mode", "answer", "sources": [{source, section, score}]}

Run:  python server.py            (port 8000, or $PORT)
"""

import json
import os
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import parse_qs, urlparse

from rag import LeadCentralRAG

BASE_DIR = Path(__file__).resolve().parent
RAG = LeadCentralRAG()


class Handler(BaseHTTPRequestHandler):
    def _send_json(self, payload: dict, status: int = 200):
        body = json.dumps(payload).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def _answer(self, question: str, k: int):
        if not question.strip():
            self._send_json({"error": "question is required"}, status=400)
            return
        self._send_json(RAG.ask(question, k=k))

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

    def do_POST(self):
        parsed = urlparse(self.path)
        if parsed.path != "/ask":
            self._send_json({"error": "not found"}, status=404)
            return
        length = int(self.headers.get("Content-Length") or 0)
        try:
            payload = json.loads(self.rfile.read(length) or b"{}")
        except json.JSONDecodeError:
            self._send_json({"error": "invalid JSON body"}, status=400)
            return
        self._answer(str(payload.get("question", "")), int(payload.get("k", 4)))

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
