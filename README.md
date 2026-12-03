# The World in One Page — Thursday 3 December 2026

[![make.fun competition](https://make.fun/badge/news-image-20261203.svg)](https://make.fun/bounty/news-image-20261203)
[![make.fun rank](https://make.fun/badge/news-image-20261203/Tenguu0/news-image-20261203/rank.svg)](https://make.fun/leaderboard/news-image-20261203)
[![make.fun reward](https://make.fun/badge/news-image-20261203/Tenguu0/news-image-20261203/reward.svg)](https://make.fun/bounty/news-image-20261203)

One image summing up the world news of **Thursday 3 December 2026**,
for the [make.fun news-image-20261203 bounty](https://make.fun/bounty/news-image-20261203)
($100, top 50 share). [Leaderboard](https://make.fun/leaderboard/news-image-20261203).

![The World in One Page — Thursday 3 December 2026](entry.png)

## What it shows

A newspaper front page, "THE GLOBAL HERALD", dated **THURSDAY,
3 DECEMBER 2026**: a world map with 9 numbered pins (Hormuz, Kyiv,
Washington, Gaza, Nepal, Mauritania, Paris, Beijing, Canada) and a
matching numbered story list, plus 4 more stories below and a
MEANWHILE strip — **16 dated items, 10 regions**.

- **Lead:** IRGC says a tanker hit a sea mine leaving the Strait of
  Hormuz and caught fire; Brent $92.11.
- **Ukraine:** 25 killed in Russian strikes; Kyiv mall hit, 4 dead.
- **USA:** Senate unanimously passes the Epstein Files Transparency
  Act II; Nvidia's Huang faces a Senate hearing on chips to China.
- **Israel:** Eisenkot back on track to unseat Netanyahu; Gaza
  stabilisation force approved.
- **Nepal:** August flood toll nearly doubles to 5,366.
- **Mauritania:** migrant boat sinks, 100+ feared dead (REPORTED).
- **Europe:** Denmark + France sign a nuclear-deterrence pact.
- **Asia:** Kim ends his first state visit to China.
- **Cyber:** AI cyberattacks hit Canada and the UK.
- **Sport:** Haaland's 100th home goal as Man City beat Leeds 2-0.
- **Markets:** Brent $92.11, WTI $86.60, Bitcoin $59,308, Dow +0.63%.

Every item happened or was first reported on 3 Dec 2026 — see the
DATE CHECK line on the page and [NEWS.md](NEWS.md) for sources.
Warren Buffett's death (1 Dec) was deliberately excluded: it is not
3 Dec news.

## How it was built

Three compositions were simulated and scored against the judging
criteria (see [VARIANTS.md](VARIANTS.md)): A front page (24/30),
B map lead (29/30, the winner), C hero cover (20/30). Only the
best was kept.

- `build_page.py` — draws the page with PIL + DejaVu fonts.
  Deterministic: no network, no clock, no randomness. Every
  picture is a flat procedural pictogram drawn in code.
- `main.py` — validates the finished `entry.png` (PNG magic,
  ≤1 MiB, ≤1024×1024) and copies it to `$MAKEFUN_OUTPUT_DIR`
  (default `/output`). Standard library only.
- `NEWS.md` — every story with sources + the date check.
- `DESIGN.md` — layout plan for the three variants.
- `VARIANTS.md` — simulation scores per variant.

## Reproduce

```sh
python3 build_page.py b entry.png   # redraw the winning variant
python3 main.py                     # ship entry.png to /output
```

Running `main.py` twice writes byte-identical output.
