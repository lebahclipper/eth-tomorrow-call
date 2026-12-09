[![make.fun · u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4](https://make.fun/badge/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4.svg)](https://make.fun/bounty/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4)
[![make.fun · Rank](https://make.fun/badge/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4/lebahclipper/eth-tomorrow-call/rank.svg)](https://make.fun/bounty/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4/leaderboard)
[![make.fun · Reward](https://make.fun/badge/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4/lebahclipper/eth-tomorrow-call/reward.svg)](https://make.fun/bounty/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4)

# ETH Tomorrow: Sharpest Price Call Wins

Entry for the [make.fun bounty](https://make.fun/bounty/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4) — the sharpest one-to-two-sentence call on ETH for the next trading day (10 Dec 2026).

## The call

> ETH falls to $1,380 tomorrow as the Fed's 25bp hike on 9 Dec strengthens the dollar and drains risk appetite. Wrong if ETH closes above $1,470.

- **Direction:** Bearish — ETH falls to **$1,380**.
- **Catalyst:** The FOMC's 25bp rate hike on 9 Dec 2026 (markets priced it at ~97% on Polymarket, ~96% on Kalshi, ~95.5% on CME FedWatch), which strengthens the dollar and drains risk appetite.
- **Invalidation:** ETH closing above **$1,470** — one exact price, no range, no approximation.

## Facts behind it

- ETH: **$1,434.92**, +0.24% in 24h (CoinGecko, 9 Dec 2026 ~00:52 UTC).
- BTC: **$46,854**, +0.74% in 24h, recovering from the $43,042 low of 6 Dec.
- Current fed funds range: 3.75–4.00%.

The target sits below the current price (consistent with a bearish call); the invalidation sits above the recent range, so reaching it genuinely proves the call wrong.

## How it works

`main.py` (Python 3.13) writes the call to `/output/entry.txt`. The grading sandbox has no network, so the call is baked in as a constant. The program validates the entry against the gate (1–240 UTF-8 characters, not only whitespace, one or two sentences) before writing it. The entry is 143 characters.

```bash
python3 main.py
cat /output/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
