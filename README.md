# LangChain RAG Agent

A retrieval-augmented generation (RAG) agent built with LangChain. It answers
questions about a business from a local knowledge base — grounded in the source
documents, with citations — and can look up leads in a CRM-style JSON store.

Built as a Forward Deployed Engineer portfolio project: the pattern a business
actually needs (answer from *our* facts, cite the source, never invent) rather
than a chat demo.

## What it does

- Loads a Markdown knowledge base (`kb/`), splits it into chunks with source
  metadata, embeds it, and stores it in an in-memory vector store.
- `answer_question()` retrieves the most relevant chunks and returns a grounded
  answer plus the list of sources it used.
- Exposes two agent tools:
  - `search_knowledge_base` — semantic search over the knowledge base
  - `lookup_lead` — exact lookup of a lead by business name in `leads.json`
- Runs fully offline with no API key: a TF-IDF embedding fallback answers
  extractively (returns the best-matching passage + sources). Set
  `OPENAI_API_KEY` and it switches to OpenAI embeddings + a LangChain agent
  (`create_agent`) for composed answers.

## Sample output (offline mode, real run)

```
Q: What does the free audit cover?
A: # The Free Website Audit

Blair Digital Studios offers a free website and lead-handling audit for local
service businesses.
...
Sources: audit.md, booking.md

Q: How do I book an audit call?
A: ... Nova, Blair Digital Studios' AI receptionist, answers calls to Blair
around the clock and can book the audit call directly into the calendar
during the conversation. ...
Sources: audit.md, booking.md
```

## Run it

```bash
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
python rag_agent.py --demo            # offline demo Q&A
python rag_agent.py --ask "What services does Blair offer?"
```

With an OpenAI key, the full agent path is available:

```bash
export OPENAI_API_KEY=sk-...
python -c "from rag_agent import ask_agent; print(ask_agent('What does the audit cover?'))"
```

## Tests

```bash
python -m pytest tests/ -q
```

5 tests: knowledge-base loading, retrieval relevance, grounded answer +
sources, lead lookup hit/miss. The `leads.json` data is fictional sample data.

## Stack

Python · LangChain (`langchain-core`, `langchain-openai`,
`langchain-text-splitters`) · scikit-learn-style TF-IDF fallback via numpy ·
pytest
