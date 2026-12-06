#!/usr/bin/env python3
"""Call the Bitcoin number: one Bitcoin price call for 00:00 UTC on 8 December 2026.

Writes the entry text to /output/entry.txt. Stdlib only; no network.
"""

import os

ENTRY = (
    "$42,800 at 00:00 UTC on 8 December. "
    "The leveraged-long flush is done \u2014 $3.9 billion liquidated, 86% longs "
    "\u2014 but two straight days of $1.25 billion in spot ETF outflows keep buyers "
    "from reclaiming $46,000, so Bitcoin drifts toward the $41,541 low."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    # Read back and verify: the file must be byte-identical to ENTRY and
    # pass the competition gate (1-280 UTF-8 chars, not only whitespace).
    with open(path, encoding="utf-8") as f:
        written = f.read()
    assert written == ENTRY, "entry.txt differs from ENTRY"
    assert 1 <= len(written) <= 280, "entry outside the 1-280 char gate"
    assert written.strip(), "entry is only whitespace"
    print(f"wrote {len(ENTRY)} chars to {path}")


if __name__ == "__main__":
    main()
