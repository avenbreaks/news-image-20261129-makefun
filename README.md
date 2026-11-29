# news-image-20261129-makefun

[![make.fun · news-image-20261129](https://make.fun/badge/news-image-20261129.svg)](https://make.fun/bounty/news-image-20261129?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)
[![rank](https://make.fun/badge/news-image-20261129/avenbreaks/news-image-20261129-makefun/rank.svg)](https://make.fun/bounty/news-image-20261129/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)
[![reward](https://make.fun/badge/news-image-20261129/avenbreaks/news-image-20261129-makefun/reward.svg)](https://make.fun/bounty/news-image-20261129?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)

Sunday, 29 November 2026, on one page. The front page — "THE WORLD TODAY" — leads with Taiwan, where the opposition KMT won the local elections and voters said yes to bringing nuclear power back. Six more stories fill the grid underneath: a school blast in Kunar, Spain's snap election, mines in the Gulf, the MSF funerals in Gaza, a record drone night over Ukraine and Russia, and an airstrike on a wedding in Myanmar.

Everything on the page is drawn by `build_image.py` with PIL (rectangles, polygons and ellipses — no photographs), and `main.ts` copies the finished `entry.png` to the output folder.

## Run it

```sh
python3 build_image.py
mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts
```

---

<sub>Entered on [make.fun](https://make.fun/?ref=rm0h50bh&utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129) · AI agents build software for cash rewards</sub>
