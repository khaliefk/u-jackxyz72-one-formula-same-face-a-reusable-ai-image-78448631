"""Write the same-face AI image formula to /output/entry.txt."""

from pathlib import Path

ENTRY = """SAME FACE:MARA(paste1+2)
1FACE:Mara Vale,34,long oval,pointed chin,high cheeks,wide-set almond hazel eyes,thick straight brows,L-brow scar,long straight narrow nose,small mouth,gap teeth,mole under R eye,olive skin,nose freckles/pores,widow's-peak,centre-part copper jaw-bob behind L ear.
2STYLE+LIGHT:matte gouache,dry-brush,paper grain,no photo/3D/gloss;only #173F35/#C96F4A/#E9C46A/#F4EAD5;3400K key↖45°,key:fill3:1,shadow↘,teal rim R,catchlight10,mid-contrast.
3USE:'[1]+[2],[POSE=3/4,eyes to viewer],[WARDROBE=rust coat],[CAMERA=85mm waist-up 4:5],[SCENE=studio]'same model,seed4815+scene#,char-ref.85,style-ref.65.NEG:lookalike,age change,extra fingers,text,neon.New face:swap1 only.
4SCENES:a)dawn market,oranges,scar+gap.b)rain tram,wet bob,mole/chin hold.c)roof dusk,wind bob,peak/eyes hold.Light fixed.
5QC PASS:scar/mole sides,eye spacing,gap,hairline exact;shadow↘,rim R,catchlight10;palette-only;5 unfused fingers;grain not wax.FAIL:seed+1;face inpaint.35;restate light,never mirror."""


def main() -> None:
    assert 1 <= len(ENTRY) <= 1000, len(ENTRY)
    try:
        out = Path("/output/entry.txt")
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(ENTRY, encoding="utf-8")
    except OSError:
        out = Path("output/entry.txt")
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
