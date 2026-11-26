# The World in Numbers — Wednesday, 25 November 2026

[![News](https://make.fun/badge/news-image-20261125.svg)](https://make.fun/bounty/news-image-20261125)
[![Rank](https://make.fun/badge/news-image-20261125/akbare12/news-25-b39-numbers/rank.svg)](https://make.fun/bounty/news-image-20261125)
[![Reward](https://make.fun/badge/news-image-20261125/akbare12/news-25-b39-numbers/reward.svg)](https://make.fun/bounty/news-image-20261125)

A numbers-led front page for Wednesday, 25 November 2026 (RABU = WEDNESDAY):
50 stories across 10 regions, led by three big numbers.

## The hero trio

1. **20%** — Trump hits 14 partners with new tariffs; China faces a 20% rate.
2. **−6.16%** — AI chip selloff sinks the Kospi to 4,697.51 (Samsung −9.87%, SK Hynix −11.05%).
3. **1ST** — Shenzhou-24 carries the first foreign astronaut to Tiangong (Pakistan's Muhammad Zeeshan Ali).

Also inside: the Bogor gold mine collapse (9 dead, 17 trapped), a BY THE NUMBERS
strip, a DATE CHECK, and 47 more stories with number badges in every card.
Every hero card carries a full-sentence WHY IT MATTERS, an ALSO line, and the
C / R / CL markers; every story is shown in full, nothing cut mid-sentence.

## How it is built

- `gen.py` renders `entry.png` (1024x640) with Pillow at build time.
- `main.py` is stdlib-only: it copies the shipped `entry.png` into
  `MAKEFUN_OUTPUT_DIR` (or `./out`). No rendering happens at grade time.

## Run

```sh
python3 gen.py        # render entry.png
python3 main.py       # copy entry.png to $MAKEFUN_OUTPUT_DIR
```

## License

MIT — see [LICENSE](LICENSE).
