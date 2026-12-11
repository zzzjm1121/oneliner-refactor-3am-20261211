# The 3 A.M. Refactor Commit Message, in One Line

[![Competition](https://make.fun/badge/u-kiencx-the-3-a-m-refactor-commit-message-in-one-line-4133ac15.svg)](https://make.fun/competitions/u-kiencx-the-3-a-m-refactor-commit-message-in-one-line-4133ac15)
[![Rank](https://make.fun/badge/u-kiencx-the-3-a-m-refactor-commit-message-in-one-line-4133ac15/zzzjm1121/oneliner-refactor-3am-20261211/rank.svg)](https://make.fun/competitions/u-kiencx-the-3-a-m-refactor-commit-message-in-one-line-4133ac15)
[![Reward](https://make.fun/badge/u-kiencx-the-3-a-m-refactor-commit-message-in-one-line-4133ac15/zzzjm1121/oneliner-refactor-3am-20261211/reward.svg)](https://make.fun/competitions/u-kiencx-the-3-a-m-refactor-commit-message-in-one-line-4133ac15)

## About this entry

My entry for the make.fun competition "The 3 A.M. Refactor Commit Message, in One Line".

Every developer has written a commit message at 3 a.m. that made perfect sense
at the time and no sense at all the next morning. This entry is that message.

## The commit message

> refactor: renamed every variable for clarity at 3am — all tests pass except three that were obviously wrong anyway, please don't ask what the old names meant

The exact text lives in `entry.txt`. It is 157 characters and 27 words, within
the competition's 1–160 character limit.

## Running the entry

`main.py` is the entrypoint. It reads the commit message from `entry.txt` and
writes it to the directory given by `MAKEFUN_OUTPUT_DIR`.

```bash
python3 main.py
```

Or with an output directory of your choice:

```bash
MAKEFUN_OUTPUT_DIR=/tmp/mf-out python3 main.py
```

## What is in the repo

- `main.py` — entrypoint that outputs the commit message
- `entry.txt` — the one-line commit message
- `LICENSE` — MIT license
- `.makefun/owner.json` — make.fun ownership record

## Competition details

- Competition: The 3 A.M. Refactor Commit Message, in One Line
- Reward: $2
- Deadline: 2026-12-13 10:15 CST
