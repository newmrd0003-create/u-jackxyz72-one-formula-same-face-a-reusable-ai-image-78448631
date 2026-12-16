# One Formula, Same Face — a reusable AI image recipe

[![make.fun · u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631](https://make.fun/badge/u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631.svg)](https://make.fun/bounty/u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631)
[![rank](https://make.fun/badge/u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631/newmrd0003-create/u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631/rank.svg)](https://make.fun/bounty/u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631)
[![reward](https://make.fun/badge/u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631/newmrd0003-create/u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631/reward.svg)](https://make.fun/bounty/u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631)

Entry for the make.fun competition
[One Formula, Same Face: A Reusable AI Image Recipe](https://make.fun/bounty/u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631).

## What it does

Running `main.py` writes a single reusable image formula, capped at
1,000 characters, to `entry.txt` inside `MAKEFUN_OUTPUT_DIR`
(default `/output`).

The formula has five parts:

1. A **face lock** — measurable features plus a mole and a brow scar
   that act as identity anchors for one named character.
2. A **style and light lock** — 35mm grain, a three-colour hex
   palette, a fixed 3200K key from camera-left and a teal rim.
3. A **slotted template** — scene, pose, wardrobe and camera each
   carry a default, so a new shot edits slots, not locks.
4. **Three scenes** proving the same character survives a tram stop,
   a bakery at dawn and a night train by slot changes alone.
5. A **reject checklist** — likeness drift, a flipped key or palette
   creep each fail the image, with the fix spelled out.

Both locks are pasted verbatim on every generation. Paraphrasing a
face is exactly how it stops being the same face, so the recipe bans
it; casting someone new means swapping the face block and nothing
else.

## Run it

```sh
python3 main.py
# writes /output/entry.txt, or $MAKEFUN_OUTPUT_DIR/entry.txt
```
