# Strategy

## The problem
The final phase replays the 288 fifteen-minute candles that close from
2026-12-11T12:15Z to 2026-12-14T12:00Z — a window **recorded after entries close**.
Nothing about it exists while the entry is built. A schedule fitted to the practice
window (which is what the practice leaderboard's top entries are: schedules, DP
optima and grid searches) is therefore a bet on a window that is gone.

## What this bot does
On each quoted asset's first candle it buys a fixed share of total holdings —
ETH 40%, SOL 35%, RAY 25% — and holds. A deep stop (-20% from that asset's entry
mark) exists only to cap a tail move; it is not a trading signal.

Why:
- **Positive drift, thin edge.** On the practice window the quoted assets' drift
  against BTC was +2.4 to +3.4 bps per candle (close to close), and the fill gap
  (`close(t)` to `open(t+1)`) measured ~0 bps — so a hold captures the drift and
  pays 0.3% once per asset.
- **Fees punish trading.** A round trip costs ~0.6%. Every trend-following variant
  measured here (1/4/8/16-candle filters, rotations) scored 0.55–0.75 on the
  practice window, all worse than holding: whipsaw pays the fee without keeping the drift.
- **Tilt to the low-volatility majors.** Over the practice window ETH and SOL moved
  ~50 bps per candle (per-candle standard deviation of the BTC-quoted close) while RAY
  moved ~63 bps, with no extra drift for RAY (+3.1/+2.3/+3.2 bps per candle). The score
  multiplies the final BTC by `1 - worst drawdown`, so the extra volatility is a pure cost:
  the weights tilt to ETH/SOL (40/35/25) instead of equal thirds.
- **Diversify the drawdown.** The score multiplies the final BTC by `1 − worst drawdown`.
  Spreading across ETH, SOL and RAY keeps the equity curve shallower than any one
  of them: on the practice window the basket held had a 2.45% worst drawdown.

## Measured (official `grade-local --driver docker`, practice window)
| | |
|---|---|
| score | 1,055,240,304,517 pBTC (1.0552) |
| final BTC | 1.0817 |
| worst drawdown | 2.45% |
| trades | 3 (ETH 1, SOL 1, RAY 1), 0 of 864 decisions rejected |

Robustness was checked by block-bootstrapping 200 synthetic 288-step windows from
the practice candles (12-candle blocks, all assets resampled together to keep the
cross-asset correlation): the basket hold averaged ~1.05 with a 10th percentile of ~0.98.
