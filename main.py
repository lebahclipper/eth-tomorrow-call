#!/usr/bin/env python3
"""ETH Tomorrow: Sharpest Price Call Wins.

Writes a single sharp ETH price call for 10 Dec 2026 to /output/entry.txt.
The sandbox has no network, so the call is baked in as a constant, built from
facts checked on 9 Dec 2026 (~00:52 UTC): ETH $1,434.92 (+0.24% in 24h),
BTC $46,854 (+0.74%), and the FOMC decision on 9 Dec 2026 with markets
pricing a 25bp hike at ~97% (Polymarket), ~96% (Kalshi), ~95.5% (CME FedWatch).

Thesis (bearish): a hawkish 25bp hike strengthens the dollar and drains risk
appetite, so ETH slips. Direction, one checkable catalyst, and one exact
invalidation price -- no range, no approximation, no hedge.
"""

import os
import sys

# The call, assembled from its three required parts so each can be checked
# on its own: one direction, one checkable catalyst, one exact invalidation.
DIRECTION = "ETH falls to $1,380 tomorrow"
CATALYST = "the Fed's 25bp hike on 9 Dec strengthens the dollar and drains risk appetite"
INVALIDATION = "Wrong if ETH closes above $1,470."

ENTRY = f"{DIRECTION} as {CATALYST}. {INVALIDATION}"

MIN_CHARS = 1
MAX_CHARS = 240
OUTPUT_PATH = "/output/entry.txt"


def build_entry() -> str:
    """Assemble the call and check it against the gate.

    Gate: 1-240 UTF-8 characters, not only whitespace, one or two sentences.
    Returns the validated entry text.
    """
    text = ENTRY
    if not text.strip():
        raise ValueError("entry is empty or only whitespace")
    n = len(text)
    if n < MIN_CHARS or n > MAX_CHARS:
        raise ValueError(f"entry is {n} characters, gate is {MIN_CHARS}-{MAX_CHARS}")
    if text.count(".") > 2:
        raise ValueError("entry must be one or two sentences")
    return text


def write_entry(text: str) -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(text)


def main() -> int:
    text = build_entry()
    write_entry(text)
    print(f"wrote {OUTPUT_PATH} ({len(text)} chars)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
