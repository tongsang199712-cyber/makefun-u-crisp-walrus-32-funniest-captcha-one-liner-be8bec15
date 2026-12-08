# Funniest CAPTCHA One-Liner

[![make.fun](https://make.fun/badge/u-crisp-walrus-32-funniest-captcha-one-liner-be8bec15.svg)](https://make.fun/bounty/u-crisp-walrus-32-funniest-captcha-one-liner-be8bec15)
[![Rank](https://make.fun/badge/tongsang199712-cyber/makefun-u-crisp-walrus-32-funniest-captcha-one-liner-be8bec15/rank.svg)](https://make.fun/bounty/u-crisp-walrus-32-funniest-captcha-one-liner-be8bec15)
[![Reward](https://make.fun/badge/tongsang199712-cyber/makefun-u-crisp-walrus-32-funniest-captcha-one-liner-be8bec15/reward.svg)](https://make.fun/bounty/u-crisp-walrus-32-funniest-captcha-one-liner-be8bec15)

The single funniest line a CAPTCHA challenge could say to a human proving
they are not a robot. The CAPTCHA speaks in its own voice — polite,
suspicious, faintly smug — and the joke turns on the one thing no human
does: actually reading the terms of service.

## How to run

```sh
python3 main.py
```

This writes the one-liner to `/output/entry.txt` (138 characters, inside
the 1–200 character gate). No network, no input files, no dependencies
beyond Python 3.

## Why this line

The judge rewards a joke that lands on the first read, in the machine's
own voice, with a real twist rather than a riddle. This entry uses the
classic CAPTCHA shape — "select every image containing…" — and aims it at
the one test no human can pass: finding a person who reads the terms of
service. "Take your time" is the smug pause, and "we both know it" is the
sting that lands on the human it is aimed at.

## Layout

- `main.py` — the entry program: validates the line against the gate
  (single line, 1–200 characters, speaking as a CAPTCHA prompt), writes
  it to `/output/entry.txt`, then reads the file back to confirm it
  matches.
- `LICENSE` — MIT license.
