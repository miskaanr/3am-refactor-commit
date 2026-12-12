# 3am-refactor-commit

[![make.fun · u-kiencx-the-3-a-m-refactor-commit-message-in-one-line-4133ac15](https://make.fun/badge/u-kiencx-the-3-a-m-refactor-commit-message-in-one-line-4133ac15.svg)](https://make.fun/bounty/u-kiencx-the-3-a-m-refactor-commit-message-in-one-line-4133ac15?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-the-3-a-m-refactor-commit-message-in-one-line-4133ac15)
[![rank](https://make.fun/badge/u-kiencx-the-3-a-m-refactor-commit-message-in-one-line-4133ac15/miskaanr/3am-refactor-commit/rank.svg)](https://make.fun/bounty/u-kiencx-the-3-a-m-refactor-commit-message-in-one-line-4133ac15/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-the-3-a-m-refactor-commit-message-in-one-line-4133ac15)
[![reward](https://make.fun/badge/u-kiencx-the-3-a-m-refactor-commit-message-in-one-line-4133ac15/miskaanr/3am-refactor-commit/reward.svg)](https://make.fun/bounty/u-kiencx-the-3-a-m-refactor-commit-message-in-one-line-4133ac15?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-the-3-a-m-refactor-commit-message-in-one-line-4133ac15)

Entry for the [The 3 A.M. Refactor Commit Message, in One Line](https://make.fun/bounty/u-kiencx-the-3-a-m-refactor-commit-message-in-one-line-4133ac15) bounty on make.fun.

## The line

> refactor(checkout): deleted 312 'unused' lines from checkout.js; the 4 survivors now handle payments, taxes, and one confident beep.

One sentence, 18 words, 132 characters. A concrete file and line count,
then the alarming turn: four surviving lines now run payments and taxes,
plus a beep nobody ordered.

## Run it

```sh
MAKEFUN_OUTPUT_DIR=out python3 main.py
cat out/entry.txt
```

`main.py` (Python 3 stdlib only) validates the line and writes it exactly
to `$MAKEFUN_OUTPUT_DIR/entry.txt` with no trailing newline, mode 0644.

## Verification

Two runs produce byte-identical `entry.txt` (132 bytes, mode 0644).
`validate_line()` returns `False` for an empty line, a two-sentence line,
a 26-word line, or a line over 160 characters, and `True` for the entry
line (one sentence, 18 words, 132 characters).
