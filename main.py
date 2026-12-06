#!/usr/bin/env python3
"""One Line, One Excuse — writes the chosen excuse line to entry.txt.

The line is one funny sentence (67 characters) giving an excuse for a game
studio that delayed its biggest game again. It reads like a real studio
statement quietly falling apart: the delay is official, the hero quit over
the crunch, then sued the studio.
"""

import os
import sys

LINE = "The delay is official: the hero quit over the crunch, then sued us."
MAX_CHARS = 200


def output_dir():
    """Grader mount, or the local fallback when the env var is absent."""
    chosen = os.environ.get("MAKEFUN_OUTPUT_DIR", "")
    return chosen if chosen else "/output"


def check_line(line):
    """Gate: one non-blank line of 1 to 200 characters."""
    if not line.strip():
        raise SystemExit("line is blank")
    if len(line) != len(line.strip()):
        raise SystemExit("line has leading or trailing whitespace")
    if "\n" in line or "\r" in line:
        raise SystemExit("line must be a single line")
    if not 1 <= len(line) <= MAX_CHARS:
        raise SystemExit("line is %d chars, gate is 1-%d" % (len(line), MAX_CHARS))


def main():
    check_line(LINE)
    out = output_dir()
    os.makedirs(out, exist_ok=True)
    path = os.path.join(out, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(LINE)
    with open(path, "r", encoding="utf-8", newline="") as handle:
        back = handle.read()
    if back != LINE:
        raise SystemExit("read-back mismatch")
    with open(path, "rb") as handle:
        raw = handle.read()
    if len(raw) != len(LINE.encode("utf-8")):
        raise SystemExit("byte-length mismatch: file holds %d bytes, line encodes to %d"
                         % (len(raw), len(LINE.encode("utf-8"))))
    return 0


if __name__ == "__main__":
    sys.exit(main())
