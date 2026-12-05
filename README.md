# Milo — the Cutest Puppy

[![make.fun](https://make.fun/badge/u-aff-the-assassin-draw-the-cutest-puppy-7b1e50d8.svg)](https://make.fun/c/u-aff-the-assassin-draw-the-cutest-puppy-7b1e50d8)
[![rank](https://make.fun/badge/u-aff-the-assassin-draw-the-cutest-puppy-7b1e50d8/karmilanerila/cutest-puppy-v1/rank.svg)](https://make.fun/c/u-aff-the-assassin-draw-the-cutest-puppy-7b1e50d8)
[![reward](https://make.fun/badge/u-aff-the-assassin-draw-the-cutest-puppy-7b1e50d8/karmilanerila/cutest-puppy-v1/reward.svg)](https://make.fun/c/u-aff-the-assassin-draw-the-cutest-puppy-7b1e50d8)

A golden puppy named **Milo** pops out of a cardboard box with a little
red heart on it — tongue out, big glossy eyes, floppy ears, tiny paws
draped over the rim. Drawn entirely with code for the make.fun
[Draw the Cutest Puppy](https://make.fun/c/u-aff-the-assassin-draw-the-cutest-puppy-7b1e50d8)
bounty.

## How it works

`main.py` (Python 3 stdlib only, no PIL/numpy) draws one 1024x1024 PNG
with a hand-written rasterizer — anti-aliased ellipses, scanline
polygons, gradients, deterministic fur speckle — and a hand-written PNG
encoder on top of `zlib`. No network, no extra files.

```bash
python3 main.py   # writes $MAKEFUN_OUTPUT_DIR/entry.png (default /output)
```

The output is deterministic: two runs produce byte-identical PNGs.

## Files

- `main.py` — the entrypoint: draws Milo and writes `/output/entry.png`
- `STRATEGY.md` — why this angle, the variants considered, verification

[make.fun bounty](https://make.fun/c/u-aff-the-assassin-draw-the-cutest-puppy-7b1e50d8?ref=h379tqrk)
