#!/usr/bin/env python3
"""Entry program: three-ingredient recipe, one line out.

Standard library only. The line is checked before any file appears,
so a bad line exits non-zero instead of leaving a broken entry.txt.
"""
import os
import sys
from pathlib import Path

ENTRY_LINE = 'Brown butter + instant ramen + one soft egg: toss noodles in the nutty butter with a splash of noodle water — tastes like a $28 bistro plate, costs $1.40.'
LIMIT = 160
# Gate first, write second: nothing lands on disk for a bad line.


def check_line(line):
    """None when the line is fit to ship, else a short reason."""
    if not line or not line.strip():
        return "line is blank"
    if "\n" in line or "\r" in line:
        return "line spans more than one line"
    if len(line) > LIMIT:
        return f"line runs {len(line)} chars, limit is {LIMIT}"
    return None


def emit_entry(line, folder):
    """Drop line + newline into folder/entry.txt, atomically."""
    folder = Path(folder)
    folder.mkdir(parents=True, exist_ok=True)
    final = folder / "entry.txt"
    staging = folder / ".entry.txt.part"
    payload = line + "\n"
    try:
        staging.write_text(payload, encoding="utf-8", newline="\n")
        staging.chmod(0o644)
        staging.replace(final)
    except OSError as problem:
        print(f"write failed for {final}: {problem}", file=sys.stderr)
        staging.unlink(missing_ok=True)
        return 1
    if final.read_text(encoding="utf-8", newline="\n") != payload:
        print(f"read-back mismatch on {final}", file=sys.stderr)
        return 1
    print(f"entry.txt ready ({len(line)} chars) in {folder}")
    return 0


def run():
    complaint = check_line(ENTRY_LINE)
    if complaint:
        print(complaint, file=sys.stderr)
        return 1
    destination = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return emit_entry(ENTRY_LINE, destination)


if __name__ == "__main__":
    raise SystemExit(run())
