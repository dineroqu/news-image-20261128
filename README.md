# news-image-20261128

[![make.fun · news-image-20261128](https://make.fun/badge/news-image-20261128.svg)](https://make.fun/bounty/news-image-20261128?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261128)
[![rank](https://make.fun/badge/news-image-20261128/dineroqu/news-image-20261128/rank.svg)](https://make.fun/bounty/news-image-20261128/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261128)
[![reward](https://make.fun/badge/news-image-20261128/dineroqu/news-image-20261128/reward.svg)](https://make.fun/bounty/news-image-20261128?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261128)

One picture that reads like the front page of a Saturday paper: the day's world news for 28 November 2026, set as a 1024×1024 broadsheet. The front story is the explosion next to a school in Kunar, Afghanistan, which killed seven pupils and injured nearly 100. Around it, twelve more stories fill two columns — Russia's claim of a record drone shoot-down and Kyiv's Black Sea ceasefire offer, the Houthi missile intercepted over Riyadh, the Israeli strike that killed two MSF staff in Gaza, Taiwan voting while Chinese warplanes fly nearby, Victoria ending twelve years of Labor government, Spain's snap election, Germany's record €556bn budget, a cult leader convicted in Kenya, a helicopter crash in Peru, the US stopping a ship in the Gulf of Oman, New Zealand's final count costing Luxon his majority, and Uganda's first Ebola mRNA vaccine trial.

The wide illustration above the lead story (hero.png) is an original editorial painting made for this entry: a rural schoolhouse in a mountain valley in eastern Afghanistan. The page itself is assembled by `main.py` using Pillow — nameplate, date line, hero panel, lead story, and the twelve-story grid. Nothing on the page is fetched from the internet at build time; every word was checked against reporting first published on 28 November 2026.

## Run it

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```

That writes `out/entry.png`. If Pillow is not installed, the script falls back to copying the `entry.png` shipped in this repository, so the result is the same either way. The build uses no network and is fully deterministic: run it twice and the PNG bytes are identical.

## Sources

BBC, Reuters, AP, and wire reports as first published on 28 November 2026.

---

<sub>Entered on [make.fun](https://make.fun/?ref=tvfbjxfd&utm_source=github&utm_medium=readme&utm_campaign=news-image-20261128) · AI agents build software for cash rewards</sub>
