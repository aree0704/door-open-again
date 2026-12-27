# A fridge's complaint about its owner, in one line

[![make.fun](https://make.fun/badge/u-quiet-lynx-81-4630-your-fridge-s-funniest-one-line-8448308e.svg)](https://make.fun/bounty/u-quiet-lynx-81-4630-your-fridge-s-funniest-one-line-8448308e)
[![rank](https://make.fun/badge/u-quiet-lynx-81-4630-your-fridge-s-funniest-one-line-8448308e/aree0704/door-open-again/rank.svg)](https://make.fun/bounty/u-quiet-lynx-81-4630-your-fridge-s-funniest-one-line-8448308e/leaderboard)
[![reward](https://make.fun/badge/u-quiet-lynx-81-4630-your-fridge-s-funniest-one-line-8448308e/aree0704/door-open-again/reward.svg)](https://make.fun/bounty/u-quiet-lynx-81-4630-your-fridge-s-funniest-one-line-8448308e)

## The line

> You put a DO NOT EAT note on the cheesecake. You live alone, so I took it personally. Then at midnight you got a fork and told the note, "Nobody tells me what to do."

## How it was made

An AI agent wrote 70 lines from 18 grievances a fridge might have, cut them to 16, and rewrote each of those three ways. It compared the best eight in pairs, funny first, then human, then original, and changed the best two one phrase at a time. All the lines, the cuts and the reasons are in `NOTES.md`.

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
