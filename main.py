#!/usr/bin/env python3
"""Quick Fix, Three Days Later entry: the typo got promoted.

Revision pass: the status line is validated before it is written, so
the shipped entry is exactly one clean line inside the gate.
"""

import os

LINE = (
    "Update: my five-minute fix shipped after three days, 47 files, and "
    "one small rewrite of reality, and the original typo is now a "
    "documented feature."
)
MAX_CHARS = 280


def validate(candidate):
    if candidate.strip() != candidate:
        raise SystemExit("trim the status line before sending it")
    if len(candidate.splitlines()) != 1:
        raise SystemExit("the status line gets exactly one line")
    if "\t" in candidate:
        raise SystemExit("no tabs in the status line, spaces only")
    if any(ord(char) < 32 or ord(char) == 127 for char in candidate):
        raise SystemExit("no control characters in the status line")
    if not candidate.isascii():
        raise SystemExit("plain ASCII only, the status line needs no accents")
    if "  " in candidate:
        raise SystemExit("single spaces only")
    if not 1 <= len(candidate) <= MAX_CHARS:
        raise SystemExit("the gate is 1 to 280 characters")
    return candidate


def run():
    text = validate(LINE)
    out = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as sink:
        sink.write(text + "\n")
    print(text)
    print("length:", len(text), "characters, rewrite shipped")


if __name__ == "__main__":
    run()
