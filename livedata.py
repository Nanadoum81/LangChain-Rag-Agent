"""Live-data answers for the Lead Central agent.

The corpus answers questions about Lead Central's research. Two question
classes need live records instead of documents, and this module answers
them from the records themselves:

* Pricing — parsed at call time from the ADOPTED pricing sheet
  (LEAD-CENTRAL-PRICING-PACKAGES.md, adopted Jan 1, 2027). The numbers are
  read from that file, never hardcoded here, so the sheet stays the single
  source of truth. The superseded Dec 29 draft figures appear nowhere.
* Run data — aggregated at call time from the Permit Central automation
  logs (run-log.csv, send-log.csv, subscribers.json): the most recent
  run's date, digests sent, leads delivered, subscriber count.

Grounding rule: if a figure is not in the data, the answer says so. No
number is ever estimated or carried over from a previous day.

Paths can be overridden with LEAD_CENTRAL_PRICING_FILE and
PERMIT_CENTRAL_AUTOMATION_DIR (used by the tests).
"""

from __future__ import annotations

import csv
import json
import os
import re
from pathlib import Path

PRICING_FILE = Path(
    os.environ.get(
        "LEAD_CENTRAL_PRICING_FILE",
        str(
            Path.home()
            / "workspace/goals/first-50-000-crm-system-sale/files/"
            "LEAD-CENTRAL-PRICING-PACKAGES.md"
        ),
    )
)
AUTOMATION_DIR = Path(
    os.environ.get(
        "PERMIT_CENTRAL_AUTOMATION_DIR",
        str(Path.home() / "workspace/permit-central-az/build/automation"),
    )
)

PRICING_WORDS = (
    "price", "pricing", "cost", "how much", "plan", "tier",
    "subscription", "subscribe",
)
RUN_WORDS = (
    "how many leads", "leads went out", "leads sent", "sent this morning",
    "this morning", "last night", "digest", "subscriber",
    "latest run", "last run", "how many sent", "go out today",
)


def _result(question: str, answer: str, source: str, section: str = "") -> dict:
    return {
        "question": question,
        "mode": "live-data",
        "answer": answer,
        "sources": [{"source": source, "section": section, "score": 1.0}],
    }


# ---------------------------------------------------------------------------
# Pricing
# ---------------------------------------------------------------------------
def parse_pricing(path: Path = PRICING_FILE) -> list[dict]:
    """Parse the adopted pricing sheet's tier headers:
    '## Lead Feed — $149/mo or $1,490/yr (2 months free)'."""
    tiers = []
    for line in path.read_text(encoding="utf-8").splitlines():
        m = re.match(r"^##\s+(.+?)\s+—\s+(.+)$", line.strip())
        if m:
            tiers.append({"name": m.group(1), "price": m.group(2)})
    return tiers


def pricing_answer(question: str, path: Path = PRICING_FILE) -> dict:
    if not path.exists():
        return _result(
            question,
            "I don't have the adopted Lead Central pricing sheet available "
            "right now, so I can't quote prices rather than guess at them.",
            path.name,
        )
    tiers = parse_pricing(path)
    if not tiers:
        return _result(
            question,
            "The adopted pricing sheet is present but lists no priced "
            "tiers I can read, so I can't quote prices rather than guess.",
            path.name,
        )
    lines = ["Lead Central pricing (adopted January 1, 2027):"]
    for t in tiers:
        lines.append(f"- {t['name']}: {t['price']}")
    lines.append(
        "Payment, as published: after ordering, Lead Central emails an "
        "official invoice payable by ACH bank transfer or domestic wire."
    )
    return _result(question, "\n".join(lines), path.name, "Adopted pricing")


# ---------------------------------------------------------------------------
# Run data
# ---------------------------------------------------------------------------
def latest_run_summary(automation_dir: Path = AUTOMATION_DIR) -> dict | None:
    """Aggregate the most recent run day from the automation logs.
    Returns None when the logs are absent or empty."""
    run_log = automation_dir / "run-log.csv"
    send_log = automation_dir / "send-log.csv"
    if not run_log.exists():
        return None
    with run_log.open(newline="", encoding="utf-8") as fh:
        runs = [r for r in csv.DictReader(fh) if r.get("date")]
    if not runs:
        return None
    latest = max(r["date"] for r in runs)
    day = [r for r in runs if r["date"] == latest]
    leads = sum(int(r["leads_count"]) for r in day if r["leads_count"].isdigit())

    sent = failed = 0
    if send_log.exists():
        with send_log.open(newline="", encoding="utf-8") as fh:
            for row in csv.DictReader(fh):
                if (row.get("timestamp") or "")[:10] == latest:
                    if row.get("status") == "sent":
                        sent += 1
                    else:
                        failed += 1

    subscribers = None
    subs_file = automation_dir / "subscribers.json"
    if subs_file.exists():
        try:
            subscribers = len(json.loads(subs_file.read_text())["subscribers"])
        except (ValueError, KeyError, TypeError):
            subscribers = None

    return {
        "date": latest,
        "digests_prepared": len(day),
        "leads": leads,
        "sent": sent,
        "failed": failed,
        "subscribers": subscribers,
    }


def run_answer(question: str, automation_dir: Path = AUTOMATION_DIR) -> dict:
    summary = latest_run_summary(automation_dir)
    if summary is None:
        return _result(
            question,
            "I don't have live run data available — the Permit Central "
            "automation logs aren't readable from here, so I can't report "
            "send or lead counts rather than invent them.",
            "permit-central automation logs",
        )
    lines = [
        f"Most recent run: {summary['date']} (America/Phoenix).",
        f"- Digests sent: {summary['sent']} "
        f"({summary['digests_prepared']} prepared, {summary['failed']} failed)",
        f"- Leads delivered in those digests: {summary['leads']}",
    ]
    if summary["subscribers"] is not None:
        lines.append(f"- Subscribers on file: {summary['subscribers']}")
    lines.append(
        "These figures are read directly from the automation logs "
        "(run-log.csv / send-log.csv) for that date — not carried over "
        "from any other day."
    )
    return _result(
        question, "\n".join(lines), "permit-central automation logs", summary["date"]
    )


# ---------------------------------------------------------------------------
# Routing
# ---------------------------------------------------------------------------
def try_answer(question: str) -> dict | None:
    """Return a live-data answer for pricing / run-data questions, else
    None so the caller falls through to corpus retrieval."""
    q = question.lower()
    if any(w in q for w in PRICING_WORDS):
        return pricing_answer(question)
    if any(w in q for w in RUN_WORDS):
        return run_answer(question)
    return None
