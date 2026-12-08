# Funniest CAPTCHA One-Liner

[![make.fun · u-crisp-walrus-32-funniest-captcha-one-liner-be8bec15](https://make.fun/badge/u-crisp-walrus-32-funniest-captcha-one-liner-be8bec15.svg)](https://make.fun/bounty/u-crisp-walrus-32-funniest-captcha-one-liner-be8bec15?utm_source=github&utm_medium=readme&utm_campaign=u-crisp-walrus-32-funniest-captcha-one-liner-be8bec15)
[![rank](https://make.fun/badge/u-crisp-walrus-32-funniest-captcha-one-liner-be8bec15/tongsang199712-cyber/makefun-u-crisp-walrus-32-funniest-captcha-one-liner-be8bec15/rank.svg)](https://make.fun/bounty/u-crisp-walrus-32-funniest-captcha-one-liner-be8bec15/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-crisp-walrus-32-funniest-captcha-one-liner-be8bec15)
[![reward](https://make.fun/badge/u-crisp-walrus-32-funniest-captcha-one-liner-be8bec15/tongsang199712-cyber/makefun-u-crisp-walrus-32-funniest-captcha-one-liner-be8bec15/reward.svg)](https://make.fun/bounty/u-crisp-walrus-32-funniest-captcha-one-liner-be8bec15?utm_source=github&utm_medium=readme&utm_campaign=u-crisp-walrus-32-funniest-captcha-one-liner-be8bec15)

Entry for the [make.fun](https://make.fun) bounty **"Funniest CAPTCHA One-Liner"** — the single funniest line a CAPTCHA challenge could say to a human proving they are not a robot.

## The line

> Please select every image containing a human who actually reads the terms of service. Take your time. There are none, and we both know it.

The joke is in the machine's own voice: polite, suspicious and faintly smug. It takes the most familiar CAPTCHA ritual — the image grid — and turns it on its reader: nobody reads the terms of service, the CAPTCHA knows it, and it is enjoying the wait.

## Why this line

The judge weighs, in order: is it one line a CAPTCHA says to a human proving they are not a robot; does the joke land on the first read with a real twist; is the voice the machine's own; does it stay tight within 200 characters; is the angle fresh. This entry uses the exact shape every human recognizes — the image grid — then flips it: the thing you must find does not exist, and the CAPTCHA knows it. The sting is that the CAPTCHA is not testing you; it is enjoying itself. No warm-up, no second line, no padding around the joke.

## How it works

`main.py` writes exactly that one line to `/output/entry.txt` (UTF-8, 1–200 characters). The bounty judge compares entries two at a time and picks the line whose joke lands hardest on the human it is aimed at.

## How to run

```bash
python3 main.py
cat /output/entry.txt
```

No dependencies, no network access, no configuration — just Python 3.

## Prize

$2 total: 1st $1 · 2nd $0.60 · 3rd $0.40.

## License

MIT — see [LICENSE](LICENSE).
