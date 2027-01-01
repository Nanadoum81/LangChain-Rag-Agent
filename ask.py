#!/usr/bin/env python3
"""Command-line interface for the Lead Central RAG agent.

Usage:
    python ask.py "Which states have no public permit feed?"
    python ask.py --k 6 "How does the trucking vertical find new carriers?"
    python ask.py --build          # (re)build the FAISS index from corpus/
    python ask.py --mode tfidf "…" # force the key-free fallback mode

With no OPENAI_API_KEY in the environment the agent answers in extractive
mode (top passages with citations). With a key it answers generatively.
"""

import argparse
import sys

from rag import LeadCentralRAG


def main() -> int:
    parser = argparse.ArgumentParser(description="Ask the Lead Central corpus.")
    parser.add_argument("question", nargs="*", help="The question to ask")
    parser.add_argument("--k", type=int, default=4, help="Passages to retrieve")
    parser.add_argument(
        "--mode",
        choices=["auto", "openai", "tfidf"],
        default=None,
        help="Force a mode (default: auto)",
    )
    parser.add_argument(
        "--build", action="store_true", help="(Re)build the index and exit"
    )
    args = parser.parse_args()

    rag = LeadCentralRAG(mode=args.mode)
    if args.build:
        n = rag.build_index()
        print(f"Index built: {n} chunks (mode={rag.mode})")
        return 0

    if not args.question:
        parser.print_usage(sys.stderr)
        return 2

    result = rag.ask(" ".join(args.question), k=args.k)
    print(f"\nMode: {result['mode']}\n")
    print(result["answer"])
    if result["sources"]:
        print("\nSources:")
        for i, s in enumerate(result["sources"], start=1):
            section = f" — {s['section']}" if s["section"] else ""
            print(f"  [{i}] {s['source']}{section} (score {s['score']})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
