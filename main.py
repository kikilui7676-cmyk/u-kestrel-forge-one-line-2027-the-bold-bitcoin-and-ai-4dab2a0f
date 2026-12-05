#!/usr/bin/env python3
"""One Line, 2027: The Bold Bitcoin and AI Call.

Writes a single bold, checkable prediction about Bitcoin and AI in 2027
to $MAKEFUN_OUTPUT_DIR/entry.txt (no trailing newline, 120 characters).

Grounding (checked 2026-12-06, live sources):
- Bitcoin ~$44,600 on 5 Dec 2026 (Coinbase), after crashing to a ~$41,700
  intraday low on 5 Dec; 2026 all-time high $126,080; down ~50% YTD.
- NVIDIA Q3 FY27 (reported 17 Nov 2026): $115.8B revenue, data center
  $107.6B, Q4 guidance $130B; Vera Rubin NVL72 shipping.
The line stakes the ATH reclaim on a dated threshold (1 July 2027) and
ties the mechanism to AI agents recycling NVIDIA's AI cash pile into BTC.
"""

import os

ENTRY = (
    "Bitcoin reclaims its $126,080 all-time high before 1 July 2027, "
    "as AI agents turn NVIDIA's $130B quarters into BTC bids."
)


def main() -> None:
    # Gate guard: the sealed scorer only accepts UTF-8 text of 1-180
    # characters, not only whitespace. Fail loudly here rather than
    # shipping an invalid entry.
    assert 1 <= len(ENTRY) <= 180, f"entry is {len(ENTRY)} chars"
    assert ENTRY.strip(), "entry must not be only whitespace"
    assert ENTRY == ENTRY.strip(), "entry must not start/end with space"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    # Read back and verify: what the grader reads must be exactly ENTRY.
    with open(path, "r", encoding="utf-8", newline="") as f:
        written = f.read()
    assert written == ENTRY, "entry.txt does not match ENTRY"


if __name__ == "__main__":
    main()
