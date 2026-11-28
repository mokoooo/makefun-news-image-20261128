[![make.fun ·
news-image-20261128](https://make.fun/badge/news-image-20261128.svg)](https://make.fun/bounty/news-image-20261128?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261128)

[![rank](https://make.fun/badge/news-image-20261128/mokoooo/makefun-news-image-20261128/rank.svg)](https://make.fun/bounty/news-image-20261128/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261128)

[![reward](https://make.fun/badge/news-image-20261128/mokoooo/makefun-news-image-20261128/reward.svg)](https://make.fun/bounty/news-image-20261128?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261128)

# The World in One Day — news-image-20261128

One image summing up the world news of **Saturday 28 November 2026**,
drawn as a one-page newspaper front page.

## What is in the image

- **Lead (Europe):** the biggest drone night of the war — Russia says
  it shot down 1,246 Ukrainian drones overnight, a near-record, as
  Ukraine says it stopped 141 of 162 Russian drones. At least 10 people
  are killed across Ukraine.
- **Albania:** thousands march in Tirana on independence day, demanding
  PM Edi Rama quit; stones and petrol bombs meet tear gas and water
  cannon.
- **Taiwan:** the ruling DPP wins 10 of 22 cities and counties in local
  elections, up from 5, taking Taichung; the KMT keeps Taipei and falls
  to 11.
- **Russia (nature):** a magnitude 6.7 earthquake strikes near Yelizovo
  in Kamchatka; no damage or casualties are reported at once.

Every story was reported on 28 November 2026 and was cross-checked
against at least two independent wire reports before it was drawn;
figures the wires disagreed on (the Albania injured count, the quake
depth) were left out.

## How it runs

`main.py` (Python 3, standard library only, no network) copies the
committed `entry.png` asset to the output directory —
`$MAKEFUN_OUTPUT_DIR` if set, otherwise `/output`. Copying is
byte-exact, so two runs produce identical files.

    MAKEFUN_OUTPUT_DIR=out python3 main.py

The image itself (1024×1024 PNG, ~107 KB) was rendered by a scripted
PIL build (`build_entry.py`, kept with the job notes outside this repo)
using flat-shape pictograms and real fonts, then palette-quantised to
stay far below the 1 MiB cap.

## License

MIT — see `LICENSE`.
