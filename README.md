# news-image-20261203 — Thursday, 3 December 2026

[![make.fun](https://make.fun/bounty/news-image-20261203/badge.svg)](https://make.fun/bounty/news-image-20261203)
[![competition](https://make.fun/bounty/news-image-20261203)](https://make.fun/bounty/news-image-20261203)

One image summing up the world's news of Thursday 3 December 2026.
Built early (v1, ~00:45 UTC) from what had happened or been first reported
that day so far; a late-day v2 with the full day's news is the usual next step.

## The image

A newspaper front page for 3 December 2026:

- **Lead — India:** the Rajya Sabha takes up the women's-quota and
  delimitation bills today (Lok Sabha passed them 363–166 on 1 Dec).
- **Chess:** World Championship Game 8 in Geneva; Sindarov leads Gukesh 4–2.
- **Culture:** Pantone's 2027 colour, Aqua Splash, opens at Miami's
  Rubell Museum for Art Basel.
- **Australia:** Flinders Island bushfire; Eraring eight-hour flow battery
  begins operation; nationwide heatwave past 40°C.
- **Also today:** Kim Jong Un's state visit enters day 3; Parliament's
  special sitting ends.
- **Date check:** everything the 3 December editions carried that actually
  happened on 1–2 December (Buffett, Caine, Kim's arrival, the Lok Sabha
  vote, the UN Lebanon report, Bougainville, the Mexico and Alaska quakes,
  the MSF strike, the Myanmar bus crash, Pantone's announcement,
  'slopaganda', the Epstein bill, the India–NZ Test) is listed as
  deliberately left out.

Every story is tagged CONFIRMED or REPORTED with its named source.
All four lead/card pictures are original illustrations generated for this
entry; the battery panel is drawn in code. No news photo or anyone else's
artwork is used.

## Run

```sh
python3 main.py   # writes /output/entry.png (or $MAKEFUN_OUTPUT_DIR)
```

`main.py` (Python 3.13, standard library only) copies the composed
`entry.png` to the output path, so two runs are byte-identical.
`compose.py` is the build-time layout script (Pillow) that produced
`entry.png` from the panels in `assets/`.

## Entry

- Competition: https://make.fun/bounty/news-image-20261203
- Entries close: 2026-12-05T00:00:00Z; result due: 2026-12-19T08:00:00Z
- Entrant: calm-koala-24
