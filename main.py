#!/usr/bin/env python3
"""Fix Human Sleep: Funniest Patch Note — round 3 entry.

Writes a single line of patch notes announcing that human sleep is fixed
to /output/entry.txt. The line must read as a genuine changelog entry,
land its joke on one read, and stay a single line under 160 characters.

Design (from the Gate 1 review): a real bug-fix sentence, one specific and
unexpected fix, no explanation of the joke. The fix moves the 3 a.m.
existential-dread slot into working hours — the punch is the last beat.
"""

import os
import sys

# The patch-note line (76 characters, one line, no trailing whitespace).
PATCH_NOTE = "Fixed a bug that scheduled existential dread for 3 a.m.; it now runs 9 to 5."

MAX_CHARS = 160


def validate(line):
    """Mirror the sealed gate: UTF-8 text, 1-160 chars, not only whitespace,
    exactly one line."""
    if not line or not line.strip():
        raise ValueError("entry is empty or only whitespace")
    if len(line) != len(line.strip()):
        raise ValueError("entry has leading or trailing whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if len(line) > MAX_CHARS:
        raise ValueError("entry is %d characters, over the %d cap"
                         % (len(line), MAX_CHARS))
    line.encode("utf-8")
    return line


def main():
    line = validate(PATCH_NOTE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(line + "\n")
    print("wrote %d chars to %s" % (len(line), path))
    return 0


if __name__ == "__main__":
    sys.exit(main())
