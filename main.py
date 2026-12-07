#!/usr/bin/env python3
"""Christmas Day Bitcoin Call: The Best-Reasoned BTC Forecast.

Writes one tight English Bitcoin outlook ending with a Christmas Day 2026
price call to /output/entry.txt (UTF-8, 1-800 chars).
"""
import os

TEXT = (
    "Bitcoin trades $47,100 on 7 Dec after rebounding from a $40,833 low on 5 Dec, "
    "having fallen from $52,853 on 4 Dec. The rebound is a short squeeze, not a turn: "
    "US spot ETFs lost $715.6m on 3 Dec and $535.7m on 4 Dec, about $1.8bn for the week, "
    "with no inflow day since 2 Dec. Binance funding is -0.0019% per 8 hours, lower than "
    "96% of the last 30 days, and $179m of 24-hour liquidations were 67% shorts. The Fed "
    "meets 9 Dec with a 25bp hike priced in, and CPI follows on 10 Dec. Sellers still "
    "control the tape: price sits 38% below its 50-day average, so the bounce fades and "
    "BTC retests the lows into Christmas. Call: $41,850 on Christmas Day 2026, range $38,500-$45,000, "
    "confidence 55%. Wrong if: ETFs print two straight inflow days over $300m, or BTC "
    "closes a week above $52,000."
)


def main() -> None:
    text = TEXT.strip()
    encoded = text.encode("utf-8")
    assert 1 <= len(text) <= 800, f"entry is {len(text)} chars, must be 1-800"
    assert text.strip(), "entry must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)
    print(text)
    print(f"[{len(text)} chars, {len(encoded)} bytes]")


if __name__ == "__main__":
    main()
