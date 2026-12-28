"""Pipeline tests — run fully offline on FakeEmbeddings, no API key needed."""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent))

from rag_agent import answer_question, build_store, load_kb, lookup_lead


def test_kb_loads_with_sources():
    docs = load_kb()
    assert len(docs) >= 4
    assert {d.metadata["source"] for d in docs} == {
        "audit.md",
        "booking.md",
        "contact.md",
        "services.md",
    }


def test_retrieval_finds_audit_chunk_for_audit_question():
    store = build_store()
    hits = store.similarity_search("What does the free audit cover?", k=3)
    assert hits, "retrieval returned nothing"
    assert any("audit" in h.page_content.lower() for h in hits)


def test_answer_is_grounded_and_cites_sources():
    store = build_store()
    result = answer_question("How do I book an audit call?", store)
    assert result["sources"], "answer carried no sources"
    assert set(result["sources"]) <= {"audit.md", "booking.md", "contact.md", "services.md"}
    assert "Sources:" in result["answer"]


def test_lookup_lead_by_business_and_contact():
    by_business = json.loads(lookup_lead.invoke({"name": "Summit Ridge"}))
    assert by_business["status"] == "call_booked"
    by_contact = json.loads(lookup_lead.invoke({"name": "Priya Nair"}))
    assert by_contact["name"] == "Sonoran Breeze HVAC"


def test_lookup_lead_unknown_name():
    assert "No lead found" in lookup_lead.invoke({"name": "Nonexistent Co"})
