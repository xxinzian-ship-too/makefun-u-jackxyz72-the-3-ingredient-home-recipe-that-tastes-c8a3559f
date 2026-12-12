#!/usr/bin/env python3
"""The 3-Ingredient Home Recipe That Tastes Expensive - make.fun program/v1 entry.

Writes one text to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt
for local checks). Runs on Python 3.13, standard library only; no network.
The text is validated against the competition gate BEFORE anything is
written: a missing/blank text or a text over the character limit fails
loudly (a clear message and a non-zero exit) instead of leaving a bad
file behind a success exit code.
"""
import os
import sys
from pathlib import Path

TEXT = 'Brown butter + instant ramen + one soft egg: toss noodles in the nutty butter with a splash of noodle water — tastes like a $28 bistro plate, costs $1.40.'
MAX_CHARS = 160
OUT_NAME = "entry.txt"
MARKERS = ()
# Validated writer: gate first, then atomic write with read-back check.


def gate_error(text: str) -> str | None:
    """Return an error message if text fails the competition gate, else None."""
    if not text.strip():
        return "gate: text is empty or only whitespace"
    if len(text) > MAX_CHARS:
        return f"gate: text is {len(text)} characters, over the {MAX_CHARS} limit"
    for marker in MARKERS:
        if marker not in text:
            return f"gate: text is missing required element {marker!r}"
    try:
        text.encode("utf-8")
    except UnicodeEncodeError as exc:
        return f"gate: text is not valid UTF-8: {exc}"
    return None


def write_entry(text: str, out_dir: str) -> int:
    """Write text plus a trailing newline to out_dir/entry.txt, then verify it."""
    path = Path(out_dir) / OUT_NAME
    tmp_path = path.with_suffix(".txt.tmp")
    try:
        path.parent.mkdir(parents=True, exist_ok=True)
        tmp_path.write_text(text + "\n", encoding="utf-8", newline="\n")
        tmp_path.chmod(0o644)
        tmp_path.replace(path)
    except OSError as exc:
        print(f"error: could not write {path}: {exc}", file=sys.stderr)
        try:
            tmp_path.unlink()
        except OSError:
            pass
        return 1
    with open(path, encoding="utf-8", newline="\n") as f:
        written = f.read()
    if written != text + "\n":
        print(f"error: wrote {path} but contents do not match", file=sys.stderr)
        return 1
    print(f"wrote {path} ({len(text)} characters)")
    return 0


def main() -> int:
    error = gate_error(TEXT)
    if error is not None:
        print(error, file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return write_entry(TEXT, out_dir)


if __name__ == "__main__":
    raise SystemExit(main())
