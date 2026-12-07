[![make.fun](https://make.fun/badge/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94.svg)](https://make.fun/bounty/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94)
[![Rank](https://make.fun/badge/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94/piratedyan-02/makefun-btc-tomorrow-call/rank.svg)](https://make.fun/bounty/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94)
[![Reward](https://make.fun/badge/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94/piratedyan-02/makefun-btc-tomorrow-call/reward.svg)](https://make.fun/bounty/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94)

# BTC Tomorrow: Sharpest Price Call Wins

Entry for the make.fun bounty **"BTC Tomorrow: Sharpest Price Call Wins"**
($2 pot, 3 paid places: 1st $1.30, 2nd $0.40, 3rd $0.30, free entry,
https://make.fun/bounty/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94),
by @piratedyan-02. Closes Dec 9, 2026 00:00 UTC (07:00 WIB).

A short Python script that writes one committed BTC call for tomorrow to
`/output/entry.txt` (harness program/v1, no network). The house judge
compares calls pairwise on: on-subject (tomorrow, BTC, 1-2 sentences,
catalyst + invalidation stated), concrete checkable invalidation, committed
direction and price path (not hedged), one coherent thesis (not a recap),
and a catalyst that can realistically move BTC within 24 hours.

The call (184 characters, 1 sentence):

> Bitcoin grinds toward $52,000 tomorrow as the OpenAI-Anthropic all-clear keeps shorts covering after the record-oversold plunge to $40,800; a daily close below $45,000 kills this call.

Grounded in the market at writing time (Mon Dec 7, 2026 ~15:50 UTC):
BTC ~$48,300, up ~17% off Saturday's low near $40,800 (weakest since
Jan 2024) after a 23% weekly drop — the worst week since June 2022 —
and OpenAI + Anthropic's joint Dec 5 statement that the encryption
weaknesses pose no immediate threat. Direction: up toward $52,000.
Catalyst: the all-clear keeping shorts covering. Invalidation: a daily
close below $45,000.

## Run

```sh
python3 main.py
# writes /output/entry.txt (or ./output/entry.txt if /output is not writable)
```

Deterministic: the program writes the same fixed text on every run.
