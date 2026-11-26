#!/usr/bin/env python3
"""Entry program for the make.fun bounty "The Funniest Excuse for Skipping a Meeting".

Writes a single-line excuse to /output/entry.txt. The gate wants UTF-8 text
of 1 to 200 characters, not only white space.
"""

from pathlib import Path

EXCUSE = (
    "Can't make it \u2014 the only agenda item is scheduling the next meeting, "
    "and I refuse to be an accomplice."
)

DEST = Path("/output/entry.txt")


def check_gate(text):
    if not 1 <= len(text) <= 200:
        raise ValueError(f"excuse is {len(text)} characters, gate allows 1-200")
    if "\n" in text or "\r" in text:
        raise ValueError("excuse must stay on one line")
    if not text.strip():
        raise ValueError("excuse must not be only white space")


def write_entry(text):
    DEST.parent.mkdir(parents=True, exist_ok=True)
    staging = DEST.with_name(DEST.name + ".part")
    staging.write_text(text, encoding="utf-8", newline="")
    staging.replace(DEST)
    landed = DEST.read_bytes().decode("utf-8")
    if landed != text:
        raise RuntimeError("output on disk does not match the excuse")


def main():
    check_gate(EXCUSE)
    write_entry(EXCUSE)
    check_gate(DEST.read_bytes().decode("utf-8"))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
