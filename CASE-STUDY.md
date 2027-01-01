# Case Study — Lead Central RAG Agent: a retrieval layer over Lead Central's own research

**Deployed by:** Emmanuel Nanadoum (Blair Digital Studios)
**Status:** Built and tested — CLI and HTTP server running locally; 34 of 34 tests passing. Elevated Jan 1, 2027 from an answer engine into an interactive agent — conversation memory, live-data answers, voice in/out, embeddable widget — see "The elevation" below for what is live where (the one earlier test failure is documented below, with its fix)
**Code:** https://github.com/Nanadoum81/LangChain-Rag-Agent

## Problem

Lead Central's competitive advantage is research: a verified map of which
public permit-data feeds exist across the United States — which cities and
states publish them, through what system, at what volume — plus the scoped
plans for six additional lead verticals. That knowledge lives in 25 Markdown
documents: two national feed maps, thirteen regional research files, seven
vertical scopes, an auto-vertical feed map, a state expansion plan, and a
product overview.

Twenty-five documents is too many to re-read every time a question comes up,
and too valuable to answer from memory. The failure mode of a general-purpose
chatbot here is specific and dangerous: it will answer a question about, say,
Connecticut permit data from general knowledge — plausibly, confidently, and
without any way to check it against the research that was actually done.

The problem: put a question-answering layer over the research itself, so
every answer is retrieved from those documents and carries its source —
document name and section — and so the system, when it has no language model
available, returns the passages it found instead of inventing prose.

## What was deployed

A LangChain retrieval-augmented generation (RAG) pipeline in Python over the
25-document corpus, with two interfaces and no required API key:

- **CLI** (`ask.py`) — build the index, then ask questions from the terminal
- **HTTP server** (`server.py`) — stdlib HTTP only: an ask page plus a JSON
  API (`GET /health`, `GET /ask?q=…`, `POST /ask`), returning
  `{question, mode, answer, sources: [{source, section, score}]}`

### Architecture

```
LOAD        Every document in corpus/ — Lead Central's own feed maps,
            regional research, and vertical scopes (25 documents; see
            corpus/SOURCES.md for provenance).
   ↓
CHUNK       Markdown is split on its headers first, so each chunk keeps
            the section it came from — that section becomes part of the
            citation — then size-split at 1,000 characters with 150
            overlap. Degenerate symbol-only fragments are dropped: they
            embed to the zero vector, sit at distance 1.0 from every
            query, and poison L2 retrieval.
   ↓
EMBED       Two interchangeable backends. No API key: scikit-learn TF-IDF
            wrapped as a LangChain Embeddings model. Key present: OpenAI
            text-embedding-3-small. Each chunk is embedded with its
            document name and section prepended, so title terms pull
            their weight; the stored text stays the original passage.
   ↓
STORE       A FAISS index (IndexFlatL2), persisted to index/ with
            save_local / load_local. Current build: 933 chunks.
   ↓
RETRIEVE    Hybrid: the FAISS vector ranking and a BM25 keyword ranking
            are fused with Reciprocal Rank Fusion. This matters here —
            the feed maps are table-heavy, and a city name can be diluted
            inside a long chunk's vector while BM25 still ranks that
            chunk on the exact term.
   ↓
ANSWER      Generative when an LLM is configured (gpt-4o-mini, answering
            only from the retrieved passages, citing them as [1], [2], …).
            Extractive when it isn't: the top passages returned verbatim
            with their citations. In extractive mode no text is
            generated, so no answer can be fabricated.
```

### The corpus

Twenty-five of Lead Central's own documents, bundled into `corpus/` so the
agent is self-contained: the Eastern Seaboard and national feed maps (2),
the regional research notes behind them (13 — New York, Connecticut,
Mid-Atlantic & New England, the Southeast, California, the Great Lakes,
Hawaii, the Midwest, the Mountain states, the Pacific Northwest, the South
Plains, Texas & Oklahoma, and feed concentration), the vertical scopes (7 —
trucking / new motor carriers, new business formations, real-estate investor
signals, movers / life events, legal / court filings, solar interconnection,
plus the summary), the auto-vertical feed map (1), the Connecticut expansion
plan (1), and the Lead Central overview (1).

Before bundling, the corpus was sanitized: every monetary figure, email
address, and phone number in the source research was replaced with a
placeholder (`[amount]`, `[email]`, `[phone]`). The index contains research
knowledge only — no pricing, no credentials, no personal data, and no lead
records.

## Verified metrics

Every number below is taken from the project's own files or from a test run
executed against this build — paths given so any reader can check them.

| Metric | Value | Source |
|---|---|---|
| Corpus | **25 documents** (26 files in `corpus/`, incl. the `SOURCES.md` manifest) | `corpus/` listing |
| Index size | **933 chunks** | `index/meta.json` (`chunks: 933`, mode `tfidf`) |
| Chunking | Header-aware split, then **1,000 chars / 150 overlap** | `rag.py` |
| Retrieval tests | **17 tests** — 11 expected-source-in-top-results, 5 flagship rank-#1, citation shape — **all passing** | `tests/test_retrieval.py`, run Jan 1, 2027 |
| Ask-flow tests | **4 tests — all passing** (one previously failed; see Failure handling) | `tests/test_ask_flow.py`, run Jan 1, 2027 |
| Conversation tests | **3 tests — all passing**: a follow-up ("What about Texas?") resolving against the prior turn at the agent level and through the HTTP session flow, session isolation, reset | `tests/test_conversation.py`, run Jan 1, 2027 |
| Live-data tests | **5 tests — all passing**: pricing parsed from the adopted sheet (the superseded draft figures asserted absent), run counts aggregated from fixture logs, missing data answered honestly | `tests/test_livedata.py`, run Jan 1, 2027 |
| Voice tests | **5 tests — all passing**: `/transcribe` and `/speak` HTTP wiring with connector calls stubbed (suite stays offline) | `tests/test_voice.py`, run Jan 1, 2027 |
| Suite total | **34 of 34 passing** | `pytest tests/ -q`, Jan 1, 2027 |
| Mode verified end-to-end | **Both.** TF-IDF extractive (key-free) is the tested default. OpenAI generative mode was exercised Jan 1, 2027 through Emmanuel's registered OpenAI connector — the agent ran its own `openai` mode end-to-end (embeddings + `gpt-4o-mini`) with the connector's surrogate credential; the raw key never entered the process. One real query, answered generatively with the overview cited as [1] | `index/meta.json`; `README.md` modes table |
| Interfaces | CLI (single-shot + `--chat`) + HTTP with sessions and voice endpoints, stdlib HTTP only, no web framework; embeddable widget shipped as code | `ask.py`, `server.py`, `ask.html`, `widget/` |

Example questions the suite asserts against the bundled corpus, with the
source each must hit:

| Question | Expected top source |
|---|---|
| Which states have no public permit feed available? | `NATIONAL-FEED-SCAN.md` |
| What permit data feed covers Hartford, Connecticut? | `research-ct.md` |
| How does the trucking vertical find brand-new motor carriers to sell as leads? | `vertical-trucking-motor-carriers.md` |
| Which permit feeds exist in Texas and Oklahoma? | `national-texas-oklahoma.md` |
| How would Lead Central expand into the auto vertical? | `AUTO-VERTICAL-FEED-MAP.md` |

## Failure handling — the manifest that outranked the document it describes

The suite's one failing test was a retrieval defect the tests caught, kept
red on purpose until it was fixed. It was fixed on Jan 1, 2027, with exactly
the loader change prescribed below; the suite went green (21 of 21 at the
time; it has since grown to 34 with the elevation below) and the
persisted index was rebuilt. The diagnosis is kept here as the record:

- **What happened.** Asked through the HTTP server, "What is Lead Central
  and what businesses are under it?" returned `SOURCES.md` as the top
  citation. The expected top source is `lead-central-overview.txt` — the
  overview document itself. `tests/test_ask_flow.py::test_server_health_and_ask`
  asserted exactly that, and failed. (Verified at diagnosis: both the
  TF-IDF vector ranking, cosine 0.1706 vs 0.1562, and the BM25 ranking
  independently put the manifest first — the RRF fusion was faithful;
  the defect was in what got indexed, not in how rankings were fused.)
- **Why.** `SOURCES.md` is the corpus's own manifest: a meta-document that
  describes each bundled document, including the line "*Overview* —
  `lead-central-overview.txt`: what Lead Central is and the businesses
  under it." That sentence matches the question almost word-for-word, so in
  lexical (TF-IDF/BM25) retrieval the manifest outranks the document it
  describes. The manifest was indexed as content; it is not content.
- **Impact, stated plainly.** The correct document is still in the results
  — the retrieval test for the same question, which requires the expected
  source in the top results rather than at rank #1, passes. Answers remain
  sourced. What is wrong is the flagship citation for this question class:
  the agent cites its own table of contents instead of the source.
- **The rule that came out of it.** Meta-documents about a corpus do not
  belong in the corpus. The fix was one loader change — `load_and_chunk`
  in `rag.py` now skips `SOURCES.md` at ingest — followed by an index
  rebuild (933 chunks, manifest-free). `test_server_health_and_ask` and
  the full suite pass; a CLI check confirms the overview is again source
  [1] for the flagship question.

A retrieval system whose corpus is the operator's own research fails the
same way the permit pipeline does: in public, on a question somebody
actually asks. The engineering answer is the same, too — a test that names
the failure, and a write-up that doesn't hide it.

## Second mode — the OpenAI backend

The same architecture runs against a second embedding/answering backend to
prove the design is not welded to the fallback:

- Setting `OPENAI_API_KEY` (mode `auto`, the default) swaps the embedding
  backend to OpenAI `text-embedding-3-small` and the answering step to
  `gpt-4o-mini`, which answers only from the retrieved passages and cites
  them as [1], [2], … Nothing else in the pipeline changes — same loader,
  same chunking, same FAISS store, same hybrid retrieval. One operational
  caveat, documented in the README: the index must be rebuilt when the
  backend changes, because the persisted FAISS index holds vectors from
  whichever backend built it.
- Stated plainly: the test suite behind this case study is the key-free
  TF-IDF mode — all 34 tests run without a key. The OpenAI path was
  exercised separately on Jan 1, 2027 (one end-to-end generative query
  through the agent's own code, via the registered connector's surrogate
  credential) to prove the wiring is real; it is a smoke exercise, not a
  benchmark, and no suite claim depends on it.
- A second limit, also from the README: in TF-IDF mode, a fact buried in a
  single row of a very large table (one city's row inside a 25-city
  regional table) can rank below prose chunks that repeat the question's
  generic terms — retrieval is lexical, not semantic. The hybrid BM25
  fusion narrows this; the OpenAI embedding mode is the designed answer
  to it.

## The elevation — from answer engine to an agent that talks back

On Jan 1, 2027 the agent was extended in four steps. What is live where,
stated exactly:

1. **Conversation memory — built, tested, live on the local server and
   CLI.** The server keeps per-session history (`POST /ask` with a
   `session_id`, `POST /reset` to clear; the CLI equivalent is
   `ask.py --chat`). Follow-ups resolve against prior turns by fusing the
   follow-up's own retrieval ranking with a context-expanded ranking —
   naive concatenation was tested and rejected, because the prior
   question's terms swamped the follow-up (a national scan outranked the
   Texas file for "What about Texas?"). With the fused ranking the Texas
   document leads, and every answer in the conversation keeps its
   citations. Verified by tests and by a live CLI exchange.
2. **Live data, not just documents — built, tested, live on the local
   server and CLI.** `livedata.py` answers two question classes from
   records instead of the corpus: pricing, parsed at call time from the
   adopted Lead Central pricing sheet (Lead Feed $149/mo, Metro $299/mo,
   Lead System $2,500 setup + $497/mo, Revenue System custom quote — the
   superseded $495/$50K/$100K draft figures are asserted absent by a
   test), and run questions, aggregated from the Permit Central
   automation logs. Asked "how many leads went out this morning?" on
   Jan 1, 2027, the agent answered from the logs: latest run 2027-01-01,
   13 digests sent, 57 leads delivered, 13 subscribers (all on sample
   status). If a figure is not in the records, the answer says so — the
   no-invented-numbers rule applies to the agent exactly as to the
   pipeline.
3. **Voice in/out — TTS verified end-to-end; STT wired, blocked on the
   connector's credential.** `voice.py` + `POST /speak` /
   `POST /transcribe`, with a mic button and a speak-answers toggle on
   the ask page. Text-to-speech runs through Emmanuel's ElevenLabs
   connector: a real generation (voice "Lucas S") returned a valid
   84,878-byte MP3, and the same sentence through the running server's
   `/speak` endpoint returned the same audio — verified twice, Jan 1,
   2027. Speech-to-text is wired to Deepgram's API through the
   custom.deepgram connector, delivering the credential in Deepgram's
   documented `Token` scheme — and Deepgram rejects the connector's
   stored credential with 401 INVALID_AUTH on every route tried (the
   connector's project read, its speak smoke test, and a direct
   transcription call carrying the correct scheme). The connector's
   registered placement also carries a typo'd header name
   ("Authorizatiom"). The endpoint therefore surfaces Deepgram's 401
   honestly; unblocking it is a credential re-registration on the
   operator side, not a code change, and no other credential was
   substituted.
4. **Embeddable widget — code shipped, public deployment honestly
   pending one hosting step.** `widget/lead-central-chat.js` is a
   self-contained embed (one script tag, `data-server` pointing at the
   agent server) with session memory and citations, plus a demo host
   page. It is **not** live on leadcentralaz.com: that site is static
   GitHub Pages hosting, which cannot run the Python server or hold
   credentials, and no API key belongs in client-side code. The
   remaining step is hosting `server.py` on a small always-on host
   behind HTTPS and pointing the widget at it (`widget/README.md`
   spells this out). Until then the conversational agent runs on the
   local server, and the public ask page remains the stateless
   single-question version.

## What an FDE reader should take from this

1. **Retrieval is the product.** The value is not the language model — in
   the verified configuration there isn't one. It is 25 documents of real
   research behaving like one answerable source, with every answer
   traceable to the document and section it came from.
2. **Built means tested, and the tests are key-free.** Thirty-four tests
   assert that the document which actually contains the answer is the
   document the agent retrieves — including rank-#1 assertions for five
   flagship questions — and now also cover conversation follow-ups,
   live-data grounding, and the voice endpoints' wiring. They run
   anywhere, with no API key and no network.
3. **Failure handling is a feature you can point to.** A fallback mode in
   which fabrication is impossible by construction, and a failing test
   that names a real retrieval defect — documented above, not asserted
   away.
4. **The architecture ports.** A second backend is one environment variable
   and an index rebuild; the corpus is one folder, so pointing the same
   pipeline at another business's documents is a corpus swap, not a
   rewrite.
5. **Limits are documented, not hidden.** The manifest defect is fixed
   and its test green; what remains is lexical retrieval's known weakness
   on single-row table facts, a generative mode exercised once rather
   than benchmarked, speech-to-text blocked on the Deepgram connector's
   rejected stored credential (TTS through ElevenLabs is verified), and
   an agent that runs locally rather than on a production host — the
   widget's public deployment waits on that one hosting step.
   A forward deployed engineer who hides the seams will eventually be
   found out by them; these are written down instead.

---

*Built for Lead Central by Emmanuel Nanadoum — architected, directed, and
operated by him, with AI-assisted development. This is FDE proof work
(Build 8 of the FDE sprint) for a pre-revenue product: the claims above are
counts taken from the project's own files and from a test run executed on
Jan 1, 2027, not customer results.*
