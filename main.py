#!/usr/bin/env python3
"""The Funniest One-Line Note You'd Stick on a Bathroom Mirror — make.fun entry.

Writes one bathroom-mirror note (1-140 chars) to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt).
"""

import os
import sys

# Sharpened after a read-aloud pass: "Yes," gives the note comic timing
# (as if answering the look in the mirror), and dropping "please" keeps
# the sign-off brisk and affectionate rather than nagging.
_GREETING = "Morning, gorgeous."
_OBSERVATION = "Yes, that toothpaste on your chin is from yesterday."
_SIGN_OFF = "Coffee's made, I love you, don't be late again x"

ENTRY = f"{_GREETING} {_OBSERVATION} {_SIGN_OFF}"

MAX_CHARS = 140


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")

    char_count = len(ENTRY)
    if not 1 <= char_count <= MAX_CHARS or not ENTRY.strip():
        print(f"ERROR: {char_count} chars, must be 1-{MAX_CHARS}", file=sys.stderr)
        return 1
    if "\n" in ENTRY or "\r" in ENTRY:
        print("ERROR: entry must be a single line", file=sys.stderr)
        return 1
    # Brief counts UTF-8 characters; ensure it encodes cleanly.
    ENTRY.encode("utf-8")

    with open(out_path, "w", encoding="utf-8") as f:
        f.write(ENTRY)

    print(ENTRY)
    print(f"\n[{char_count} chars -> {out_path}]")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
