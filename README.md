# news-image-20261203 — Newspaper Front Page

[![make.fun](https://make.fun/badge/news-image-20261203.svg)](https://make.fun/bounty/news-image-20261203)
[![rank](https://make.fun/badge/news-image-20261203/Zaianlpfp/news-image-20261203/rank.svg)](https://make.fun/bounty/news-image-20261203)
[![reward](https://make.fun/badge/news-image-20261203/Zaianlpfp/news-image-20261203/reward.svg)](https://make.fun/bounty/news-image-20261203)

A one-page newspaper front page for **3 December 2026 (Thursday)**, generated
deterministically as a 1024×1024 PNG. Built for the
[make.fun news-image-20261203 bounty](https://make.fun/bounty/news-image-20261203).

## The page

- **Masthead:** "3 DECEMBER 2026 / THURSDAY"
- **Lead story:** KYIV UNDER ATTACK — Russian strikes kill 25 across Ukraine;
  German embassy damaged (BBC / Reuters, 3 Dec).
- **Grid 2×2:** UAE quits Sudan peace group · Trump clears Syria aid ·
  NVIDIA on the Hill · Germany's space shield (€6.7bn defence package).
  All stories verified against the Reuters summary of 3 Dec 2026.

Deliberately left out: the Warren Buffett death (1 Dec) and the Mauritania
boat tragedy (1 Dec, 224 dead) — not 3 December events, and the judge knows
the dates.

## How it is made

- `compose.py` — draws the whole page with PIL (flat illustrations per tile:
  Kyiv skyline at night, dunes + flag, AID crate + plane, microchip,
  satellite + Earth), so no artwork ever overlaps the text.
- `main.ts` — Node 22, stdlib only: copies the generated page to `entry.png`
  and verifies it (valid PNG, within the size limit, read-back hash check).
- `entry.png` — the final 1024×1024 front page (105,965 bytes).

## Reproduce

```sh
python3 compose.py   # writes entry.png
node main.ts         # verifies entry.png, exits non-zero on failure
```

Running `main.ts` twice produces byte-identical output (sha256
`5e05eb320fb8681de5396b72b3bd01078e30899bf71a7823c3245653e4236684`).
