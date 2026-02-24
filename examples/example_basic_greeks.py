"""Quick story-style demo for price + Greeks."""

import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parents[1]))

from quanttrader.black_scholes import delta, gamma, price_european_option, rho, theta, vega


def main() -> None:
    S, K, T, r, sigma = 100, 100, 30 / 365, 0.05, 0.20

    price = price_european_option(S, K, T, r, sigma, option_type="call")
    print(f"Call Price: {price:.2f}")

    print("Greeks:")
    print(f"  Delta: {delta(S, K, T, r, sigma, 'call'):.4f}")
    print(f"  Gamma: {gamma(S, K, T, r, sigma):.6f}")
    print(f"  Vega : {vega(S, K, T, r, sigma):.4f}")
    print(f"  Theta: {theta(S, K, T, r, sigma, 'call'):.4f}")
    print(f"  Rho  : {rho(S, K, T, r, sigma, 'call'):.4f}")


if __name__ == "__main__":
    main()
