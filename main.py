#!/usr/bin/env python3
"""Reusable same-face image recipe for the make.fun entry.

The trick is boring on purpose: two lock blocks are pasted word for
word into every generation, and only four named slots are allowed to
move. Re-describing a face in fresh words is what makes it drift, so
this recipe forbids paraphrase and gives a reject checklist instead.
"""

import os
from pathlib import Path

# Face lock: measurable geometry first, then two marks no other cast
# member shares, then skin and hair. Swap this block alone to recast.
FACE_LOCK = (
    "Nara Vell, 34: long-oval, high cheekbones, narrow chin; amber "
    "almond eyes one eye-width apart, low straight brows, narrow "
    "nose, thin/full lips; 3mm mole under left mouth, scar through "
    "right brow; olive skin, pores, freckles; centre-part black "
    "jaw-bob, blunt hairline, no fringe."
)

# Style lock: one film stock, three colours only, one key direction.
# Palette creep and a flipped key are the two fastest likeness killers
# after the face itself, so both are pinned with numbers, not vibes.
STYLE_LOCK = (
    "35mm film, grain, unretouched; only teal #173F3A, amber "
    "#D9A05B, rust #9C4A2F; 3200K key 45° camera-left, teal rim "
    "rear-right, low contrast, catchlights top-left."
)

RECIPE = f"""SAME FACE FORMULA (*=paste verbatim, never paraphrase)
FACE*: {FACE_LOCK}
STYLE+LIGHT*: {STYLE_LOCK}
TEMPLATE: "[FACE*] [STYLE+LIGHT*] {{SCENE=rainy tram,dusk}} {{POSE=stand,gaze lens}} {{WARDROBE=coat}} {{CAMERA=85mm waist}}; fixed seed+ref. Neg: new/younger face, extra mole, daylight, neon, cartoon, plastic."
SCENES (slots only): 1 tram/coat 2 dawn bakery/rust scarf/close-up 3 night train/sweater/3-4 view; mole+scar seen.
REJECT: mole/scar/bob/eyes/brows moved? key flipped? 4th colour? grain/pores gone, fingers/ears wrong? FIX: re-paste locks, 1 slot, re-roll. Recast=swap FACE*."""


def emit() -> Path:
    """Write the recipe where the grader expects it, length-checked."""
    assert 1 <= len(RECIPE) <= 1000, f"recipe is {len(RECIPE)} chars"
    assert RECIPE == RECIPE.strip()
    target_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    target_dir.mkdir(parents=True, exist_ok=True)
    target = target_dir / "entry.txt"
    target.write_text(RECIPE + "\n", encoding="utf-8")
    return target


if __name__ == "__main__":
    emit()
