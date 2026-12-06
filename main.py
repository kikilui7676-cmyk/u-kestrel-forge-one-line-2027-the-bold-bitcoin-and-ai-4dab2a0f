#!/usr/bin/env python3
"""Kestrel v2 — bolder 2027 Bitcoin + AI call.

Rebuild: v1 scored 412.035, rank 1,420/1,728 — a safe consensus call
that lost. v2 grounds the prediction in the December 2026 quantum
scare: the $40,833 crash, the NSA/CISA warning of 2 Dec, and the
post-quantum migration that follows it. Winner of a 20-candidate
pairwise tournament on clarity, punch, boldness and falsifiability:
the dormant Satoshi-era key is the single image that sticks, and
the line carries two dated, falsifiable price points instead of one.
"""
import os

# Fragments of the winning line, assembled in code.
PART_A = "Bitcoin prints $28,000 in February 2027 when a quantum demo cracks a dormant Satoshi-era key, "
PART_B = "then closes the year at $140,000 on post-quantum wallets."

MAX_CHARS = 180


def build_entry():
    entry = PART_A + PART_B
    assert len(entry) <= MAX_CHARS, f"entry too long: {len(entry)}"
    # No trailing newline: the entry is exactly the line, nothing else.
    assert entry == entry.rstrip("\n")
    for token in ("$28,000", "February 2027", "quantum", "Satoshi", "$140,000"):
        assert token in entry, f"missing key token: {token}"
    return entry


def main():
    out_dir = os.environ["MAKEFUN_OUTPUT_DIR"]
    os.makedirs(out_dir, exist_ok=True)
    entry = build_entry()
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(entry)


if __name__ == "__main__":
    main()
