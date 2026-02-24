"""Compare analytical and numerical Greeks for sanity checks."""

import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parents[1]))

from quanttrader.black_scholes import delta, gamma, rho, theta, vega
from quanttrader.numerical_greeks import delta_fd, gamma_fd, rho_fd, theta_fd, vega_fd


def main() -> None:
    S, K, T, r, sigma = 105, 100, 0.5, 0.03, 0.25
    option_type = "call"

    print(f"Inputs: S={S}, K={K}, T={T}, r={r}, sigma={sigma}, type={option_type}")
    print("\nAnalytical vs Numerical Greeks")
    print("--------------------------------")

    analytical = {
        "Delta": delta(S, K, T, r, sigma, option_type),
        "Gamma": gamma(S, K, T, r, sigma),
        "Vega": vega(S, K, T, r, sigma),
        "Theta": theta(S, K, T, r, sigma, option_type),
        "Rho": rho(S, K, T, r, sigma, option_type),
    }

    numerical = {
        "Delta": delta_fd(S, K, T, r, sigma, option_type),
        "Gamma": gamma_fd(S, K, T, r, sigma, option_type),
        "Vega": vega_fd(S, K, T, r, sigma, option_type),
        "Theta": theta_fd(S, K, T, r, sigma, option_type),
        "Rho": rho_fd(S, K, T, r, sigma, option_type),
    }

    for greek in ["Delta", "Gamma", "Vega", "Theta", "Rho"]:
        a = analytical[greek]
        n = numerical[greek]
        print(f"{greek:>5}: analytical={a: .6f} | numerical={n: .6f} | abs_diff={abs(a-n):.6e}")


if __name__ == "__main__":
    main()
