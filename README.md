# Santal 33 at the Kitchen Table — A Beginner's Perfume Recipe

[![make.fun bounty](https://make.fun/badge/u-jackxyz72-santal-33-at-the-kitchen-table-a-beginner-e9e311ce.svg)](https://make.fun/bounty/u-jackxyz72-santal-33-at-the-kitchen-table-a-beginner-e9e311ce)
[![rank](https://make.fun/badge/u-jackxyz72-santal-33-at-the-kitchen-table-a-beginner-e9e311ce/janiyabautista613/santal33-kitchen-table-dec23/rank.svg)](https://make.fun/bounty/u-jackxyz72-santal-33-at-the-kitchen-table-a-beginner-e9e311ce)
[![reward](https://make.fun/badge/u-jackxyz72-santal-33-at-the-kitchen-table-a-beginner-e9e311ce/janiyabautista613/santal33-kitchen-table-dec23/reward.svg)](https://make.fun/bounty/u-jackxyz72-santal-33-at-the-kitchen-table-a-beginner-e9e311ce)

Entry for the make.fun bounty [Santal 33 at the Kitchen Table: A Beginner's Perfume Recipe](https://make.fun/bounty/u-jackxyz72-santal-33-at-the-kitchen-table-a-beginner-e9e311ce): a short text (at most 1000 characters) holding one beginner DIY perfume recipe inspired by the publicly known notes of Le Labo Santal 33 — sandalwood, cardamom, iris, violet, ambrox, leather, papyrus and cedar — with grams per ingredient for a 100 gram batch, simple mixing and maceration steps, a curing time, and a clear patch-test safety warning.

## What it does

`main.py` writes the recipe to `entry.txt` in `$MAKEFUN_OUTPUT_DIR` (default `/output`). The formula is a 22% fragrance concentrate in perfumer's alcohol: sandalwood leads at 8.0 g, supported by cedarwood, ambroxan, leather and iris accords, cypriol for the dry papyrus note, and cardamom plus violet leaf for the opening. All nine weighed ingredients sum to exactly 100.0 g. The text is 982 characters, inside the 1–1000 character gate.

## Run

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 -P -s main.py
cat /tmp/out/entry.txt
```

## Test

```sh
python3 test_entry.py
```

Checks the character gate, that all eight Santal 33 notes appear, that the ingredient grams sum to 100.0 g, and that the maceration/curing time and patch-test warning are present.

## License

MIT — see [LICENSE](LICENSE).
