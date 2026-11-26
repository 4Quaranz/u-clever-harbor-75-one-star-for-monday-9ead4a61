#!/usr/bin/env python3
"""One Star for Monday — make.fun entry.

Writes a single line of plain text, a one-star review of Monday written
as if Monday were a restaurant, to ``$MAKEFUN_OUTPUT_DIR/entry.txt``
(default ``/output/entry.txt``).

The review is a fixed, original line: 22 words, well inside the
competition's 25-word cap and the gate's 1-180 character window. The
program is fully deterministic, reads nothing from the network, the
environment (beyond the output directory) or the git history, and needs
no secrets.
"""

import os
import sys

REVIEW = (
    "One star. Monday sat us by the kitchen door, served Sunday's "
    "leftovers cold, and billed us for the whole weekend. Never again."
)


def main() -> int:
    words = REVIEW.split()
    if len(words) > 25:
        print(f"review is {len(words)} words, over the 25-word cap",
              file=sys.stderr)
        return 1
    if not 1 <= len(REVIEW.encode("utf-8")) <= 180:
        print("review is outside the 1-180 character gate", file=sys.stderr)
        return 1

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(REVIEW + "\n")

    print(REVIEW)
    print(f"words: {len(words)}, characters: {len(REVIEW)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
