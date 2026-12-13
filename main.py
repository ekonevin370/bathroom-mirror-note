#!/usr/bin/env python3
"""The Funniest One-Line Note You'd Stick on a Bathroom Mirror — make.fun entry.

Writes one bathroom-mirror note (1-140 chars) to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt).
"""

import os
import sys

# A housemate note, not a partner one: an accusation, two bits of
# house admin, then a compliment that undercuts the complaint.
# Sharpened on a read-aloud pass: "fancy" gives Dave a motive worth
# denying, the dash makes the opening feel dashed off on a sticky
# note, and "hair's" keeps the grudging compliment brisk.
_ACCUSATION = "Dave — I know it's you using my fancy shampoo."
_ADMIN = "Bins are out, rent's due Friday,"
_SIGN_OFF = "and annoyingly your hair's never looked better x"

ENTRY = f"{_ACCUSATION} {_ADMIN} {_SIGN_OFF}"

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
