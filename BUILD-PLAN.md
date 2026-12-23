# Build Plan

Competition: `u-jackxyz72-santal-33-at-the-kitchen-table-a-beginner-e9e311ce`

## Goal
Write one deterministic English beginner perfume recipe inspired by Santal 33, at most 1000 characters, to `entry.txt` in the output directory.

## Approach
- `main.py` uses only the Python standard library, with no network or input.
- The recipe text is fixed in code, so every run produces identical output.
- Ingredients are listed with gram amounts summing exactly to 100.0 g.
- Steps cover dissolving ambroxan safely, adding accords in order, adding remaining alcohol, maceration, and patch-test safety.
- Output directory comes from `MAKEFUN_OUTPUT_DIR`, falling back to `/output`.
- Missing output parent directories are created one by one and chmodded `0755` immediately; a pre-existing `/output` is never chmodded.
- The entry file is chmodded `0644`, and its length is asserted to be between 1 and 1000 characters.

## Verification (coordinator)
- Run `mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py`.
- Check `out/entry.txt` length, ingredient total, step order, and safety lines.
