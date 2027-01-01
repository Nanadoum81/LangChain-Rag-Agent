"""
Lead Central RAG agent — core pipeline.

Architecture: load -> chunk -> embed -> store (FAISS) -> retrieve -> answer.

Two operating modes, selected by configuration (env RAG_MODE, default "auto"):

* "openai"  — OpenAIEmbeddings + ChatOpenAI. Used when OPENAI_API_KEY is set.
              Answers are generated from the retrieved context and cite sources.
* "tfidf"   — Local fallback that needs NO API key. A scikit-learn TF-IDF
              vectorizer acts as the LangChain Embeddings model, the same FAISS
              store does retrieval, and answers are EXTRACTIVE: the top
              retrieved passages are returned verbatim with citations.
              Nothing is generated, so nothing can be hallucinated.

In "auto" mode the agent uses OpenAI when a key is present and TF-IDF
otherwise, so the whole system runs and is testable completely key-free.
"""

from __future__ import annotations

import json
import os
import pickle
from pathlib import Path

from langchain_community.vectorstores import FAISS
from langchain_core.documents import Document
from langchain_core.embeddings import Embeddings
from langchain_text_splitters import (
    MarkdownHeaderTextSplitter,
    RecursiveCharacterTextSplitter,
)

BASE_DIR = Path(__file__).resolve().parent
DEFAULT_CORPUS_DIR = BASE_DIR / "corpus"
DEFAULT_INDEX_DIR = BASE_DIR / "index"

CHUNK_SIZE = 1000
CHUNK_OVERLAP = 150
DEFAULT_K = 4


# --------------------------------------------------------------------------
# Embeddings: local TF-IDF fallback
# --------------------------------------------------------------------------
class TfidfEmbeddings(Embeddings):
    """LangChain Embeddings backed by a fitted scikit-learn TF-IDF vectorizer.

    Produces dense, L2-normalized vectors so FAISS cosine-style retrieval
    behaves the same way it does with neural embeddings.
    """

    def __init__(self, vectorizer=None):
        self.vectorizer = vectorizer

    def fit(self, texts: list[str]) -> "TfidfEmbeddings":
        from sklearn.feature_extraction.text import TfidfVectorizer

        self.vectorizer = TfidfVectorizer(
            lowercase=True,
            ngram_range=(1, 2),
            max_features=20000,
            sublinear_tf=True,
        )
        self.vectorizer.fit(texts)
        return self

    def _embed(self, texts: list[str]):
        import numpy as np

        matrix = self.vectorizer.transform(texts)
        dense = matrix.toarray().astype("float32")
        norms = np.linalg.norm(dense, axis=1, keepdims=True)
        norms[norms == 0] = 1.0
        return (dense / norms).tolist()

    def embed_documents(self, texts: list[str]) -> list[list[float]]:
        return self._embed(texts)

    def embed_query(self, text: str) -> list[float]:
        return self._embed([text])[0]


# --------------------------------------------------------------------------
# Corpus loading + chunking (with section metadata for citations)
# --------------------------------------------------------------------------
def load_and_chunk(corpus_dir: Path = DEFAULT_CORPUS_DIR) -> list[Document]:
    """Load every .md/.txt document in the corpus and split it into chunks.

    Markdown files are first split on their headers so each chunk carries the
    section it came from; every chunk is then size-split with overlap. Chunk
    metadata: {"source": <file name>, "section": "<H1 > H2 > H3>"}.
    """
    header_splitter = MarkdownHeaderTextSplitter(
        headers_to_split_on=[
            ("#", "Header 1"),
            ("##", "Header 2"),
            ("###", "Header 3"),
        ],
        strip_headers=False,
    )
    size_splitter = RecursiveCharacterTextSplitter(
        chunk_size=CHUNK_SIZE, chunk_overlap=CHUNK_OVERLAP
    )

    chunks: list[Document] = []
    for path in sorted(corpus_dir.iterdir()):
        if path.suffix.lower() not in {".md", ".txt"}:
            continue
        # SOURCES.md is the corpus manifest — a catalog ABOUT the documents,
        # not a knowledge document. Indexed, its chunk ("what Lead Central
        # is and the businesses under it", describing the overview file)
        # outranks the overview itself on both TF-IDF and BM25 for exactly
        # that question. Manifests are metadata, never citable sources.
        if path.name == "SOURCES.md":
            continue
        text = path.read_text(encoding="utf-8", errors="replace")
        if path.suffix.lower() == ".md":
            docs = header_splitter.split_text(text)
        else:
            docs = [Document(page_content=text)]
        for doc in docs:
            section = " > ".join(
                doc.metadata[key]
                for key in ("Header 1", "Header 2", "Header 3")
                if doc.metadata.get(key)
            )
            doc.metadata = {"source": path.name, "section": section}
        chunks.extend(size_splitter.split_documents(docs))

    # Drop degenerate chunks (markdown table-separator rows, symbol-only
    # fragments): they contain no retrievable terms and would embed to the
    # zero vector, which poisons L2 retrieval (distance 1.0 to everything).
    import re

    kept = []
    for chunk in chunks:
        tokens = re.findall(r"\b\w\w+\b", chunk.page_content.lower())
        if len(tokens) >= 15:
            kept.append(chunk)
    return kept


# --------------------------------------------------------------------------
# The agent
# --------------------------------------------------------------------------
class LeadCentralRAG:
    def __init__(
        self,
        corpus_dir: Path = DEFAULT_CORPUS_DIR,
        index_dir: Path = DEFAULT_INDEX_DIR,
        mode: str | None = None,
    ):
        self.corpus_dir = Path(corpus_dir)
        self.index_dir = Path(index_dir)
        self.mode = self._resolve_mode(mode)
        self.embeddings: Embeddings | None = None
        self.store: FAISS | None = None
        self.chunk_count = 0
        self._chunks: list[Document] = []
        self._bm25 = None

    @staticmethod
    def _resolve_mode(mode: str | None) -> str:
        mode = (mode or os.environ.get("RAG_MODE") or "auto").lower()
        if mode == "auto":
            return "openai" if os.environ.get("OPENAI_API_KEY") else "tfidf"
        if mode not in {"openai", "tfidf"}:
            raise ValueError(f"Unknown RAG_MODE: {mode!r} (use auto|openai|tfidf)")
        return mode

    # -- index build / load -------------------------------------------------
    def build_index(self, chunks: list[Document] | None = None) -> int:
        """Chunk the corpus, embed it, and persist a FAISS index to disk."""
        if chunks is None:
            chunks = load_and_chunk(self.corpus_dir)
        texts = [c.page_content for c in chunks]

        if self.mode == "openai":
            from langchain_openai import OpenAIEmbeddings

            self.embeddings = OpenAIEmbeddings(model="text-embedding-3-small")
        else:
            self.embeddings = TfidfEmbeddings().fit(texts)

        # Embed first and defensively drop any all-zero vectors before they
        # reach the index (a zero vector sits at distance 1.0 from every
        # unit-norm query and would crowd out real results).
        import numpy as np

        # Embed a contextualized version of each chunk (document + section
        # prepended) so title/section terms pull their weight in retrieval;
        # the text stored — and later cited — stays the original passage.
        embed_texts = []
        for chunk in chunks:
            doc_name = (
                chunk.metadata.get("source", "")
                .rsplit(".", 1)[0]
                .replace("-", " ")
                .replace("_", " ")
            )
            section = chunk.metadata.get("section", "")
            embed_texts.append(f"{doc_name}\n{section}\n{chunk.page_content}")
        vectors = self.embeddings.embed_documents(embed_texts)
        pairs = [
            (chunk.page_content, vector, chunk.metadata)
            for chunk, vector in zip(chunks, vectors)
            if np.linalg.norm(vector) > 0
        ]
        self.store = FAISS.from_embeddings(
            text_embeddings=[(text, vec) for text, vec, _ in pairs],
            embedding=self.embeddings,
            metadatas=[meta for _, _, meta in pairs],
        )
        self.chunk_count = len(pairs)
        self._chunks = [
            Document(page_content=text, metadata=meta) for text, _, meta in pairs
        ]
        self._bm25 = None

        self.index_dir.mkdir(parents=True, exist_ok=True)
        self.store.save_local(str(self.index_dir))
        (self.index_dir / "meta.json").write_text(
            json.dumps({"mode": self.mode, "chunks": self.chunk_count}, indent=2)
        )
        if self.mode == "tfidf":
            with open(self.index_dir / "tfidf_vectorizer.pkl", "wb") as fh:
                pickle.dump(self.embeddings.vectorizer, fh)
        return self.chunk_count

    def load_index(self) -> int:
        """Load a previously built index from disk."""
        meta = json.loads((self.index_dir / "meta.json").read_text())
        self.mode = meta["mode"]
        self.chunk_count = meta["chunks"]
        if self.mode == "openai":
            from langchain_openai import OpenAIEmbeddings

            self.embeddings = OpenAIEmbeddings(model="text-embedding-3-small")
        else:
            with open(self.index_dir / "tfidf_vectorizer.pkl", "rb") as fh:
                vectorizer = pickle.load(fh)
            self.embeddings = TfidfEmbeddings(vectorizer=vectorizer)
        self.store = FAISS.load_local(
            str(self.index_dir),
            self.embeddings,
            allow_dangerous_deserialization=True,
        )
        self._chunks = [
            self.store.docstore.search(self.store.index_to_docstore_id[i])
            for i in range(self.store.index.ntotal)
        ]
        self._bm25 = None
        return self.chunk_count

    def ensure_index(self) -> int:
        """Load the persisted index if present, otherwise build it."""
        if self.store is not None:
            return self.chunk_count
        if (self.index_dir / "meta.json").exists():
            return self.load_index()
        return self.build_index()

    # -- retrieval ----------------------------------------------------------
    def _bm25_retriever(self):
        """BM25 keyword retriever over the same chunks (built lazily).

        Hybrid retrieval matters on this corpus: the feed maps are
        table-heavy, so a city or dataset name can be diluted inside a long
        chunk's vector while BM25 still ranks that chunk first on the exact
        term. The two rankings are fused with Reciprocal Rank Fusion.
        """
        if self._bm25 is None:
            from langchain_community.retrievers import BM25Retriever

            self._bm25 = BM25Retriever.from_documents(self._chunks)
        return self._bm25

    def _fused_ranking(self, question: str, pool: int) -> list[tuple[str, Document, float]]:
        """One hybrid ranking for a query: RRF of the FAISS vector ranking
        and the BM25 keyword ranking. Returns (chunk_text, doc, vec_cosine)
        triples in fused order."""
        vec_scores: dict[str, float] = {}
        vec_docs: dict[str, Document] = {}
        for doc, dist in self.store.similarity_search_with_score(question, k=pool):
            cosine = max(0.0, min(1.0, 1.0 - float(dist) / 2.0))
            vec_scores[doc.page_content] = cosine
            vec_docs[doc.page_content] = doc

        bm25 = self._bm25_retriever()
        bm25.k = pool
        bm25_docs = bm25.invoke(question)

        fused: dict[str, float] = {}
        ordered: dict[str, Document] = {}
        for rank, doc in enumerate(vec_docs.values()):
            fused[doc.page_content] = fused.get(doc.page_content, 0.0) + 1.0 / (
                60 + rank
            )
            ordered[doc.page_content] = doc
        for rank, doc in enumerate(bm25_docs):
            fused[doc.page_content] = fused.get(doc.page_content, 0.0) + 1.0 / (
                60 + rank
            )
            ordered.setdefault(doc.page_content, doc)

        keys = sorted(fused, key=lambda key: fused[key], reverse=True)
        return [(key, ordered[key], vec_scores.get(key, 0.0)) for key in keys]

    def retrieve(
        self,
        question: str,
        k: int = DEFAULT_K,
        history: list[dict] | None = None,
    ) -> list[dict]:
        """Return the top-k chunks for a question, with citation metadata.

        Ranking = Reciprocal Rank Fusion of the FAISS vector ranking and a
        BM25 keyword ranking. The reported score is the vector cosine
        similarity (FAISS returns squared L2; both embedding modes are
        unit-norm, so cosine = 1 - dist/2).

        With conversation history, a follow-up ("What about Texas?" after a
        permit-feed question) is resolved against the prior turn: the
        ranking for the follow-up alone is RRF-merged with the ranking for
        the context-expanded query (previous question + follow-up). The
        follow-up's own ranking leads the merge, so the new subject wins
        while prior-topic documents stay in reach — plain concatenation
        alone would let the earlier, longer question swamp the follow-up.
        """
        self.ensure_index()
        pool = max(k * 3, 10)

        rankings = [self._fused_ranking(question, pool)]
        if history:
            prev_q = str(history[-1].get("question", "")).strip()
            if prev_q and prev_q != question:
                rankings.append(self._fused_ranking(f"{prev_q} {question}", pool))

        if len(rankings) == 1:
            top = rankings[0][:k]
            merged: list[tuple[str, Document, float]] = top
        else:
            fused: dict[str, float] = {}
            by_key: dict[str, tuple[str, Document, float]] = {}
            for ranking in rankings:
                for rank, (key, doc, score) in enumerate(ranking):
                    fused[key] = fused.get(key, 0.0) + 1.0 / (60 + rank)
                    # Prefer the primary (follow-up) ranking's entry/score.
                    by_key.setdefault(key, (key, doc, score))
            keys = sorted(fused, key=lambda key: fused[key], reverse=True)[:k]
            merged = [by_key[key] for key in keys]

        hits = []
        for key, doc, score in merged:
            hits.append(
                {
                    "source": doc.metadata.get("source", "unknown"),
                    "section": doc.metadata.get("section", ""),
                    "score": round(score, 4),
                    "text": doc.page_content,
                }
            )
        return hits

    # -- answering ----------------------------------------------------------
    def ask(
        self,
        question: str,
        k: int = DEFAULT_K,
        history: list[dict] | None = None,
    ) -> dict:
        """Answer a question from the corpus.

        Generative mode (OpenAI configured): an LLM writes the answer using
        ONLY the retrieved passages and cites them as [1], [2], ...
        Extractive mode (no key): the top passages are returned verbatim with
        citations. No text is generated, so no answer can be fabricated.

        `history` is the prior conversation as [{"question":..., "answer":...}]
        turns, oldest first. It resolves follow-ups against the prior turn
        (see retrieve()) and is shown to the LLM in generative mode. Every
        answer still carries its own citations for this turn's passages.
        """
        hits = self.retrieve(question, k=k, history=history)
        sources = [
            {"source": h["source"], "section": h["section"], "score": h["score"]}
            for h in hits
        ]
        if not hits:
            return {
                "question": question,
                "mode": "extractive" if self.mode == "tfidf" else "generative",
                "answer": "No relevant passages were found in the Lead Central corpus.",
                "sources": [],
            }

        if self.mode == "openai":
            answer = self._generate(question, hits, history=history)
            mode = "generative"
        else:
            lines = [
                "Extractive mode (no LLM configured) — top matching passages "
                "from the Lead Central corpus:\n"
            ]
            for i, h in enumerate(hits, start=1):
                cite = h["source"] + (f" — {h['section']}" if h["section"] else "")
                lines.append(f"[{i}] ({cite})\n{h['text']}\n")
            answer = "\n".join(lines)
            mode = "extractive"

        return {"question": question, "mode": mode, "answer": answer, "sources": sources}

    def _generate(
        self,
        question: str,
        hits: list[dict],
        history: list[dict] | None = None,
    ) -> str:
        from langchain_openai import ChatOpenAI

        context_blocks = []
        for i, h in enumerate(hits, start=1):
            cite = h["source"] + (f" — {h['section']}" if h["section"] else "")
            context_blocks.append(f"[{i}] Source: {cite}\n{h['text']}")
        context = "\n\n".join(context_blocks)

        history_block = ""
        if history:
            turns = []
            for turn in history[-6:]:
                turns.append(
                    f"User: {turn.get('question', '')}\n"
                    f"Assistant: {turn.get('answer', '')}"
                )
            history_block = (
                "Conversation so far (the current question may refer back "
                "to it — resolve references like 'there' or 'what about X' "
                "against it, but cite ONLY the context passages below):\n"
                + "\n\n".join(turns)
                + "\n\n"
            )

        prompt = (
            "You are the Lead Central research assistant. Answer the question "
            "using ONLY the context passages below, which come from Lead "
            "Central's own feed research. Cite the passages you use with "
            "their bracket numbers, e.g. [1]. If the context does not "
            "contain the answer, say so plainly — do not invent facts, "
            "feed counts, or coverage claims.\n\n"
            f"{history_block}"
            f"Context:\n{context}\n\nQuestion: {question}\n\nAnswer:"
        )
        llm = ChatOpenAI(model="gpt-4o-mini", temperature=0)
        return llm.invoke(prompt).content


if __name__ == "__main__":
    rag = LeadCentralRAG()
    n = rag.build_index()
    print(f"Built index: {n} chunks, mode={rag.mode}")
