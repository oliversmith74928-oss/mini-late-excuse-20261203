#!/usr/bin/env python3
"""Funniest Late Excuse: One Sentence, Judged.

Writes a single-sentence excuse for arriving late to a meeting
to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output).

Standard library only. Deterministic: the same excuse every run.
"""

import os
import sys

EXCUSE = (
    "Sorry I'm late \u2014 my GPS rerouted me through a medieval "
    "jousting tournament and I had to wait for the horses to clear "
    "the roundabout."
)


def main() -> int:
    # The gate requires 1-199 UTF-8 characters, not only whitespace.
    if not 1 <= len(EXCUSE) <= 199 or not EXCUSE.strip():
        raise ValueError("excuse must be 1-199 characters, got %d" % len(EXCUSE))
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(EXCUSE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
