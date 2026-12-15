#!/usr/bin/env python3
"""One Formula, Same Face: a reusable AI image recipe (make.fun entry).

Writes one tight formula (<=1000 chars) to entry.txt in the output
directory: a verbatim face lock, a style+light lock, a slotted prompt
template, the same character in three scenes, and a pass/fail checklist.
Only the slots change between scenes; the locks are pasted, never
re-described, which is what stops likeness drift.
"""

import os
from pathlib import Path

ENTRY = """SAME FACE: Nara Vell, 34 (*=verbatim; new cast=swap FACE)
FACE*: long-oval, high cheekbones, narrow chin; amber almond eyes 1 eye-width apart, low straight brows, narrow nose, thin/full lips; 3mm mole under left mouth, scar right brow; olive skin+pores+freckles; centre-part black jaw-bob, blunt hairline, no fringe.
STYLE+LIGHT*: 35mm film, grain, unretouched; only teal#173F3A, amber#D9A05B, rust#9C4A2F; 3200K key 45° left, teal rim rear-right, low contrast, top-left catchlights.
TEMPLATE: "[FACE*]+[STYLE+LIGHT*] {SCENE=rainy tram,dusk}{POSE=stand,gaze lens}{WARDROBE=coat}{CAMERA=85mm waist}; seed/ref fixed. Neg: new/younger face, extra mole, daylight, neon, cartoon, plastic."
SCENES (slots): 1 tram/coat 2 dawn bakery/rust scarf/close-up 3 night train/sweater/3/4-view; mole+scar seen.
CHECK fail=reject: mole/scar/bob, eye spacing/shape, brows/lips same (no drift)? Key/catchlights left? 3 colours only (no creep)? Grain/pores, 5 fingers, ears ok? Fix: re-paste locks, 1 slot, re-roll."""


def main() -> None:
    # Gate: UTF-8 text of 1-1000 characters, not only whitespace.
    assert 1 <= len(ENTRY) <= 1000, len(ENTRY)
    assert ENTRY.strip() == ENTRY
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
