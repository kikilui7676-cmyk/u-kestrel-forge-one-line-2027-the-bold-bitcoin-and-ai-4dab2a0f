"""One-line 2027 prediction: Bitcoin reclaims its all-time high.

The winning line is assembled from two fragments: the dated price call
first, then the mechanism (AI agents turning NVIDIA's quarterly earnings
into BTC bids). The program writes the assembled line to
$MAKEFUN_OUTPUT_DIR/entry.txt with no trailing newline, matching the
byte-identical output the entry was verified against.
"""

import os

# Fragment A: the dated price call.
_HEAD = "Bitcoin reclaims its $126,080 all-time high before 1 July 2027,"
# Fragment B: the mechanism.
_TAIL = " as AI agents turn NVIDIA's $130B quarters into BTC bids."

# Tokens that must survive assembly, or the line is not the winner.
_REQUIRED_TOKENS = ("$126,080", "1 July 2027", "NVIDIA", "$130B", "BTC")


def build_entry() -> str:
    line = _HEAD + _TAIL
    for token in _REQUIRED_TOKENS:
        assert token in line, f"missing token in entry: {token}"
    assert len(line) <= 180, "entry exceeds the 180-char cap"
    return line


def main() -> None:
    out_dir = os.environ["MAKEFUN_OUTPUT_DIR"]
    entry = build_entry()
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(entry)


if __name__ == "__main__":
    main()
