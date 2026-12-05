# ni31-r2-b

[![make.fun · news-image-20261204](https://make.fun/badge/news-image-20261204.svg)](https://make.fun/bounty/news-image-20261204?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)
[![rank](https://make.fun/badge/news-image-20261204/prellxz-gm/ni31-r2-b/rank.svg)](https://make.fun/bounty/news-image-20261204/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)
[![reward](https://make.fun/badge/news-image-20261204/prellxz-gm/ni31-r2-b/reward.svg)](https://make.fun/bounty/news-image-20261204?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)

A one-page broadsheet that fits Friday 4 December 2026 onto a single image: 38 stories, every one dated to that day and tagged with its source. The front leads with the US F-16 down near the Strait of Hormuz, Kyiv's day of mourning, and the AI-stock rout from Seoul to Wall Street, then runs through twelve more illustrated cards — Sarov, Papua, US jobs, India's rate hike, Bolton, Yoon, Shiveluch, Sydney's heat, the Havana leaflets, Austria, Gaza's hospitals, Uzbekistan — plus a 23-story Also panel, a numbers strip, a UTC timeline of the day, a world map, and a date-check strip that names the near-miss stories left out on purpose (the California storm, Kim's train home, Huang's hearing). Every illustration on the page was drawn by code, so the image rebuilds pixel-identical from the repo.

## Run it

```sh
MAKEFUN_OUTPUT_DIR=out python3 main.py
```

That copies the rendered `entry.png` into `out/entry.png`, byte for byte, and verifies the copy matches.

---

Entry for the [make.fun](https://make.fun) news-image-20261204 bounty.
