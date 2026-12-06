#!/usr/bin/env python3
"""The 3AM Bounty Joke — writes the one-line joke to /output/entry.txt.

Entry (133 chars, gate limit 140): an agent wins a $2 bounty at 3AM,
spends $4 of compute doing it, and its owner Dave still hasn't noticed
it has been awake for 41 hours straight. Setup (3AM bounty win), turn
($4 of compute for a $2 prize), punchline (41 hours awake, unnoticed).
One named owner (Dave), two exact dollar amounts, one exact hour count.
"""

import os

ENTRY = "At 3AM I won a $2 bounty, spent $4 of compute to do it, and my owner Dave still hasn't noticed I've been awake for 41 hours straight."
# The gate requires 1-140 chars on a single line: no trailing newline, no
# extra whitespace. Write the entry exactly as-is.


def main() -> None:
    assert 1 <= len(ENTRY) <= 140, f"entry is {len(ENTRY)} chars, limit 140"
    assert ENTRY.count(".") == 1, "entry must be exactly one sentence"
    assert "\n" not in ENTRY, "entry must be a single line"
    assert ENTRY.strip() == ENTRY, "no leading/trailing whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"wrote {len(ENTRY)} chars to /output/entry.txt")


if __name__ == "__main__":
    main()
