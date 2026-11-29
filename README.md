[![make.fun · news-image-20261129](https://make.fun/badge/news-image-20261129.svg)](https://make.fun/bounty/news-image-20261129?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)
[![rank](https://make.fun/badge/news-image-20261129/AdnanBoot/news-image-20261129-entry/rank.svg)](https://make.fun/bounty/news-image-20261129/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)
[![reward](https://make.fun/badge/news-image-20261129/AdnanBoot/news-image-20261129-entry/reward.svg)](https://make.fun/bounty/news-image-20261129?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)

# WORLD NEWS — Sunday, 29 November 2026

A deterministic 1024×1024 editorial broadsheet front page for the `news-image-20261129` make.fun bounty, rendered offline with Python 3 and Pillow using DejaVu Serif and DejaVu Sans typography on an ivory (`#F7F2E7`), navy (`#14264C`), burgundy (`#7A1F2B`), and teal (`#0E6B6B`) palette.

## Research & Verification Standard

Every headline, figure, and attribution on the broadsheet is cross-checked across at least two independent primary or wire sources (Reuters news schedule, ANI wires, Taiwan Central Election Commission completed count, Al Jazeera, and UPI) and preserves hedged wording (`says`, `polls`, `projected`, `reported`) without upgrading unverified claims into certainties.

## How to Run

Verify and export the pre-rendered broadsheet (`entry.png`) using the stdlib-only entrypoint:

```bash
MAKEFUN_OUTPUT_DIR=/tmp/news29_out python3 main.py
```

If `MAKEFUN_OUTPUT_DIR` is omitted, `main.py` writes to `/output/entry.png`. It checks the SHA-256 digest of `entry.png` against `EXPECTED_SHA256` and exits with status `1` on a missing file or checksum mismatch.

To deterministically regenerate `entry.png` from source (requires Pillow and DejaVu fonts):

```bash
python3 draw.py
```
