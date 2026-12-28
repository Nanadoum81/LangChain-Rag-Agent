"""LangChain RAG agent over the Blair Digital Studios knowledge base.

Two tools behind one agent:
  - search_knowledge_base: retrieval over the KB in ./kb (chunked, embedded,
    stored in an in-memory vector store), answers grounded in retrieved text
    with source citations.
  - lookup_lead: looks up a sample CRM lead by business or contact name.

Run modes:
  python rag_agent.py --ask "What does the free audit cover?"
  python rag_agent.py --demo            # offline pipeline demo (fake embeddings/LLM)
With OPENAI_API_KEY set, real embeddings + a tool-calling agent are used.
Without it, the RAG chain still runs end to end on deterministic fakes so the
pipeline is testable anywhere — the retrieval and citation logic is identical.
"""
import argparse
import json
import math
import os
import re
from collections import Counter
from pathlib import Path

from langchain_core.documents import Document
from langchain_core.embeddings import Embeddings
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.tools import tool
from langchain_core.vectorstores import InMemoryVectorStore
from langchain_text_splitters import RecursiveCharacterTextSplitter

BASE = Path(__file__).parent
KB_DIR = BASE / "kb"
LEADS_FILE = BASE / "leads.json"

# ---------------------------------------------------------------- KB loading

def load_kb(kb_dir: Path = KB_DIR) -> list[Document]:
    """Load every KB markdown file, chunk it, tag each chunk with its source."""
    splitter = RecursiveCharacterTextSplitter(chunk_size=600, chunk_overlap=80)
    docs: list[Document] = []
    for path in sorted(kb_dir.glob("*.md")):
        text = path.read_text(encoding="utf-8")
        for chunk in splitter.split_text(text):
            docs.append(Document(page_content=chunk, metadata={"source": path.name}))
    return docs


class TfidfEmbeddings(Embeddings):
    """Offline fallback embeddings: TF-IDF over the KB vocabulary.

    Deterministic and dependency-free, so the pipeline (and its tests) run
    anywhere. Keyword-overlap vectors are honest retrieval for a small FAQ
    corpus; production swaps in OpenAIEmbeddings via get_embeddings().
    """

    def __init__(self, corpus: list[str]):
        tokenized = [self._tokens(t) for t in corpus]
        df: Counter = Counter()
        for toks in tokenized:
            df.update(set(toks))
        self.vocab = sorted(df)
        n = len(corpus)
        self.idf = {t: math.log((1 + n) / (1 + df[t])) + 1.0 for t in self.vocab}
        self.index = {t: i for i, t in enumerate(self.vocab)}

    @staticmethod
    def _tokens(text: str) -> list[str]:
        return [t for t in re.findall(r"[a-z0-9]+", text.lower()) if len(t) > 2]

    def _embed(self, text: str) -> list[float]:
        vec = [0.0] * len(self.vocab)
        for tok, count in Counter(self._tokens(text)).items():
            if tok in self.index:
                vec[self.index[tok]] = count * self.idf[tok]
        norm = math.sqrt(sum(v * v for v in vec)) or 1.0
        return [v / norm for v in vec]

    def embed_documents(self, texts: list[str]) -> list[list[float]]:
        return [self._embed(t) for t in texts]

    def embed_query(self, text: str) -> list[float]:
        return self._embed(text)


def get_embeddings(docs: list[Document]):
    """Real OpenAI embeddings when a key is present, else offline TF-IDF."""
    if os.environ.get("OPENAI_API_KEY"):
        from langchain_openai import OpenAIEmbeddings

        return OpenAIEmbeddings(model="text-embedding-3-small")
    return TfidfEmbeddings([d.page_content for d in docs])


def build_store(docs: list[Document] | None = None) -> InMemoryVectorStore:
    docs = docs or load_kb()
    return InMemoryVectorStore.from_documents(docs, get_embeddings(docs))


# ------------------------------------------------------------------- RAG Q&A

PROMPT = ChatPromptTemplate.from_messages(
    [
        (
            "system",
            "Answer using ONLY the context below. If the context does not cover "
            "the question, say you don't have that in the knowledge base. "
            "End with 'Sources:' followed by the source file names you used.\n\n{context}",
        ),
        ("human", "{question}"),
    ]
)


def get_llm():
    if os.environ.get("OPENAI_API_KEY"):
        from langchain_openai import ChatOpenAI

        return ChatOpenAI(model="gpt-4o-mini", temperature=0)
    return None  # caller falls back to the extractive offline answer


def answer_question(question: str, store: InMemoryVectorStore, k: int = 3) -> dict:
    """Retrieve, then answer grounded in the retrieved chunks, with sources."""
    hits = store.similarity_search(question, k=k)
    sources = sorted({h.metadata["source"] for h in hits})
    context = "\n\n".join(f"[{h.metadata['source']}]\n{h.page_content}" for h in hits)
    llm = get_llm()
    if llm is not None:
        msg = (PROMPT | llm).invoke({"context": context, "question": question})
        text = msg.content
    else:
        # Offline path: return the best chunk verbatim rather than inventing prose.
        text = hits[0].page_content.strip() if hits else "I don't have that in the knowledge base."
        text += "\n\nSources: " + ", ".join(sources)
    return {"answer": text, "sources": sources, "chunks": [h.page_content for h in hits]}


# ---------------------------------------------------------------------- tools

_store: InMemoryVectorStore | None = None


def _get_store() -> InMemoryVectorStore:
    global _store
    if _store is None:
        _store = build_store()
    return _store


@tool
def search_knowledge_base(question: str) -> str:
    """Answer questions about Blair Digital Studios — services, the free audit,
    booking, and contact details — from the company knowledge base."""
    return answer_question(question, _get_store())["answer"]


@tool
def lookup_lead(name: str) -> str:
    """Look up a CRM lead by business name or contact person name.
    Returns pipeline status, phone, tags, and last touch date."""
    leads = json.loads(LEADS_FILE.read_text(encoding="utf-8"))
    needle = name.lower()
    for lead in leads:
        if needle in lead["name"].lower() or needle in lead["contact"].lower():
            return json.dumps(lead)
    return f"No lead found matching '{name}'."


TOOLS = [search_knowledge_base, lookup_lead]


def build_agent():
    """Tool-calling agent (requires OPENAI_API_KEY for a real chat model)."""
    from langchain.agents import create_agent

    return create_agent(get_llm(), TOOLS)


# ------------------------------------------------------------------------ CLI

DEMO_QUESTIONS = [
    "What does the free audit cover?",
    "How do I book an audit call?",
    "What services does Blair Digital Studios offer?",
]


def main() -> None:
    parser = argparse.ArgumentParser(description="Blair KB RAG agent")
    parser.add_argument("--ask", help="Ask one question and print the grounded answer")
    parser.add_argument("--demo", action="store_true", help="Run the demo questions")
    args = parser.parse_args()

    store = build_store()
    questions = [args.ask] if args.ask else DEMO_QUESTIONS
    for q in questions:
        result = answer_question(q, store)
        print(f"Q: {q}\nA: {result['answer']}\n")


if __name__ == "__main__":
    main()
