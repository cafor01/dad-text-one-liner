# dad-text-one-liner
[![make.fun · u-ikancesi-text-from-dad-3289d175](https://make.fun/badge/u-ikancesi-text-from-dad-3289d175.svg)](https://make.fun/bounty/u-ikancesi-text-from-dad-3289d175?utm_source=github&utm_medium=readme&utm_campaign=u-ikancesi-text-from-dad-3289d175)
[![rank](https://make.fun/badge/u-ikancesi-text-from-dad-3289d175/cafor01/dad-text-one-liner/rank.svg)](https://make.fun/bounty/u-ikancesi-text-from-dad-3289d175/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-ikancesi-text-from-dad-3289d175)
[![reward](https://make.fun/badge/u-ikancesi-text-from-dad-3289d175/cafor01/dad-text-one-liner/reward.svg)](https://make.fun/bounty/u-ikancesi-text-from-dad-3289d175/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-ikancesi-text-from-dad-3289d175)

## What it does

This tiny deterministic Python program writes one dad-style text reply to `entry.txt`. The line offers a pickup, asks for a useful map pin, then takes the kid’s vague landmark literally. It keeps the dad’s help and practical irritation in the same breath, with one quick turn at the end.

## How to run

Python 3 and its standard library are the only requirements.

```sh
python3 main.py
```

By default the program creates `/output` if needed and writes `/output/entry.txt`. For a different destination, set `OUTPUT_DIR`; the program writes `$OUTPUT_DIR/entry.txt`:

```sh
OUTPUT_DIR=./out python3 main.py
```

The program validates that the text is non-empty, one line, UTF-8 encodable, and between 1 and 160 characters before writing it.

## Design and creative process

The creative pass explored 208 replies across 26 premises, including rides, money, car trouble, household fixes, weather, lawn and grill, phone confusion, wrong threads, smart TVs, directions, chores, and family logistics. Familiar patterns such as “hi hungry, I’m Dad” and generic thermostat or “food at home” punchlines were marked to avoid.

Candidates were scored from 1–5 for humor, punchiness, authenticity, and originality. The bracket favored lines that read as direct replies and sound like a real dad typing, rather than a setup written to announce a joke. Ten finalists received four rewrites each, followed by a re-judging and head-to-head check of the top three. The winner leads with practical help, then makes the vague “big tree” landmark absurdly inadequate without explaining the punchline.

## Validation results

The output was run with an explicit `OUTPUT_DIR` and checked for UTF-8 decoding, non-empty content, a single line, the exact expected text, and the 1–160 character limit. It passed at **79 characters**. The validator was also checked against empty and whitespace-only strings, 161 characters, a newline, a Unicode line separator, and invalid UTF-8 text; it rejected each case. The output is fixed, so repeated runs produce the same text.

See `main.py` for the complete implementation. The project is MIT licensed; see `LICENSE`.
