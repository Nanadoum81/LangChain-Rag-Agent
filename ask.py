#!/usr/bin/env python3
"""Command-line interface for the Lead Central RAG agent.

Usage:
    python ask.py "Which states have no public permit feed?"
    python ask.py --k 6 "How does the trucking vertical find new carriers?"
    python ask.py --build          # (re)build the FAISS index from corpus/
    python ask.py --mode tfidf "…" # force the key-free fallback mode
    python ask.py --chat           # interactive conversation (remembers
                                   # turns; follow-ups resolve against them)

With no OPENAI_API_KEY in the environment the agent answers in extractive
mode (top passages with citations). With a key it answers generatively.
"""

import argparse
import sys

import livedata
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
    parser.add_argument(
        "--chat",
        action="store_true",
        help="Interactive multi-turn conversation with session memory",
    )
    args = parser.parse_args()

    rag = LeadCentralRAG(mode=args.mode)
    if args.build:
        n = rag.build_index()
        print(f"Index built: {n} chunks (mode={rag.mode})")
        return 0

    if args.chat:
        return chat(rag, k=args.k)

    if not args.question:
        parser.print_usage(sys.stderr)
        return 2

    question = " ".join(args.question)
    result = livedata.try_answer(question)
    if result is None:
        result = rag.ask(question, k=args.k)
    print_result(result)
    return 0


def print_result(result) -> None:
    print(f"\nMode: {result['mode']}\n")
    print(result["answer"])
    if result["sources"]:
        print("\nSources:")
        for i, s in enumerate(result["sources"], start=1):
            section = f" — {s['section']}" if s["section"] else ""
            print(f"  [{i}] {s['source']}{section} (score {s['score']})")


def chat(rag: LeadCentralRAG, k: int) -> int:
    """Interactive conversation: keeps turn history in-process and passes it
    to ask(), so follow-ups resolve against prior turns. /quit or Ctrl-D
    ends the session."""
    history: list[dict] = []
    print(
        "Lead Central chat — ask follow-ups freely; the agent remembers "
        "this conversation. /quit to end."
    )
    while True:
        try:
            question = input("\nYou: ").strip()
        except (EOFError, KeyboardInterrupt):
            print()
            return 0
        if not question:
            continue
        if question.lower() in {"/quit", "/exit", "quit", "exit"}:
            return 0
        result = livedata.try_answer(question)
        if result is None:
            result = rag.ask(question, k=k, history=history or None)
        history.append({"question": question, "answer": result["answer"]})
        print_result(result)


if __name__ == "__main__":
    raise SystemExit(main())
