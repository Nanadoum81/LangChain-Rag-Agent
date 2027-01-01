"""Retrieval tests (key-free TF-IDF mode).

Each case asks a natural question about Lead Central's business and asserts
that the document which actually contains the answer is returned in the top
results. Expectations were verified against the real corpus — the source
document named here is the one a human would open to answer the question.
"""

import pytest

CASES = [
    # (question, expected source document)
    (
        "Which states have no public permit feed available?",
        "NATIONAL-FEED-SCAN.md",
    ),
    (
        "What permit data feed covers Hartford Connecticut?",
        "research-ct.md",
    ),
    (
        "How does the trucking vertical find brand-new motor carriers to sell as leads?",
        "vertical-trucking-motor-carriers.md",
    ),
    (
        "What is Lead Central and what businesses are under it?",
        "lead-central-overview.txt",
    ),
    (
        "Does New York City publish building permit data and through what system?",
        "research-ny.md",
    ),
    (
        "Which permit feeds exist in Texas and Oklahoma?",
        "national-texas-oklahoma.md",
    ),
    (
        "What signals identify real estate investors from public records?",
        "vertical-real-estate-investor-signals.md",
    ),
    (
        "How would Lead Central expand into the auto vertical?",
        "AUTO-VERTICAL-FEED-MAP.md",
    ),
    (
        "What new business formation records can be used as leads?",
        "vertical-new-business-formations.md",
    ),
    (
        "Which Great Lakes cities publish building permit data?",
        "national-great-lakes.md",
    ),
    (
        "What permit feeds are available in California cities?",
        "national-california.md",
    ),
]


@pytest.mark.parametrize("question,expected_source", CASES)
def test_expected_source_in_top_results(rag, question, expected_source):
    hits = rag.retrieve(question, k=4)
    sources = [h["source"] for h in hits]
    assert expected_source in sources, (
        f"expected {expected_source} in top-4 for {question!r}, got {sources}"
    )


@pytest.mark.parametrize(
    "question,expected_source",
    [CASES[0], CASES[2], CASES[5], CASES[7], CASES[9]],
)
def test_flagship_questions_rank_source_first(rag, question, expected_source):
    hits = rag.retrieve(question, k=4)
    assert hits[0]["source"] == expected_source


def test_hits_carry_citations(rag):
    hits = rag.retrieve("Which permit feeds exist in Texas and Oklahoma?", k=4)
    assert hits, "expected at least one hit"
    for hit in hits:
        assert hit["source"].endswith((".md", ".txt"))
        assert "section" in hit
        assert 0.0 <= hit["score"] <= 1.0
        assert len(hit["text"]) > 50
