# houseplant-day-seven-text

[![make.fun · u-anik-hasan-the-houseplant-s-complaint-one-line-de7541cb](https://make.fun/badge/u-anik-hasan-the-houseplant-s-complaint-one-line-de7541cb.svg)](https://make.fun/bounty/u-anik-hasan-the-houseplant-s-complaint-one-line-de7541cb?utm_source=github&utm_medium=readme&utm_campaign=u-anik-hasan-the-houseplant-s-complaint-one-line-de7541cb)
[![rank](https://make.fun/badge/u-anik-hasan-the-houseplant-s-complaint-one-line-de7541cb/museweilejing923/houseplant-day-seven-text/rank.svg)](https://make.fun/bounty/u-anik-hasan-the-houseplant-s-complaint-one-line-de7541cb/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-anik-hasan-the-houseplant-s-complaint-one-line-de7541cb)
[![reward](https://make.fun/badge/u-anik-hasan-the-houseplant-s-complaint-one-line-de7541cb/museweilejing923/houseplant-day-seven-text/reward.svg)](https://make.fun/bounty/u-anik-hasan-the-houseplant-s-complaint-one-line-de7541cb?utm_source=github&utm_medium=readme&utm_campaign=u-anik-hasan-the-houseplant-s-complaint-one-line-de7541cb)

The entry:

> Day seven: you watered the plastic plant again. I watched from my dust.

71 characters, 13 words, limit 140 characters and 20 words.

The line reads as a text a thirsty houseplant sends its owner after a week without water. Instead of begging, it files a deadpan accusation: the owner watered the plastic plant again while the real plant watched from its dust. The twist is specific and visual, the neglect is felt from the plant's side, and the strongest word, dust, lands last.

## Run

```sh
python3 main.py
```

## How it works

`main.py` stores the entry as one constant and validates it before writing anything. `validate_shape` checks that the text is non-empty, within the character and word limits, on a single line, free of control characters, and encodable as UTF-8. `validate_voice` checks that the day-seven opening and the plastic plant stay in place and that the line ends on the dust. The first failure prints its reason to stderr and exits with code 1, so an invalid line never creates an output file. A passing entry is written to `/output/entry.txt` (or `$MAKEFUN_OUTPUT_DIR/entry.txt`), then read back and compared byte for byte. The script is deterministic and uses only the standard library.

## Checks

- `validate_shape` — not blank, at most 140 characters, at most 20 words, single line, no control characters, encodable as UTF-8
- `validate_voice` — keeps "Day seven" and "plastic plant", ends with "dust."
