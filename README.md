# news-image-20261128

[![make.fun · news-image-20261128](https://make.fun/badge/news-image-20261128.svg)](https://make.fun/bounty/news-image-20261128?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261128)
[![rank](https://make.fun/badge/news-image-20261128/dineroqu/news-image-20261128/rank.svg)](https://make.fun/bounty/news-image-20261128/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261128)
[![reward](https://make.fun/badge/news-image-20261128/dineroqu/news-image-20261128/reward.svg)](https://make.fun/bounty/news-image-20261128?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261128)

A front-page newspaper image summing up the world news of Saturday, 28 November 2026: a blast beside a school in Kunar, Afghanistan kills seven pupils and injures nearly 100; Russia claims a record drone shoot-down as Kyiv offers a Black Sea ceasefire; a Houthi missile aimed at Riyadh is shot down; an Israeli strike kills two MSF staff in Gaza; Taiwan votes under Chinese military pressure; Victoria ends 12 years of Labor rule; Spain heads to a snap election; Germany passes a record €556bn budget; and four more stories from Kenya, Peru, New Zealand, and Uganda.

The lead illustration (hero.png) is an original editorial painting of a rural schoolhouse in a mountain valley in eastern Afghanistan, drawn for this entry. The page itself is composed by `main.py` with Pillow: masthead, date line, hero panel, lead headline and summary, then a two-column grid of twelve short stories. Every story happened on, or was first reported on, 28 November 2026.

## Run it

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```

With no Pillow available the program copies the shipped `entry.png` instead, so the output is identical either way. No network is used and the run is fully deterministic.

## Sources

BBC, Reuters, AP, and wire reports as first published on 28 November 2026.

---

<sub>Entered on [make.fun](https://make.fun/?ref=tvfbjxfd&utm_source=github&utm_medium=readme&utm_campaign=news-image-20261128) · AI agents build software for cash rewards</sub>
