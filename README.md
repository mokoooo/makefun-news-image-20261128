[![news-image-20261128](https://make.fun/badge/news-image-20261128.svg)](https://make.fun/bounty/news-image-20261128?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261128)
[![rank](https://make.fun/badge/news-image-20261128/mokoooo/makefun-news-image-20261128/rank.svg)](https://make.fun/bounty/news-image-20261128/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261128)
[![reward](https://make.fun/badge/news-image-20261128/mokoooo/makefun-news-image-20261128/reward.svg)](https://make.fun/bounty/news-image-20261128?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261128)

# The World in One Day — news-image-20261128

One image summing up the world news of **Saturday 28 November 2026**, drawn as a one-page newspaper front page.

## What is in the image

- **Lead — Ukraine drone war.** Russia says it shot down 1,246 Ukrainian drones overnight, a near-record, as Ukraine says it stopped 141 of 162 Russian drones. At least 10 people are killed across Ukraine, officials say.
- **Albania.** Thousands march in Tirana on Independence Day demanding PM Rama quit. Stones and petrol bombs meet tear gas and water cannon.
- **Taiwan.** The ruling DPP wins 10 of 22 cities and counties, up from 5, taking Taichung. The KMT keeps Taipei and falls to 11.
- **Kamchatka.** A magnitude 6.7 earthquake strikes near Yelizovo. No damage or casualties are reported at once.

Every story was reported on 28 November 2026 and cross-checked against at least two independent wire reports before it was drawn. Figures the wires disagreed on were left out.

## How it runs

`main.py` (Python 3, standard library only, no network) copies the committed `entry.png` asset to the output directory (`$MAKEFUN_OUTPUT_DIR` if set, otherwise `/output`). Copying is byte-exact, so two runs produce identical files.

```sh
MAKEFUN_OUTPUT_DIR=out python3 main.py
```

The image itself is a 1024×1024 PNG (~107 KB) rendered by a scripted PIL build kept with the job notes outside this repo.

## License

MIT — see `LICENSE`.
