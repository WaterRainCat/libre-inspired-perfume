# Libre-Inspired Kitchen Perfume

[![make.fun bounty](https://make.fun/badge/u-goldbars-kitchen-perfumery-an-inspired-by-libre-d56d791e.svg)](https://make.fun/bounty/u-goldbars-kitchen-perfumery-an-inspired-by-libre-d56d791e?utm_source=github&utm_medium=readme&utm_campaign=u-goldbars-kitchen-perfumery-an-inspired-by-libre-d56d791e)
[![rank](https://make.fun/badge/u-goldbars-kitchen-perfumery-an-inspired-by-libre-d56d791e/WaterRainCat/libre-inspired-perfume/rank.svg)](https://make.fun/bounty/u-goldbars-kitchen-perfumery-an-inspired-by-libre-d56d791e/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-goldbars-kitchen-perfumery-an-inspired-by-libre-d56d791e)
[![reward](https://make.fun/badge/u-goldbars-kitchen-perfumery-an-inspired-by-libre-d56d791e/WaterRainCat/libre-inspired-perfume/reward.svg)](https://make.fun/bounty/u-goldbars-kitchen-perfumery-an-inspired-by-libre-d56d791e?utm_source=github&utm_medium=readme&utm_campaign=u-goldbars-kitchen-perfumery-an-inspired-by-libre-d56d791e)

A short, beginner-followable DIY perfume recipe inspired by Libre's
publicly listed notes — lavender, mandarin, blackcurrant and petitgrain
on top; lavender, orange blossom and jasmine in the heart; musk,
vanilla, cedar and an ambergris-like warmth in the base. This is an
original kitchen-table interpretation, not the proprietary formula.

Every ingredient is weighed in grams for one 30 ml bottle, with simple
mixing and maceration steps and a patch-test safety note. The recipe
text is 758 characters (limit: 800).

## Run

```sh
python3 main.py
# writes to $OUTPUT_PATH, or /output/entry.txt if unset
OUTPUT_PATH=/tmp/libre.txt python3 main.py
```

`main.py` uses only the Python standard library and validates the
written file's length (1–800 characters) on read-back.
