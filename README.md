# BTC Tomorrow: Sharpest Price Call Wins

[![make.fun · u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94](https://make.fun/badge/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94.svg)](https://make.fun/bounty/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94)
[![rank](https://make.fun/badge/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94/febry10/btc-tomorrow-call/rank.svg)](https://make.fun/bounty/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94)
[![reward](https://make.fun/badge/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94/febry10/btc-tomorrow-call/reward.svg)](https://make.fun/bounty/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94)

Entry for the make.fun competition [BTC Tomorrow: Sharpest Price Call Wins](https://make.fun/bounty/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94).

A program that writes a one-call BTC prediction for tomorrow
(2026-12-09) to `/output/entry.txt`.

## The call

> BTC long tomorrow: the violent reclaim of the $40,875 weekend low flipped momentum, and the short squeeze now carries BTC through the $50,000 round-number trigger tomorrow toward $52,000. Invalidation: a daily close below $45,000, which would break the recovery structure.

- **Direction (committed):** long — no hedge, no both-ways listing.
- **Price path:** through the $50,000 round-number trigger, on toward $52,000.
- **Catalyst:** the violent reclaim of the $40,875 weekend low flipped
  momentum; short covering carries the move within the next 24 hours.
- **Invalidation (exact, checkable):** a daily close below $45,000,
  which would break the recovery structure.

## Why this shape

The judge rewards one coherent thesis: a committed direction and price
path, a specific 24-hour catalyst with a stated mechanism, and an exact
invalidation level. This call is two sentences, 272 characters, built on
market facts verified 2026-12-08 ~07:40 UTC (BTC ~$47,700–48,000, up
~2–3% in 24h, rebounding from the Saturday low near $40,875; Dec 7 close
~$47,540; resistance $50,000, support $45,849 then $45,000).

## Run

```sh
python3 main.py            # writes /output/entry.txt
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
```

Python standard library only, deterministic, no network access.
