"""Live-data tests: pricing answers come from the ADOPTED pricing sheet
(parsed, never hardcoded) and run answers are aggregated from the
automation logs. Fixtures are built in tmp dirs; one test also reads the
real adopted sheet to guard against the superseded draft figures ever
being quoted."""

import csv
import json

import pytest

import livedata

PRICING_FIXTURE = """# Lead Central — Pricing (ADOPTED)

## Lead Feed — $149/mo or $1,490/yr (2 months free)
- One trade, one exclusive territory

## Lead Feed Metro — $299/mo or $2,990/yr (2 months free)
- One trade across a full metro

## Lead System — $2,500 setup + $497/mo
- Exclusive permit lead feed included

## Revenue System — Custom quote
- Multi-market or multi-trade feeds

## Payment terms (as published)
- After ordering, Lead Central emails an official invoice.
"""


@pytest.fixture()
def pricing_file(tmp_path):
    p = tmp_path / "LEAD-CENTRAL-PRICING-PACKAGES.md"
    p.write_text(PRICING_FIXTURE, encoding="utf-8")
    return p


@pytest.fixture()
def automation_dir(tmp_path):
    d = tmp_path / "automation"
    d.mkdir()
    with (d / "run-log.csv").open("w", newline="") as fh:
        w = csv.writer(fh)
        w.writerow(["date", "subscriber", "tier", "trades", "cities",
                    "leads_count", "outbox_file", "status"])
        w.writerow(["2026-12-31", "A Roofing", "feed", "roofing", "Phoenix", 10, "x", "rendered"])
        w.writerow(["2027-01-01", "A Roofing", "feed", "roofing", "Phoenix", 7, "x", "rendered"])
        w.writerow(["2027-01-01", "B HVAC", "feed", "hvac", "Mesa", 5, "x", "rendered"])
    with (d / "send-log.csv").open("w", newline="") as fh:
        w = csv.writer(fh)
        w.writerow(["timestamp", "folder", "file", "email", "business",
                    "status", "resend_id", "error"])
        w.writerow(["2027-01-01T13:00:00+00:00", "2027-01-01", "a.html", "a@x.com", "A Roofing", "sent", "1", ""])
        w.writerow(["2027-01-01T13:00:01+00:00", "2027-01-01", "b.html", "b@x.com", "B HVAC", "sent", "2", ""])
    (d / "subscribers.json").write_text(
        json.dumps({"subscribers": [{"business": "A"}, {"business": "B"}]})
    )
    return d


def test_pricing_parsed_from_sheet(pricing_file):
    result = livedata.pricing_answer("How much does Lead Central cost?", pricing_file)
    assert result["mode"] == "live-data"
    assert "$149" in result["answer"]
    assert "$299" in result["answer"]
    assert "$497" in result["answer"]
    assert "Custom quote" in result["answer"]
    assert result["sources"][0]["source"] == pricing_file.name


def test_real_adopted_sheet_never_quotes_superseded_draft():
    if not livedata.PRICING_FILE.exists():
        pytest.skip("adopted pricing sheet not present on this machine")
    result = livedata.pricing_answer("What are Lead Central's prices?")
    assert "$149" in result["answer"]
    # The superseded Dec 29 draft figures must never be quoted.
    assert "$495" not in result["answer"]
    assert "$50,000" not in result["answer"]
    assert "$100,000" not in result["answer"]


def test_run_answer_aggregates_latest_day(automation_dir):
    result = livedata.run_answer("How many leads went out this morning?", automation_dir)
    assert result["mode"] == "live-data"
    assert "2027-01-01" in result["answer"]  # the date is named
    assert "Digests sent: 2" in result["answer"]
    assert "Leads delivered in those digests: 12" in result["answer"]
    assert "Subscribers on file: 2" in result["answer"]


def test_run_answer_missing_logs_is_honest(tmp_path):
    result = livedata.run_answer("How many leads went out this morning?", tmp_path)
    assert "don't have live run data" in result["answer"]


def test_routing():
    assert livedata.try_answer("How much is the Lead Feed plan?") is not None
    assert livedata.try_answer("Which states have no public permit feed available?") is None
    assert livedata.try_answer("How does the trucking vertical find carriers?") is None
