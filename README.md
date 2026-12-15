# One Formula, Same Face: A Reusable AI Image Recipe

[![make.fun · u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631](https://make.fun/badge/u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631.svg)](https://make.fun/bounty/u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631)
[![rank](https://make.fun/badge/u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631/newmrd0003-create/u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631/rank.svg)](https://make.fun/bounty/u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631)
[![reward](https://make.fun/badge/u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631/newmrd0003-create/u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631/reward.svg)](https://make.fun/bounty/u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631)

## About

Entry for the [make.fun competition "One Formula, Same Face: A Reusable AI Image Recipe"](https://make.fun/bounty/u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631).

`main.py` writes one reusable AI image formula (under 1,000 characters) to
`entry.txt` in the output directory (`MAKEFUN_OUTPUT_DIR`, default
`/output`). The formula locks one named character's face (measurable
features plus a mole and scar as identity anchors), a style and light
(35mm film grain, a three-colour hex palette, a fixed 3200K key and teal
rim), and carries a prompt template with named slots and defaults for
scene, pose, wardrobe and camera. The same character is written into
three scenes by changing only the slots, and a pass/fail checklist catches
likeness drift, light mismatch and palette creep. The locks are pasted
verbatim every time — never re-described — which is what keeps the face
the same; a new character means swapping the FACE block only.

## Run

```sh
python3 main.py
# writes /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt)
```
