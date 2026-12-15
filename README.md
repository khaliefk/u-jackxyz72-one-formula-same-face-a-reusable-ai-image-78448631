# One Formula, Same Face: A Reusable AI Image Recipe

[![make.fun · u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631](https://make.fun/badge/u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631.svg)](https://make.fun/bounty/u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631)
[![rank](https://make.fun/badge/u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631/khaliefk/u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631/rank.svg)](https://make.fun/bounty/u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631)
[![reward](https://make.fun/badge/u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631/khaliefk/u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631/reward.svg)](https://make.fun/bounty/u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631)

A program that writes one reusable AI image formula (996 characters). The
formula locks Mara Vale with checkable face anchors (brow scar, mole, gap
teeth, widow's-peak, copper jaw-bob), pins a matte gouache style to four
hex colours and one fixed light setup, gives a prompt template with named
slots and defaults for pose, wardrobe, camera and scene, carries Mara
through a dawn market, a rainy tram and a rooftop at dusk, and ends with a
pass/fail checklist for likeness drift, light mismatch and palette creep.

Entry for the [make.fun bounty](https://make.fun/bounty/u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631).

## How it works

`main.py` holds the formula as one fixed string and writes it unchanged on
every run, so the entry text is identical each time it is graded. The
formula itself does the locking: paste the face and style/light blocks
verbatim into every prompt, change only the pose, wardrobe, camera and
scene slots, keep one seed base and fixed character/style reference
strengths, then reject any render that drifts on scar or mole side, eye
spacing, shadow direction, palette or finger count.

## Run

```sh
python3 main.py
```

Writes the formula to `/output/entry.txt` (UTF-8, 996 characters, within
the 1 to 1000 character gate).

## Files

- `main.py` - writes the formula to `/output/entry.txt`
- `README.md` - this file
- `LICENSE` - MIT license

## License

MIT licensed; see `LICENSE`.
