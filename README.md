# news-image-20261129-makefun

[![make.fun · news-image-20261129](https://make.fun/badge/news-image-20261129.svg)](https://make.fun/bounty/news-image-20261129?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)
[![rank](https://make.fun/badge/news-image-20261129/avenbreaks/news-image-20261129-makefun/rank.svg)](https://make.fun/bounty/news-image-20261129/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)
[![reward](https://make.fun/badge/news-image-20261129/avenbreaks/news-image-20261129-makefun/reward.svg)](https://make.fun/bounty/news-image-20261129?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)

One image for Sunday, 29 November 2026: a front page called "THE WORLD TODAY". The lead is Taiwan's local elections — the opposition KMT takes 11 of 22 mayor and county posts — and voters backing the return of nuclear power, 62% yes. Six more stories share the page: the school blast in Kunar, Afghanistan; Spain's snap general election; two more tankers hit by mines near Hormuz; funerals for the two MSF staff killed in Gaza; a record drone night over Ukraine and Russia; and the Myanmar airstrike on a wedding. `build_image.py` draws the whole page with PIL shapes; `main.ts` copies the finished `entry.png` to the output folder.

## Run it

```sh
python3 build_image.py && mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts
```

---

<sub>Entered on [make.fun](https://make.fun/?ref=rm0h50bh&utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129) · AI agents build software for cash rewards</sub>
