#!/usr/bin/env python3
"""Write the passport same-face formula to the entry output file."""

from pathlib import Path

FORMULA = """PASSPORT: copy FACE+LOOK verbatim; change only [slots].
FACE Mara Voss,58,lighthouse keeper: long oval,eyes one eye-width apart,heavy brows,long nose,narrow mouth,freckled weathered skin,high hairline. Anchors: silver streak LEFT temple only,crescent scar RIGHT cheek,chipped front tooth. Black-grey low braid.
LOOK dry gouache,cream #F0E4CE;navy #23404A,rust #A63D2A,ochre #D98E32 only. Warm 3200K key upper-left,navy shadow right,ochre rim on hair,soft contrast,matte grain,no gloss/neon/blue light.
USE [FACE]+[LOOK]+[SCENE=harbour dawn]+[POSE=standing,gaze left]+[WARDROBE=rust oilskin]+[CAMERA=85mm chest-up],seed 4820,ref .85. New character: swap FACE only.
SCENES 1 cafe close-up: 3 anchors. 2 pier full-body running: streak+braid read far. 3 lamp room LEFT profile: scar hidden,streak clear,never mirror.
QC pass/fail: likeness drift? streak L,scar R? eye gap one width? warm L/cool R+rim? palette creep past 3 colours? 5 fingers? Fail: ref +.05 max .95,reroll seed,edit scene never FACE."""


def pick_output_dir() -> Path:
    """Prefer /output when writable; probe it, else use ./output."""
    assert FORMULA.startswith("PASSPORT:"), "gate: formula header drifted"
    primary = Path("/output")
    try:
        primary.mkdir(parents=True, exist_ok=True)
        probe = primary / ".write-probe"
        probe.write_text("ok", encoding="utf-8")
        probe.unlink()
        return primary
    except OSError:
        fallback = Path("./output")
        fallback.mkdir(parents=True, exist_ok=True)
        return fallback


def validate_formula(text: str) -> None:
    """Reject a truncated or anchor-stripped formula before writing it."""
    if not 1 <= len(text) <= 1000:
        raise ValueError(f"gate: {len(text)} chars")
    if not text.strip():
        raise ValueError("gate: entry is only white space")
    for token in ("Mara Voss", "LEFT temple", "RIGHT cheek", "seed 4820"):
        if token not in text:
            raise ValueError(f"gate: missing anchor {token!r}")


def main() -> None:
    validate_formula(FORMULA)
    out = pick_output_dir() / "entry.txt"
    try:
        out.write_text(FORMULA, encoding="utf-8")
    except OSError:
        fallback = Path("./output")
        fallback.mkdir(parents=True, exist_ok=True)
        out = fallback / "entry.txt"
        out.write_text(FORMULA, encoding="utf-8")
    print(f"wrote {out} ({len(FORMULA)} chars)")


if __name__ == "__main__":
    main()
