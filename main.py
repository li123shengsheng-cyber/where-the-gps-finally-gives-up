#!/usr/bin/env python3
"""Where the GPS Finally Gives Up.

A tiny program that writes the one line a navigation device says out loud
at the moment it finally gives up on you, to /output/entry.txt.

The line was chosen, not generated: it is the GPS itself speaking, in its
flat, faintly passive-aggressive voice, blaming the driver and walking
away from the job. No stock "recalculating", no signal-loss cliche, no
description of a device -- just the device, done.

Gate (sealed scorer): /output/entry.txt must be UTF-8 text of 1 to 200
characters, not only white space. This program validates that before it
writes, and refuses to write anything that would fail the gate.

Usage:
    python3 main.py [--out PATH] [--print]
"""

import argparse
import sys

# The entry: the GPS, finally giving up, out loud.
ENTRY = (
    "I've rerouted you four times and you're still in a field. "
    "This is a you problem now. Goodbye."
)

# The gate this bounty seals: 1 to 200 characters, not only whitespace.
MIN_CHARS = 1
MAX_CHARS = 200

DEFAULT_OUT = "/output/entry.txt"


def validate(text: str) -> None:
    """Enforce the gate locally; raise ValueError on anything invalid."""
    if not isinstance(text, str):
        raise ValueError("entry must be text")
    if not text.strip():
        raise ValueError("entry must not be only white space")
    if not MIN_CHARS <= len(text) <= MAX_CHARS:
        raise ValueError(
            f"entry must be {MIN_CHARS} to {MAX_CHARS} characters, "
            f"got {len(text)}"
        )
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--out",
        default=DEFAULT_OUT,
        help="where to write entry.txt (default: /output/entry.txt)",
    )
    parser.add_argument(
        "--print",
        action="store_true",
        help="also print the line to stdout",
    )
    args = parser.parse_args(argv)

    validate(ENTRY)

    with open(args.out, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")

    # Read the file back and re-validate it: the artifact on disk, not just
    # the string in memory, is what the gate scores.
    with open(args.out, encoding="utf-8") as f:
        written = f.read()
    validate(written.strip("\n"))
    if written.strip("\n") != ENTRY:
        raise ValueError("round-trip check failed: file differs from entry")

    if args.print:
        print(ENTRY)
    return 0


if __name__ == "__main__":
    sys.exit(main())
