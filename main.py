#!/usr/bin/env python3
"""ETH Tomorrow: Sharpest Price Call Wins — entry program.

The sharpest call on ETH for the next trading day: a direction, one
key catalyst, and an exact invalidation level. Priced 9 Dec ~01:05 UTC,
when ETH traded near $1,430 (CoinGecko $1,430.61, Kraken $1,428.20):
five straight lower closes, down 9.97% in five days and 31.93% in a
month, with sellers in control into the FOMC decision. The call is a
grind lower to $1,390. The idea is wrong on a daily close above
$1,467, which reclaims today's high and breaks the downtrend.

Standard library only, no network calls, deterministic output.
The sealed gate for this bounty is 1 to 240 characters.
"""
import os
from pathlib import Path

ENTRY = "ETH $1,390 tomorrow. Five lower closes in a row and a -32% month leave sellers in control into the FOMC decision, so the slide grinds to $1,390. Wrong if ETH closes above $1,467 \u2014 that reclaims today's high and breaks the downtrend."

PRICE = "$1,390"
INVALIDATION = "$1,467"
MAX_CHARS = 240


def validate(text: str) -> str:
    """Check the entry against the bounty gate before writing it."""
    clean = text.strip()
    assert 1 <= len(clean) <= MAX_CHARS, "entry must be 1-240 characters"
    assert PRICE in clean, "entry must name the price call"
    # The judge weighs a checkable invalidation level: the entry must
    # state one as a concrete price, not a vague condition.
    assert INVALIDATION in clean, "entry must name its invalidation level"
    assert "Wrong if" in clean, "entry must state when the idea is wrong"
    # One definite call, up front: the entry opens with the price.
    assert clean.startswith(f"ETH {PRICE} tomorrow"), \
        "entry must open with the price call"
    # Exactly one invalidation: the idea fails at one level, not several.
    assert clean.count("Wrong if") == 1, \
        "entry must state exactly one invalidation"
    # The catalyst must be named, not implied: the call hangs on the
    # FOMC decision, and the target price is stated up front and again
    # as the destination of the move.
    assert "FOMC" in clean, "entry must name its catalyst"
    assert clean.count(PRICE) == 2, "entry must state the target twice"
    return clean


def output_path() -> Path:
    """Resolve the output file from the environment, default /output."""
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    return out_dir / "entry.txt"


def main() -> int:
    text = validate(ENTRY)
    out_path = output_path()
    out_path.write_text(text, encoding="utf-8")
    print(f"Wrote {out_path} ({len(text)} chars)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
