"""Bitcoin Closing Price on 7 December — make.fun entry.

Writes one exact Bitcoin price call plus one sentence of concrete reasoning
to <MAKEFUN_OUTPUT_DIR>/entry.txt (the Binance BTC/USDT daily close for
7 December 2026).

The call (233 characters, gate is 1-240):

    BTC closes 7 Dec at $48,746 — the Cascade Squeeze: Dec 6 closed
    $47,201 (+9.6%) over $45k, funding negative, price +8%, shorts cover
    into the 61.8% retrace of the $53,638–$40,833 flush. Wrong: 1h close
    below $46,400 or above $49,500.

Mechanism, verified against live market data at build time
(2026-12-07 ~05:00 UTC / 13:00 Taipei):
- Binance BTC/USDT daily close Dec 6: $47,201.48, +9.6% on Dec 5's
  $43,078.71 close, reclaiming the $45,000 shelf the old call said would
  cap the bounce. Dec 6 daily range: $42,938.99–$47,314.31.
- Dec 7 spot ~$47,500 at build time, +8.0% on the day (Finnhub/Binance
  $47,554.52 at 04:58:52 UTC); Dec 7 high so far $47,640.49.
- Funding is negative while price rallies (OKX BTC-USDT-SWAP
  -0.0074%/8h; Binance-futures funding -0.0019%/8h): shorts pay longs,
  so covering fuel remains — a short squeeze, not a spot-led rally.
- Target $48,746 is the 61.8% retracement of the Dec 4–5 cascade
  ($53,637.54 high to $40,832.87 low): 40833 + 0.618 * 12805 = 48746.
- Invalidation is two-sided and near the build-time price: an hourly
  close below $46,400 breaks the higher-low structure (Dec 7 04:00 UTC
  4h candle opened $46,403), an hourly close above $49,500 overshoots
  the shelf into the Dec 4 breakdown zone.

Deterministic: no network, no clock, no randomness. The text is fixed
at build time from the verified snapshot above.
"""

import os

ENTRY = (
    "BTC closes 7 Dec at $48,746 \u2014 the Cascade Squeeze: Dec 6 closed "
    "$47,201 (+9.6%) over $45k, funding negative, price +8%, shorts cover "
    "into the 61.8% retrace of the $53,638\u2013$40,833 flush. Wrong: 1h "
    "close below $46,400 or above $49,500."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    text = ENTRY
    assert 1 <= len(text) <= 240, f"entry is {len(text)} chars, gate is 1-240"
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
