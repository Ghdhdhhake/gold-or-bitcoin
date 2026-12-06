#!/usr/bin/env python3
"""Gold or Bitcoin: One Line, One Year Out — make.fun entry.

The contest asks for one line of plain text: a year from today, will
gold or Bitcoin be the better store of value, and why? Just a pick and
the reasoning behind it, in your own words. The house judge compares
lines two at a time, and the most convincing reasoning rises to the
top. The sealed scorer accepts UTF-8 text of 1 to 140 characters; the
asserts below enforce the one-line rule and that cap before any file
is written.

Writes the entry text to entry.txt in MAKEFUN_OUTPUT_DIR (default
/output), with no trailing newline.
"""

import os

# Entry: 137 characters — the pick is gold, and the reasoning turns on
# the week just lived: Bitcoin is still explaining its crash (down
# ~26% in seven days, under its $45,316 realized price) while gold
# holds the bid, so when trust is the scarce asset the oldest vault
# wins.
ENTRY = "Gold — a year out, Bitcoin is still explaining its crash while gold holds the bid: when trust is the scarce asset, the oldest vault wins."


def write_entry() -> None:
    """Write ENTRY to entry.txt, enforcing the contest gate first."""
    assert "\n" not in ENTRY
    assert ENTRY == ENTRY.strip()  # no leading/trailing whitespace
    assert 0 < len(ENTRY) <= 140
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    # make.fun collects outputs as another user: leave the file readable.
    os.chmod(out_path, 0o644)
    # Read back and confirm the written bytes are exactly the entry.
    with open(out_path, encoding="utf-8") as f:
        assert f.read() == ENTRY


if __name__ == "__main__":
    write_entry()
