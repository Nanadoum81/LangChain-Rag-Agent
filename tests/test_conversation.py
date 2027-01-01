"""Conversation-memory tests: multi-turn sessions where a follow-up
resolves against the prior turn, with citations on every answer.

The exchange used throughout:
  Turn 1: "Which states have no public permit feed available?"
  Turn 2: "What about Texas?"
Turn 2 alone is context-free; with the turn-1 history the agent must keep
the follow-up's own subject (Texas) on top — plain query concatenation
fails this (the longer first question swamps it and the no-feed document
wins), which is the defect the two-ranking merge in retrieve() prevents.
"""

import json
import threading
import urllib.request
from http.server import ThreadingHTTPServer

import server as server_module

Q1 = "Which states have no public permit feed available?"
Q2 = "What about Texas?"


def test_followup_resolves_against_prior_turn(rag):
    first = rag.ask(Q1, k=4)
    assert first["sources"][0]["source"] == "NATIONAL-FEED-SCAN.md"

    history = [{"question": Q1, "answer": first["answer"]}]
    follow = rag.ask(Q2, k=4, history=history)
    # The follow-up's subject leads, not the prior turn's document.
    assert follow["sources"][0]["source"] == "national-texas-oklahoma.md"
    # Citations on every answer, follow-ups included.
    assert follow["sources"], "follow-up answers must cite sources"
    assert "[1]" in follow["answer"]
    assert "national-texas-oklahoma.md" in follow["answer"]


def test_followup_sources_match_retrieval_with_history(rag):
    first = rag.ask(Q1, k=4)
    history = [{"question": Q1, "answer": first["answer"]}]
    result = rag.ask(Q2, k=3, history=history)
    hits = rag.retrieve(Q2, k=3, history=history)
    assert [s["source"] for s in result["sources"]] == [h["source"] for h in hits]


def _post(port, path, payload):
    req = urllib.request.Request(
        f"http://127.0.0.1:{port}{path}",
        data=json.dumps(payload).encode(),
        headers={"Content-Type": "application/json"},
    )
    with urllib.request.urlopen(req) as resp:
        return json.loads(resp.read())


def test_server_session_flow(rag):
    server_module.RAG = rag
    server_module.SESSIONS.clear()
    httpd = ThreadingHTTPServer(("127.0.0.1", 0), server_module.Handler)
    port = httpd.server_address[1]
    thread = threading.Thread(target=httpd.serve_forever, daemon=True)
    thread.start()
    try:
        first = _post(port, "/ask", {"question": Q1})
        assert first["turn"] == 1
        session_id = first["session_id"]
        assert session_id

        follow = _post(port, "/ask", {"question": Q2, "session_id": session_id})
        assert follow["turn"] == 2
        assert follow["session_id"] == session_id
        assert follow["sources"][0]["source"] == "national-texas-oklahoma.md"

        # A different session does not inherit the conversation.
        other = _post(port, "/ask", {"question": Q2})
        assert other["turn"] == 1
        assert other["session_id"] != session_id

        reset = _post(port, "/reset", {"session_id": session_id})
        assert reset["turn"] == 0
        again = _post(port, "/ask", {"question": Q2, "session_id": session_id})
        assert again["turn"] == 1
    finally:
        httpd.shutdown()
