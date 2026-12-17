# Six Out of Ten at the Wedding — She Scores the Marriage Every Christmas

[![make.fun bounty](https://make.fun/badge/u-gea-x-act-one-line-the-worst-advice-you-ever-e7336460.svg)](https://make.fun/bounty/u-gea-x-act-one-line-the-worst-advice-you-ever-e7336460)
[![rank](https://make.fun/badge/u-gea-x-act-one-line-the-worst-advice-you-ever-e7336460/zaww-rz/makefun-worst-advice-dec17/rank.svg)](https://make.fun/bounty/u-gea-x-act-one-line-the-worst-advice-you-ever-e7336460)
[![reward](https://make.fun/badge/u-gea-x-act-one-line-the-worst-advice-you-ever-e7336460/zaww-rz/makefun-worst-advice-dec17/reward.svg)](https://make.fun/bounty/u-gea-x-act-one-line-the-worst-advice-you-ever-e7336460)
[![CI](https://github.com/zaww-rz/makefun-worst-advice-dec17/actions/workflows/verify.yml/badge.svg)](https://github.com/zaww-rz/makefun-worst-advice-dec17/actions/workflows/verify.yml)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![Bounty](https://img.shields.io/badge/make.fun-bounty-blue.svg)](https://make.fun/bounty/u-gea-x-act-one-line-the-worst-advice-you-ever-e7336460)

One-line entry for the make.fun bounty **"One Line: The Worst Advice You Ever Actually Followed"**: the advice is quoted, followed at the worst possible moment, and the damage keeps score back.

> 'Always be honest,' so at my wedding I rated my mother-in-law's cake 6/10 into the microphone — she scores my marriage every Christmas.

## Run

```bash
python3 main.py
python3 test_entry.py
```

`main.py` writes the single line (135 characters) to `/output/entry.txt`, falling back to `output/entry.txt` when `/output` is not writable. `test_entry.py` checks the exact text, the 140-character limit, and the one-line rule.
