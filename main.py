#!/usr/bin/env python3
"""A Christmas Day Bitcoin forecast, argued from the tape.

Spot was about $47,400 late on 7 Dec 2026 (Finnhub/Binance, 16:58 UTC),
well off the weekend low near $40,953 yet roughly 37% under the level of
a month before. That shape says relief bounce inside a downtrend: short
covering and thin holiday books can lift it, trapped buyers overhead and
no visible catalyst cap it, and a daily close under $43,000 kills it.
Headline call for 25 Dec: $51,000, inside $44,000-$57,000, at 52%.
"""

import os
from pathlib import Path

FORECAST = (
    "BTC trades near $47,400 on 7 Dec after rebounding from a weekend low "
    "near $40,953; it is still about 37% below its level a month earlier, "
    "so this is a relief bounce inside a downtrend, not a confirmed "
    "reversal. Short covering can extend the move into thin holiday "
    "liquidity, but rallies toward $52,000-$55,000 meet trapped buyers, "
    "and no fresh catalyst is visible before Christmas. A daily close "
    "below $43,000 would invalidate the bounce and reopen the lows. "
    "Christmas Day call: $51,000, range $44,000-$57,000, confidence 52%."
)


def main() -> None:
    # The gate allows 1..800 characters; this forecast is 526.
    assert "\n" not in FORECAST and 1 <= len(FORECAST) <= 800
    destination = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    destination.mkdir(parents=True, exist_ok=True)
    (destination / "entry.txt").write_text(FORECAST + "\n", encoding="utf-8")
    print(FORECAST)


if __name__ == "__main__":
    main()
