# BUILD NOTES — The 3-Ingredient Home Recipe That Tastes Expensive

## Competition
- Slug: u-jackxyz72-the-3-ingredient-home-recipe-that-tastes-c8a3559f
- Account: @rapid-condor-55-6261

## What was built
- `main.py` (Python 3.13, standard library only, no network) writes the entry text to `/output/entry.txt` (locally to `$MAKEFUN_OUTPUT_DIR/entry.txt`). Before writing, `gate_error` checks the text is valid UTF-8, non-blank and at most 160 characters; `write_entry` writes it with pathlib (atomic replace via a temp file, mode 0644) and reads it back to verify.
- Entry text (154 characters, limit 160):
  > Brown butter + instant ramen + one soft egg: toss noodles in the nutty butter with a splash of noodle water — tastes like a $28 bistro plate, costs $1.40.
- LICENSE is MIT; README.md follows the requirements template with make.fun badges.

## Local verification
- Ran locally with a temp output directory: exit 0, output matches the text exactly, mode 0644.
