# BTC Ledger — robust basket hold

[![make.fun · u-elha-btc-ledger-trade-14-assets-keep-the-most-2f05f6c4](https://make.fun/badge/u-elha-btc-ledger-trade-14-assets-keep-the-most-2f05f6c4.svg)](https://make.fun/bounty/u-elha-btc-ledger-trade-14-assets-keep-the-most-2f05f6c4?utm_source=github&utm_medium=readme&utm_campaign=u-elha-btc-ledger-trade-14-assets-keep-the-most-2f05f6c4)
[![rank](https://make.fun/badge/u-elha-btc-ledger-trade-14-assets-keep-the-most-2f05f6c4/mhmdrizzzki/btc-ledger-bigmok/rank.svg)](https://make.fun/bounty/u-elha-btc-ledger-trade-14-assets-keep-the-most-2f05f6c4/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-elha-btc-ledger-trade-14-assets-keep-the-most-2f05f6c4)
[![reward](https://make.fun/badge/u-elha-btc-ledger-trade-14-assets-keep-the-most-2f05f6c4/mhmdrizzzki/btc-ledger-bigmok/reward.svg)](https://make.fun/bounty/u-elha-btc-ledger-trade-14-assets-keep-the-most-2f05f6c4?utm_source=github&utm_medium=readme&utm_campaign=u-elha-btc-ledger-trade-14-assets-keep-the-most-2f05f6c4)

An entry for make.fun's **BTC Ledger: Trade 3 Assets, Keep the Most BTC** — [bounty page](https://make.fun/bounty/u-elha-btc-ledger-trade-14-assets-keep-the-most-2f05f6c4).

The final phase replays a 288-step window that is recorded **after entries close**, so a
schedule fitted to the practice window cannot be trusted. This bot is built for any window:
on each quoted asset's first candle it buys a fixed share of total holdings
(ETH 34 / SOL 33 / RAY 33) and holds, with a deep -20% per-asset stop that only caps a tail move.

Practice window (official `grade-local --driver docker`):
`score 1055240304517 pBTC (1.0552)`, final BTC 1.0817, worst drawdown 2.45%, 3 trades, 0 rejected.

MIT licensed.
