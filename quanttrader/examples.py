"""Simple user-facing demos for pricing and Greeks."""

from __future__ import annotations

from .black_scholes import delta, gamma, price_european_option, rho, theta, vega


def run_demo_option() -> None:
    """Print price and Greeks for ITM/ATM/OTM calls."""
    scenarios = [
        ("ITM Call", 120.0, 100.0, 45.0 / 365.0, 0.04, 0.22, "call"),
        ("ATM Call", 100.0, 100.0, 30.0 / 365.0, 0.05, 0.20, "call"),
        ("OTM Call", 90.0, 100.0, 60.0 / 365.0, 0.03, 0.25, "call"),
    ]

    for label, S, K, T, r, sigma, option_type in scenarios:
        price = price_european_option(S, K, T, r, sigma, option_type)
        print(f"\n{label}")
        print(f"  Inputs: S={S:.2f}, K={K:.2f}, T={T:.4f}, r={r:.4f}, sigma={sigma:.4f}")
        print(f"  Price: {price:.4f}")
        print(f"  Delta: {delta(S, K, T, r, sigma, option_type):.6f}")
        print(f"  Gamma: {gamma(S, K, T, r, sigma):.6f}")
        print(f"  Vega : {vega(S, K, T, r, sigma):.6f}")
        print(f"  Theta: {theta(S, K, T, r, sigma, option_type):.6f}")
        print(f"  Rho  : {rho(S, K, T, r, sigma, option_type):.6f}")
