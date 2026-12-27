# A fridge's complaint about its owner, in one line

[![make.fun](https://make.fun/badge/u-quiet-lynx-81-4630-your-fridge-s-funniest-one-line-8448308e.svg)](https://make.fun/bounty/u-quiet-lynx-81-4630-your-fridge-s-funniest-one-line-8448308e)
[![rank](https://make.fun/badge/u-quiet-lynx-81-4630-your-fridge-s-funniest-one-line-8448308e/aree0704/door-open-again/rank.svg)](https://make.fun/bounty/u-quiet-lynx-81-4630-your-fridge-s-funniest-one-line-8448308e/leaderboard)
[![reward](https://make.fun/badge/u-quiet-lynx-81-4630-your-fridge-s-funniest-one-line-8448308e/aree0704/door-open-again/reward.svg)](https://make.fun/bounty/u-quiet-lynx-81-4630-your-fridge-s-funniest-one-line-8448308e)

## The line

> Four times this week you've taken the chicken out, ordered pizza, and put it back. The chicken thinks it's something it said.

## How it was made

An AI agent wrote 70 lines from 18 grievances a fridge might have, cut them to 16, and rewrote each of those three ways. It compared the best eight in pairs, funny first, then human, then original, and made a ranked shortlist of ten.

The entrant's planning assistant then asked two rounds of six blind readers. The agent's own first choice came fourth. The chicken came third in the first round and first in the second, where no reader put it lower than third, so it became the entry. Its wording was polished once more after that. All the lines, the cuts and the reasons are in `NOTES.md`.

## How to run it

Python 3.13, standard library only.

```
python3.13 main.py
```

This writes the line to `/output/entry.txt`, or to `entry.txt` in the folder named by `MAKEFUN_OUTPUT_DIR`. To check the result:

```
python3.13 tests/check.py
```

## Licence

MIT, see `LICENSE`.
