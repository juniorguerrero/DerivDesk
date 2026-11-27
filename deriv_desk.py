"""Price fictional European options using a simple closed-form model."""

import argparse
import json
from math import erfc, exp, isfinite, log, pi, sqrt
from pathlib import Path


def cdf(value):
    return erfc(-value / sqrt(2)) / 2


def european(spot, strike, years, rate, volatility):
    if not all(isfinite(v) for v in (spot, strike, years, rate, volatility)):
        raise ValueError("Inputs must be finite")
    if min(spot, strike, years, volatility) <= 0:
        raise ValueError("Spot, strike, time, and volatility must be positive")
    scale = volatility * sqrt(years)
    d1 = (log(spot) - log(strike) + (rate + volatility ** 2 / 2) * years) / scale
    d2 = d1 - scale
    discount = strike * exp(-rate * years)
    density = exp(-d1 * d1 / 2) / sqrt(2 * pi)
    return {
        "call": spot * cdf(d1) - discount * cdf(d2),
        "put": discount * cdf(-d2) - spot * cdf(-d1),
        "call_delta": cdf(d1),
        "put_delta": -cdf(-d1),
        "gamma": density / (spot * scale),
        "vega_per_unit_volatility": spot * density * sqrt(years),
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("fixture", type=Path)
    args = parser.parse_args()
    inputs = json.loads(args.fixture.read_text(encoding="utf-8"))
    print(json.dumps(european(**inputs), indent=2))


if __name__ == "__main__":
    main()
