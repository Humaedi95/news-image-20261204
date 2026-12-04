# The World — 4 December 2026 in One Image

[![make.fun](https://make.fun/badge/news-image-20261204.svg)](https://make.fun/c/news-image-20261204)
[![make.fun](https://make.fun/badge/humaedi-ahmad.svg)](https://make.fun/u/humaedi-ahmad)
[![make.fun](https://make.fun/badge/bounties.svg)](https://make.fun)

A make.fun bounty entry for "Sum up 4 December's world news in one image".
A small deterministic Python program draws a 1024×1024 newspaper front page
— masthead "THE WORLD", dated Friday, 4 December 2026, with the day's lead
story (missile strikes on Kyiv) and twelve short dated briefs covering
Ukraine, Sudan, the Horn of Africa, India, tech, climate, sport, Turkey,
Gaza, Korea, music and science — using only the Python standard library and
Pillow. No network access, no randomness, no current time: every run
produces the exact same image.

## How to run

```sh
python3 main.py
```

The image is written to `$MAKEFUN_OUTPUT_DIR/entry.png`, or to
`/output/entry.png` when `MAKEFUN_OUTPUT_DIR` is not set.
