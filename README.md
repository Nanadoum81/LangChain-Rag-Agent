# Lead Central RAG Agent

A retrieval-augmented generation (RAG) agent over Lead Central's own
research: the national permit-feed maps, the regional feed research, and the
vertical scopes for the lead businesses Lead Central runs. Ask it a question
about permit-data coverage or lead verticals and it answers **from those
documents, with citations** (document name + section) — it does not answer
from general knowledge.

Built by Emmanuel Nanadoum as Forward Deployed Engineer proof work
(Build 8 of the FDE sprint): a real, tested LangChain pipeline, not a demo
mock-up.

## Architecture

```
corpus/*.md ──► load ──► chunk ──► embed ──► FAISS index ──► retrieve ──► answer
              (25 docs)  (header-   (TF-IDF or   (persisted    (hybrid:      (generative
                          aware +    OpenAI)      to disk)      vector +     or extractive,
                          size split)                           BM25, RRF)   with citations)
```

1. **Load** — every Markdown/text document in `corpus/` (Lead Central's own
   feed maps, research notes, and vertical scopes; see `corpus/SOURCES.md`).
2. **Chunk** — Markdown is split on its headers first, so each chunk keeps
   the section it came from (that section becomes part of the citation),
   then size-split at 1,000 characters with 150 overlap. Degenerate
   symbol-only fragments are dropped: they embed to the zero vector, which
   sits at distance 1.0 from every query and poisons L2 retrieval.
3. **Embed** — two interchangeable embedding backends (see Modes below).
   Each chunk is embedded with its document name and section prepended, so
   title terms pull their weight; the stored text stays the original
   passage.
4. **Store** — a FAISS index (`IndexFlatL2`), persisted to `index/` with
   `save_local` / `load_local`.
5. **Retrieve** — hybrid: the FAISS vector ranking and a BM25 keyword
   ranking are fused with Reciprocal Rank Fusion. This matters here — the
   feed maps are table-heavy, and a city name can be diluted inside a long
   chunk's vector while BM25 still ranks that chunk on the exact term.
6. **Answer** — generative when an LLM is configured, extractive when it
   isn't. Either way, every answer carries its sources.

Current build: **25 documents → 933 chunks** in the persisted index.

## Modes — it runs with NO API key

| Mode | Embeddings | Answering | When |
|---|---|---|---|
| `tfidf` (fallback) | scikit-learn TF-IDF as a LangChain `Embeddings` model | **Extractive**: top passages returned verbatim with citations | No `OPENAI_API_KEY` set |
| `openai` | OpenAI `text-embedding-3-small` | **Generative**: `gpt-4o-mini` answers using only the retrieved passages, citing them as [1], [2], … | `OPENAI_API_KEY` set |
| `auto` (default) | OpenAI if a key is present, TF-IDF otherwise | Follows the backend | — |

The fallback is a design feature, not a degraded demo: in extractive mode
**no text is generated, so no answer can be fabricated** — you get the exact
passages the retrieval found, labeled with their sources. Force a mode with
`RAG_MODE=tfidf|openai|auto` or `--mode`.

## Run it

```bash
python -m venv .venv && .venv/bin/pip install -r requirements.txt

# Build the index (once, or after changing the corpus)
.venv/bin/python ask.py --build

# Ask from the terminal
.venv/bin/python ask.py "Which states have no public permit feed available?"
.venv/bin/python ask.py --k 6 "How does the trucking vertical find brand-new motor carriers?"

# Or serve it (ask page + JSON API, stdlib HTTP only)
.venv/bin/python server.py          # http://localhost:8000
curl -X POST localhost:8000/ask -H 'Content-Type: application/json' \
     -d '{"question": "Which permit feeds exist in Texas and Oklahoma?"}'
```

Endpoints: `GET /` (ask page), `GET /health`, `GET /ask?q=…`,
`POST /ask {"question": "…", "k": 4}`. Answers return
`{question, mode, answer, sources: [{source, section, score}]}`.

**Conversation memory:** send a `session_id` with `POST /ask` (omit it to
start a session — the response carries one) and follow-ups resolve against
prior turns; `POST /reset {"session_id"}` clears a session. The CLI has
the same memory in-process: `python ask.py --chat`.

**Live data:** pricing questions are answered from the adopted pricing
sheet and run questions ("how many leads went out this morning?") from
the Permit Central automation logs — see `livedata.py`. Those answers
carry `mode: "live-data"` and name their record source and date.

**Voice:** `POST /transcribe {"audio_base64"}` (Deepgram, via the
custom.deepgram connector) and `POST /speak {"text"}` (ElevenLabs, via
the elevenlabs connector); the ask page has a mic button and a
speak-answers toggle. As of Jan 1, 2027 the Deepgram connector's stored
credential is rejected by Deepgram (401), so transcription surfaces that
error until the connection is re-registered; TTS is verified end-to-end.
See `voice.py` and CASE-STUDY.md.

### Enable the LLM mode

```bash
export OPENAI_API_KEY=sk-…
.venv/bin/python ask.py --build     # rebuild: embeddings backend changes
.venv/bin/python ask.py "…"
```

(Rebuilding matters: the persisted FAISS index holds vectors from whichever
embedding backend built it.)

## Example questions — and the source each should hit

Verified against the bundled corpus in TF-IDF mode (the test suite asserts
these):

| Question | Expected top source |
|---|---|
| Which states have no public permit feed available? | `NATIONAL-FEED-SCAN.md` |
| What permit data feed covers Hartford, Connecticut? | `research-ct.md` |
| How does the trucking vertical find brand-new motor carriers to sell as leads? | `vertical-trucking-motor-carriers.md` |
| Which permit feeds exist in Texas and Oklahoma? | `national-texas-oklahoma.md` |
| How would Lead Central expand into the auto vertical? | `AUTO-VERTICAL-FEED-MAP.md` |

## Tests

```bash
.venv/bin/python -m pytest tests/ -q     # 34 tests, all key-free
```

- `tests/test_retrieval.py` — 11 natural questions; the document that
  actually contains the answer must appear in the top results (plus
  rank-#1 assertions for five flagship questions, and citation-shape
  checks).
- `tests/test_ask_flow.py` — mode selection without a key, the extractive
  ask flow end to end, and the HTTP server (`/health`, `/ask`, ask page).
- `tests/test_conversation.py` — multi-turn sessions: a follow-up
  ("What about Texas?") resolving against the prior turn, at the agent
  level and through the HTTP session flow.
- `tests/test_livedata.py` — pricing parsed from the adopted sheet
  (never the superseded draft figures) and run counts aggregated from
  fixture automation logs; missing data answers honestly.
- `tests/test_voice.py` — the `/transcribe` and `/speak` HTTP wiring
  with connector calls stubbed, so the suite stays offline.

## Known limitation

In the key-free TF-IDF mode, a fact buried in a single row of a very large
table (for example one city's row inside a 25-city regional table) can rank
below prose chunks that repeat the question's generic terms — retrieval is
lexical, not semantic. The hybrid BM25 fusion narrows this a lot; the
OpenAI embedding mode closes it. This is stated plainly because the agent's
job is citing what it actually found.

## Layout

```
rag.py        the pipeline: load/chunk/embed/store/retrieve/answer
livedata.py   live answers: adopted pricing sheet + automation run logs
voice.py      Deepgram STT / ElevenLabs TTS via Emmanuel's connectors
ask.py        CLI (single-shot + --chat conversation mode)
server.py     HTTP server (/ask API + sessions + voice + ask page)
ask.html      the ask page (conversation memory, mic, spoken answers)
widget/       embeddable chat widget (code; needs the server hosted —
              see widget/README.md)
corpus/       Lead Central's documents (sanitized: no pricing,
              credentials, personal data, or lead records — see SOURCES.md)
tests/        pytest suite (key-free)
index/        built FAISS index (generated, git-ignored)
```
