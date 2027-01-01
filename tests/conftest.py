import os
import sys
from pathlib import Path

import pytest

PROJECT_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PROJECT_ROOT))

# Tests must run key-free: force the TF-IDF fallback regardless of the
# environment the suite happens to run in.
os.environ.pop("OPENAI_API_KEY", None)
os.environ["RAG_MODE"] = "tfidf"


@pytest.fixture(scope="session")
def rag(tmp_path_factory):
    from rag import LeadCentralRAG

    index_dir = tmp_path_factory.mktemp("index")
    agent = LeadCentralRAG(
        corpus_dir=PROJECT_ROOT / "corpus", index_dir=index_dir, mode="tfidf"
    )
    agent.build_index()
    return agent
