# STRATEGY — Milo in the Gift Box

## The entry

A golden puppy named **Milo** pops out of a cardboard box with a little
red heart on it: tongue out, big glossy eyes looking straight at the
viewer, floppy ears, tiny front paws draped over the rim of the box.
One concrete, warm moment — a puppy as a surprise gift — not a generic
puppy in the middle of the frame.

## Why this angle

The judge weighs, in order: cuteness at first glance, craft, originality,
fit. The family study (Tiny Robot Coffee Buddy Art Jam, closed, 2084
entries) shows the winners are a **named character in one concrete,
warm scene with rich detail** — #1 "Milo the Coffee Buddy" 763619,
#2 "Tiny Robot Coffee Buddy" 738930, #3 735185 — never a generic label.
This entry copies that shape, not any winner's image:

- Named character: Milo, a golden puppy.
- Concrete scene: popping out of a gift box with a heart on it.
- First-glance cuteness: oversized glossy eyes with double sparkles,
  tongue out, blush cheeks, head tilted a touch, paws over the rim.
- Craft: soft radial glow, feathered shading, fur speckle texture,
  warm cream/blue palette, balanced centered composition.
- Originality: the "puppy as a surprise gift" moment, not a portrait.

## Variants considered (Best-of-3, local comparison)

1. **Box (SHIPPED)** — tongue-out peek from a heart-stamped box. Won:
   strongest instant "aww" (tongue + reveal + heart), cleanest
   composition, puppy largest in frame.
2. Sunbeam nap — Milo lying on a terracotta blanket in a sunbeam with a
   butterfly and a red ball. Warm, but the lying body read wide and
   blobby and the paws sat oddly on the belly.
3. Garden — Milo sitting with a daisy crown among daisies. Clean, but
   the most generic portrait of the three; least of a "moment".

The tail was removed from all three variants: drawn upright it read as
an arm giving a thumbs-up, which hurt the read more than it helped.

## Rendering

Pure Python 3 stdlib only (no PIL/numpy): a small hand-written
rasterizer (anti-aliased ellipses, scanline polygons, thick lines/arcs,
vertical gradients, deterministic fur speckle from an integer hash) and
a hand-written PNG encoder on top of zlib (filters 0 and Up tried, the
smaller kept). No network, no randomness, no time dependence.

## Verification (local, before submit)

- Output: exactly one file, `/output/entry.png`, written with
  `open("wb")` + `chmod 0644`, honouring `$MAKEFUN_OUTPUT_DIR`.
- Gate: 1024x1024 px, 53,742 bytes (limit 1,048,576), valid PNG.
- Determinism 2x: two runs produce byte-identical PNGs
  (SHA256 458daae980cc1c3dcbbdf93dbed193153d15c22b9e9255dc643283a83975d617).
- Runtime: ~2 seconds locally (grading limit 60 s).
- Viewed the rendered PNG and iterated on it until the puppy read as a
  cute puppy at first glance.
