"""Assemble Mara's reusable same-face formula block by block.

Block 1 locks the face, block 2 locks style and light, and the
remaining blocks cover reuse slots, proof scenes, and QC checks.
Keeping each block in its own function makes a single trait easy
to swap without touching the rest of the formula.
"""

from pathlib import Path


# Title line: names the character and the paste order for reuse.
def header():
    return ":".join(("SAME FACE", "MARA(paste1+2)"))


# Identity traits, ordered from face shape down to hair.
def face_block():
    traits = [
        "Mara Vale",
        "34",
        "long oval",
        "pointed chin",
        "high cheeks",
        "wide-set almond hazel eyes",
        "thick straight brows",
        "L-brow scar",
        "long straight narrow nose",
        "small mouth",
        "gap teeth",
        "mole under R eye",
        "olive skin",
        "nose freckles/pores",
        "widow's-peak",
        "centre-part copper jaw-bob behind L ear",
    ]
    return "1FACE:" + ",".join(traits) + "."


def style_block():
    medium = ",".join(
        ("matte gouache", "dry-brush", "paper grain", "no photo/3D/gloss")
    )
    palette = "only " + "/".join(
        ("#173F35", "#C96F4A", "#E9C46A", "#F4EAD5")
    )
    lighting = ",".join(
        (
            "3400K key\u219645\u00b0",
            "key:fill3:1",
            "shadow\u2198",
            "teal rim R",
            "catchlight10",
            "mid-contrast",
        )
    )
    return ";".join(("2STYLE+LIGHT:" + medium, palette, lighting)) + "."


def use_block():
    slots = ",".join(
        (
            "[POSE=3/4,eyes to viewer]",
            "[WARDROBE=rust coat]",
            "[CAMERA=85mm waist-up 4:5]",
            "[SCENE=studio]",
        )
    )
    settings = ",".join(
        ("same model", "seed4815+scene#", "char-ref.85", "style-ref.65")
    )
    negatives = ",".join(
        ("lookalike", "age change", "extra fingers", "text", "neon")
    )
    return (
        "3USE:'[1]+[2],"
        + slots
        + "'"
        + settings
        + ".NEG:"
        + negatives
        + ".New face:swap1 only."
    )


def scenes_block():
    scenes = (
        "a)" + ",".join(("dawn market", "oranges", "scar+gap")) + ".",
        "b)" + ",".join(("rain tram", "wet bob", "mole/chin hold")) + ".",
        "c)" + ",".join(("roof dusk", "wind bob", "peak/eyes hold")) + ".",
    )
    return "4SCENES:" + "".join(scenes) + "Light fixed."


def qc_block():
    checks = ";".join(
        (
            "scar/mole sides,eye spacing,gap,hairline exact",
            "shadow\u2198,rim R,catchlight10",
            "palette-only",
            "5 unfused fingers",
            "grain not wax",
        )
    )
    fixes = ";".join(
        ("seed+1", "face inpaint.35", "restate light,never mirror")
    )
    return "5QC PASS:" + checks + ".FAIL:" + fixes + "."


def build_entry():
    blocks = (
        header(),
        face_block(),
        style_block(),
        use_block(),
        scenes_block(),
        qc_block(),
    )
    # A dropped block would silently break the reuse formula.
    assert all(block.strip() for block in blocks), "empty block"
    entry = "\n".join(blocks)
    assert 1 <= len(entry) <= 1000, len(entry)
    return entry


def write_entry(text):
    for candidate in (Path("/output/entry.txt"), Path("output/entry.txt")):
        try:
            candidate.parent.mkdir(parents=True, exist_ok=True)
            candidate.write_text(text, encoding="utf-8")
            return candidate
        except OSError:
            continue
    raise OSError("no writable output path")


def main():
    entry = build_entry()
    assert 1 <= len(entry) <= 1000, len(entry)
    write_entry(entry)


if __name__ == "__main__":
    main()
