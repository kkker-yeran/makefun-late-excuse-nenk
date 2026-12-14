#!/usr/bin/env python3
"""Write a one-line late excuse to a file (0644)."""

import argparse
import os
import sys
from pathlib import Path

ENTRY = "Sorry I'm late — I left on time, then remembered I have free will and spent 40 minutes in the driveway deciding who to disappoint. You won."


def validate(entry: str) -> str:
    if not entry or not entry.strip():
        raise ValueError("entry must not be empty")
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be a single line")
    return entry.strip()


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description="Write a one-line late excuse.")
    parser.add_argument("output_pos", nargs="?", help="output file path")
    parser.add_argument("-o", "--output", dest="output", help="output file path")
    parser.add_argument("--entry", default=ENTRY, help="entry text (single line)")
    args = parser.parse_args(argv)

    output = args.output or args.output_pos or "/output/entry.txt"
    try:
        entry = validate(args.entry)
    except ValueError as exc:
        parser.error(str(exc))
        return 2

    path = Path(output)
    if path.parent and str(path.parent) not in ("", "."):
        path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(entry + "\n", encoding="utf-8")
    os.chmod(path, 0o644)
    print(entry)
    return 0


if __name__ == "__main__":
    sys.exit(main())
