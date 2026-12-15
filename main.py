#!/usr/bin/env python3
"""Write the one-formula same-face entry to the output directory."""
import os
from pathlib import Path

ENTRY = """SAME FACE:fill [],never edit LOCK
LOCK FACE Juno Park,34,Korean,ivory skin,oval-long,almond brown eyes,straight nose,square jaw,left-brow 4mm scar,right eyelid mole,low hairline,black chin bob,left part.
LOCK STYLE matte gouache,dry grain;paper #F2E6D8,red #B23A2E,navy shadow #1F3A4D,mustard #E8A33D;3200K key left 45°,right shadow,no rim.
USE [LOCK FACE]+[LOCK STYLE] verbatim,[SCENE],[POSE],[OUTFIT],[CAMERA],seed [SEED=7319],ref [REF=.85];face>style>scene. Neg:new person,morph,mirrored/flipped face,extra mole/scar,glossy 3D,neon,blue light.
SCENES 1 cafe close-up,3/4 left,scar+mole clear,red coat. 2 rain market full-body,running,navy coat,bob/hairline/scar. 3 night train,left profile close,scar clear,right mole hidden,never mirror,mustard scarf.
QC thumb S1 scar left+mole right,S2 bob/hairline/scar,S3 scar only;mole close-up/crop only.No:ref+.05,max.95,reroll seed.Warm L/shadow R,roles?no:cut non-role colours.Matte/no gloss?no:repeat Neg.Drift:restore LOCK,edit [SCENE] only."""


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")
    print(f"wrote {out_dir / 'entry.txt'} ({len(ENTRY)} chars)")


if __name__ == "__main__":
    main()
