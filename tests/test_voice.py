"""Voice endpoint tests: the HTTP wiring for /transcribe and /speak with
the connector calls monkeypatched out — the suite stays key-free and
offline. The live connector exercises are recorded in CASE-STUDY.md
(ElevenLabs TTS verified end-to-end Jan 1, 2027; Deepgram STT blocked on
the connector's rejected stored credential, also Jan 1, 2027)."""

import base64
import json
import threading
import urllib.error
import urllib.request
from http.server import ThreadingHTTPServer

import pytest

import server as server_module
import voice


@pytest.fixture()
def port(rag):
    server_module.RAG = rag
    httpd = ThreadingHTTPServer(("127.0.0.1", 0), server_module.Handler)
    thread = threading.Thread(target=httpd.serve_forever, daemon=True)
    thread.start()
    yield httpd.server_address[1]
    httpd.shutdown()


def _post(port, path, payload):
    req = urllib.request.Request(
        f"http://127.0.0.1:{port}{path}",
        data=json.dumps(payload).encode(),
        headers={"Content-Type": "application/json"},
    )
    try:
        with urllib.request.urlopen(req) as resp:
            return resp.status, json.loads(resp.read())
    except urllib.error.HTTPError as exc:
        return exc.code, json.loads(exc.read())


def test_transcribe_endpoint(port, monkeypatch):
    monkeypatch.setattr(
        voice, "transcribe", lambda audio, ct="audio/webm": "what about texas"
    )
    status, payload = _post(
        port,
        "/transcribe",
        {"audio_base64": base64.b64encode(b"fake-audio").decode()},
    )
    assert status == 200
    assert payload["transcript"] == "what about texas"


def test_transcribe_provider_error_surfaces(port, monkeypatch):
    def boom(audio, ct="audio/webm"):
        raise voice.VoiceError("Deepgram transcription failed: HTTP 401")

    monkeypatch.setattr(voice, "transcribe", boom)
    status, payload = _post(
        port,
        "/transcribe",
        {"audio_base64": base64.b64encode(b"fake-audio").decode()},
    )
    assert status == 502
    assert "401" in payload["error"]


def test_transcribe_rejects_bad_audio(port):
    status, payload = _post(port, "/transcribe", {"audio_base64": "!!!not-b64!!!"})
    assert status == 400


def test_speak_endpoint(port, monkeypatch):
    monkeypatch.setattr(voice, "speak", lambda text: b"\xff\xfbmp3bytes")
    status, payload = _post(port, "/speak", {"text": "Lead Central delivers leads."})
    assert status == 200
    assert payload["content_type"] == "audio/mpeg"
    assert base64.b64decode(payload["audio_base64"]) == b"\xff\xfbmp3bytes"


def test_speak_requires_text(port):
    status, payload = _post(port, "/speak", {"text": "  "})
    assert status == 400
