"""Bitcoin Closing Price on 7 December — make.fun entry program.

Writes the entry text (a single deterministic price-call sentence) to
$MAKEFUN_OUTPUT_DIR/entry.txt. No network, no clock, no randomness.
"""

import os

ENTRY = (
    "BTC closes 7 Dec at $48,746 \u2014 the Cascade Squeeze: "
    "Dec 6 closed $47,201 (+9.6%) over $45k, funding negative, "
    "price +8%, shorts cover into the 61.8% retrace of the "
    "$53,638\u2013$40,833 flush. "
    "Wrong: 1h close below $46,400 or above $49,500."
)


def main():
    out_dir = os.environ["MAKEFUN_OUTPUT_DIR"]
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
