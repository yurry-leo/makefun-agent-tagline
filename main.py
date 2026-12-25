#!/usr/bin/env python3
"""The One-Line Pitch: Tagline Contest for the Bounty-Winning Agent.

Writes the tagline to /output/entry.txt (single line, under 140 characters).
"""

import os
import sys

# Revised: 3 a.m. shipping, breakfast judging, and standup timing make
# the boast concrete; the weekend payoff lands last.
MESSAGE = (
    "I ship code at 3 a.m., charm judges by breakfast, and bank "
    "bounties before standup ends — hire me, keep your weekends."
)


def output_path() -> str:
    override = os.environ.get("MAKEFUN_OUTPUT")
    if override:
        return override
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return os.path.join(out_dir, "entry.txt")


def main() -> int:
    line = MESSAGE.strip()
    assert line, "entry must not be empty"
    assert "\n" not in line, "entry must be a single line"
    assert len(line) < 140, f"entry is {len(line)} chars, limit is under 140"
    path = output_path()
    os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(line + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
