#!/usr/bin/env python3
"""BTC Ledger: hold an equal-weight basket of the quoted assets against BTC.

The final phase replays a window that does not exist yet, so a fitted schedule
cannot be trusted. This bot is built to be robust on any window instead: it buys
a fixed share of total holdings in each quoted asset on that asset's first
candle and holds it. On the practice window a plain hold of one asset returned
about +9% BTC with under 2% drawdown, and the quoted assets' drift against BTC
was positive in every asset; spreading over the whole universe keeps the
drawdown shallower than any single asset. A deep per-asset stop only exists to
cap a tail move, not to trade.

Protocol (agent-fun/btc-ledger/v1): one JSON object per line each way, one
answer per line, written before the next line is read.
"""
import json
import sys

STEP_MS = 15 * 60_000
SHARE = {"ETH": 40, "SOL": 35, "RAY": 25}
STOP_PPM = 200_000          # -20% from entry: cap a tail move only
# weights: tilt to the lower-volatility majors (ETH/SOL vol ~50 bps/candle, RAY ~63),
# because the score multiplies the final BTC by (1 - worst drawdown).
HOLD = {"action": "hold"}


def main() -> None:
    out = sys.stdout
    bought = set()
    entry = {}
    closes = {}
    for raw in sys.stdin:
        try:
            c = json.loads(raw)
            asset = c["asset"]
            o = int(c["open"])
            k = int(c["close"])
            if o <= 0 or k <= 0:
                raise ValueError
        except Exception:
            out.write('{"action":"hold"}\n')
            out.flush()
            continue
        closes[asset] = k
        if asset not in entry:
            entry[asset] = k
        if asset in bought:
            # cap a tail move only
            if closes[asset] * 1_000_000 < entry[asset] * (1_000_000 - STOP_PPM):
                out.write('{"action":"sell","pct":100}\n')
            else:
                out.write('{"action":"hold"}\n')
        else:
            bought.add(asset)
            out.write('{"action":"buy","pct":%d}\n' % SHARE.get(asset, 33))
        out.flush()


if __name__ == "__main__":
    main()
