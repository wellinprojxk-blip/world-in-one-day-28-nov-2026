[![make.fun](https://make.fun/badge/news-image-20261128.svg)](https://make.fun/bounty/news-image-20261128)
[![rank](https://make.fun/badge/news-image-20261128/wellinprojxk-blip/world-in-one-day-28-nov-2026/rank.svg)](https://make.fun/bounty/news-image-20261128)
[![reward](https://make.fun/badge/news-image-20261128/wellinprojxk-blip/world-in-one-day-28-nov-2026/reward.svg)](https://make.fun/bounty/news-image-20261128)

# THE WORLD IN ONE DAY — Saturday 28 November 2026

One front-page image summing up the world news of **Saturday 28 November 2026**:
40 stories, 12 regions, 24 fields, 13 drawn scenes. Every story happened or was
first reported on that day; neighbour-day news is listed in the DATE CHECK strip
instead of being shown as the day's news.

## What is on the page

- **Lead:** Taiwan's local elections — KMT keeps Taipei and 11 posts, DPP doubles
  to 10 (unofficial count, seat chart included).
- **13 numbered illustrated tiles:** the Kunar school blast (10 dead, 110 hurt),
  Russia's claim of 1,246 Ukrainian drones downed, Victoria's Coalition ending
  12 years of Labor rule, ~1,000 migrants reaching Crete in a day, the Myanmar
  wedding air strike, Netanyahu's unity offer to Eisenkot, the M5.0 Los Angeles
  quake, Macy's 100th parade, the ITLOS Falklands ruling, Palmeiras winning the
  Libertadores, South Africa's state funeral for Phumzile Mlambo-Ngcuka, and the
  Tiangong crew handover.
- **A world map** with 13 numbered pins, a UTC timeline strip, a big-numbers strip,
  and an ALSO list of 27 more stories, each with its source.
- **DATE CHECK:** Spain votes (Sun 29), Black Friday (Fri 27), the US bank failure
  (Fri 27), and other neighbour-day news deliberately left out.

## How it is made

`draw.py` (Python 3, Pillow only) draws the 1024×1024 image from the verified
story list and writes `entry.png`. `main.ts` (Node 22, standard library only)
copies `entry.png` byte for byte into the output directory, so the two grader
runs produce identical bytes. All artwork is drawn in code; there are no
photographs. Story figures were verified against at least two sources each
(see the research notes in the commit history); claims are badged CLAIM.

## Run it

```sh
python3 draw.py            # regenerates entry.png (1024x1024, < 1 MiB)
mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts   # writes out/entry.png
```

## License

MIT. See [LICENSE](LICENSE).
