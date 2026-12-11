#!/usr/bin/env python3
"""Write one honest, checkable 2027 Bitcoin-and-AI-agents line.

The forecast, in one line: Bitcoin's first real job for AI agents will
not be paying them, but bonding them -- marketplaces will escrow BTC
performance bonds and slash them when an agent fails a paid task.
Revision sharpened the test: it now also requires at least one public
slash, so the claim can be settled from public records alone instead
of trusting a marketplace's marketing copy.
"""

import os

LINE = (
    "65% by Dec 2027, Bitcoin won't be AI agents' paycheck but their bail: "
    "3+ agent marketplaces will escrow BTC performance bonds, "
    "with at least one public slash for a failed paid task."
)


def main() -> None:
    # Gate is 1-200 characters; fail loudly here rather than at grading.
    assert 1 <= len(LINE) <= 200, len(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
