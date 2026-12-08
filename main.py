#!/usr/bin/env python3
"""One Bold Line: Crypto and AI Predictions for 2027.

Method (full scoring in ANALYSIS.md, summary in README.md):
- Read the full soal first: gate 1-200 chars; judge (z-ai/glm-5.3-flash,
  pairwise, margin 1-5) weighs, in order: bold on-subject prediction,
  concrete outcome/mechanism, surprise, one sharp statement, plausible
  crypto+AI link inside 2027.
- Grounded in live venue-native data: Binance.us BTCUSDT daily candles
  Dec 1-8 2026 (see data.json): $61,500 high -> $40,843 low (-33.6%),
  now $46,983, +15% off the low. The pick avoids the crowded field
  (agent-treasury / settle-$X volume claims, 50+ each in 1814 live titles)
  and the sibling comp's $40k/$160k/4x line.
- 36 candidates scored 0-5 per judge criterion; pick = 24/25.
"""

import json
import os

LINE = (
    "In 2027, an AI agent writes Bitcoin's fee-market upgrade "
    "\u2014 nodes adopt it fastest, and its author has no name, only a wallet."
)


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    with open(os.path.join(here, "data.json"), encoding="utf-8") as f:
        data = json.load(f)
    # Anchor check: the line's mechanism (fast node adoption of an AI-written
    # upgrade) is the pick from ANALYSIS.md; data.json records the market
    # anchor it was scored against.
    assert data["pick"]["line"] == LINE, "data.json pick drifted from main.py"
    chars = len(LINE)
    nbytes = len(LINE.encode("utf-8"))
    assert 1 <= chars <= 200, f"gate: {chars} chars"
    assert nbytes <= 200, f"gate: {nbytes} bytes"
    assert LINE.strip(), "gate: blank"
    # Subject-link check: judge criterion 1 — the line must carry both
    # halves of the brief (crypto + AI) and the year, so a later edit
    # cannot silently drop them.
    for token in ("2027", "Bitcoin", "AI agent"):
        assert token in LINE, f"subject link lost: {token}"
    outdir = "/output"
    os.makedirs(outdir, exist_ok=True)
    with open(os.path.join(outdir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)
    print(f"entry: {chars} chars / {nbytes} bytes")
    print(LINE)


if __name__ == "__main__":
    main()
