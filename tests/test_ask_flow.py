"""Ask-flow tests: the full question -> answer path in extractive mode,
plus the HTTP server surface. All key-free."""

import json
import threading
import urllib.request
from http.server import ThreadingHTTPServer

import server as server_module


def test_mode_is_tfidf_without_api_key():
    from rag import LeadCentralRAG

    assert LeadCentralRAG(mode="auto").mode == "tfidf"


def test_ask_returns_extractive_answer_with_citations(rag):
    result = rag.ask("Which permit feeds exist in Texas and Oklahoma?", k=4)
    assert result["mode"] == "extractive"
    assert result["sources"], "extractive answers must cite sources"
    assert result["sources"][0]["source"] == "national-texas-oklahoma.md"
    # The extractive answer is verbatim passages with bracket citations —
    # it must reference the sources it returns, never generated prose.
    assert "[1]" in result["answer"]
    assert "national-texas-oklahoma.md" in result["answer"]


def test_ask_sources_match_retrieval(rag):
    question = "How does the trucking vertical find brand-new motor carriers?"
    result = rag.ask(question, k=3)
    hits = rag.retrieve(question, k=3)
    assert [s["source"] for s in result["sources"]] == [h["source"] for h in hits]


def test_server_health_and_ask(rag):
    server_module.RAG = rag  # point the HTTP layer at the test index
    httpd = ThreadingHTTPServer(("127.0.0.1", 0), server_module.Handler)
    port = httpd.server_address[1]
    thread = threading.Thread(target=httpd.serve_forever, daemon=True)
    thread.start()
    try:
        with urllib.request.urlopen(f"http://127.0.0.1:{port}/health") as resp:
            health = json.loads(resp.read())
        assert health["status"] == "ok"
        assert health["mode"] == "tfidf"
        assert health["chunks"] > 0

        body = json.dumps(
            {"question": "What is Lead Central and what businesses are under it?"}
        ).encode()
        req = urllib.request.Request(
            f"http://127.0.0.1:{port}/ask",
            data=body,
            headers={"Content-Type": "application/json"},
        )
        with urllib.request.urlopen(req) as resp:
            payload = json.loads(resp.read())
        assert payload["mode"] == "extractive"
        assert payload["sources"][0]["source"] == "lead-central-overview.txt"

        with urllib.request.urlopen(f"http://127.0.0.1:{port}/") as resp:
            html = resp.read().decode()
        assert "Ask the Feed Research" in html
    finally:
        httpd.shutdown()
