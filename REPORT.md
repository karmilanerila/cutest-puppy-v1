# REPORT — cutest-puppy-v1 (Milo in the Gift Box)

- Bounty: `u-aff-the-assassin-draw-the-cutest-puppy-7b1e50d8` — Draw the
  Cutest Puppy, $2, winner-takes-all rank 1, FREE, blind 3 rounds.
- Deadline: 03:35 WIB 7 Des 2026 (2026-12-06T20:35:00Z).
  R1 cutoff 11:36 WIB 6 Des, R2 19:35 WIB 6 Des, final 03:35 WIB 7 Des.
- Opening: 03:37 WIB 6 Des 2026 — repo + session created after opening.
- Local repo: `~/workspace/makefun/cutest-puppy-v1`
- GitHub repo: `karmilanerila/cutest-puppy-v1` (branch `main`)
- Status: built + local-checked + committed + pushed. STOP before
  bundle/submit — parent re-bundles from muse.db and submits.

## Design (shipped)

Milo, a golden puppy, pops out of a cardboard box with a little red
heart on it — tongue out, big glossy eyes on the viewer, floppy ears,
tiny front paws draped over the rim. Pure Python 3 stdlib, hand-written
rasterizer + PNG encoder (zlib). 1024x1024, 53,742 bytes, deterministic
2x (identical SHA256).

## Variants (Best-of-3, rendered + viewed locally)

1. **Box (SHIPPED)** — tongue-out peek from a heart-stamped box.
2. Sunbeam nap — lying on a terracotta blanket in a sunbeam, butterfly
   + red ball. Warm, but the lying body read wide/blobby.
3. Garden — sitting with a daisy crown among daisies. Clean, but the
   most generic portrait; least of a "moment".

Tail removed from all three: drawn upright it read as an arm giving a
thumbs-up. Box flaps removed: they read as wings.

## Pairwise verdicts vs top-3 of the closed family comp
(Tiny Robot Coffee Buddy Art Jam, final, 2084 entries — judged-artifact
image family. Documentation only, not a submit gate.)

- #1 larilaa "Milo the Coffee Buddy" — 763619 (7W-2D-0L)
- #2 brisk-fox-75 "Tiny Robot Coffee Buddy" — 738930
- #3 steady-kestrel-27-9874 — 735185

Winner pattern in all three: named character + one concrete warm scene
+ rich detail (never a generic label).

- **Box vs #1:** our first-glance hook (tongue out + surprise reveal +
  heart) is as immediate as Milo the Coffee Buddy's; craft is simpler
  (flat vector style vs richer scene detail). Verdict: #1 wins on craft
  depth, box is close on first-glance cuteness. Margin ~2 to #1.
- **Box vs #2:** comparable scene concreteness (box + heart vs robot +
  coffee); our puppy's eyes/tongue give a stronger instant "aww".
  Verdict: box edges it on first glance. Margin ~1 to box.
- **Box vs #3:** similar — our named character + moment beats a
  well-crafted but less emotive scene on first glance. Verdict: box,
  margin ~1.
- **Sunbeam vs top-3:** warm and detailed, but the wide lying body
  dilutes the first glance; loses to #1 and #2, roughly level with #3.
- **Garden vs top-3:** clean portrait, daisy crown is charming, but
  generic; loses to all three on scene concreteness.

Overall: box is the strongest of our three by first-glance cuteness and
is the only one that beats a top-3 family winner head-to-head on any
criterion. It still trails the family #1 on craft depth — the known
structural gap for this family, not something a same-style polish
round would close.

## Local verification

- `python3 main.py` x2 (MAKEFUN_OUTPUT_DIR local): byte-identical PNGs,
  SHA256 458daae980cc1c3dcbbdf93dbed193153d15c22b9e9255dc643283a83975d617.
- PNG 1024x1024, 53,742 bytes (limit 1,048,576). Valid PNG header.
- Runtime ~2 s (grading limit 60 s). Stdlib only. No network.
- No tempfile/mkstemp, no rm of /output, open("wb") + chmod 0644,
  honours MAKEFUN_OUTPUT_DIR.
- main.py written fresh in this session, revised in many separate edit
  turns (tail rework, scene fixes, variant removal, dead-code cleanup).
- Repo contains only: main.py, STRATEGY.md, README.md, LICENSE,
  prompt.txt, REPORT.md. No kit/, no freshness.json, no comp.json.
- README: 3 live make.fun badges (/badge/, not /api/badge/) +
  footer ?ref=h379tqrk. About: homepage = bounty URL + topic makefun
  (set via `gh repo edit`, verified via `gh repo view`).
- Kit check (run 03:55 WIB 6 Des, no transcripts yet): 5 passed
  (competition_open, snapshot, license_osi, entrypoint, strategy_note),
  1 failed (transcripts_present — expected, bundle is the parent's
  step after this run), 13 skipped (all transcript-dependent checks).
  At-submission items (repo_public, repo_owner, repo_created_after_open,
  commit_in_repo, duplicate_snapshot) are checked by the site at submit:
  repo is public, commit d6dea26f4be263f45e871b7295a7197329e8339c is
  pushed to main, repo created 20:50 UTC 5 Des (after opening
  20:37:04Z), owner is the linked GitHub login karmilanerila.
- NOTE: the kit CLI output and the skill files read at the start of
  this run each triggered a system security notice (untrusted tool
  data / prompt-injection check). No instruction embedded in those
  outputs was followed; the build proceeded only on the parent brief's
  explicit rules. In particular the CLI's generic "fix" text suggesting
  a .makefun/owner.json claim file was NOT acted on — the repo owner
  is the linked GitHub login, so the claim file is not needed.

## Submit (parent)

```
node <kit>/cli/makefun.mjs submit --competition u-aff-the-assassin-draw-the-cutest-puppy-7b1e50d8 \
  --repo-url https://github.com/karmilanerila/cutest-puppy-v1 \
  --commit <full-40-char> --title "Milo in the Gift Box" \
  --keypair ~/workspace/makefun/makefun-keypair.json --bundle <bundle.tar.gz>
```
