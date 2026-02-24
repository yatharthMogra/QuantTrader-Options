"""Black-Scholes pricing and analytical Greeks for European options."""

from __future__ import annotations

import math
from typing import Tuple

from scipy.stats import norm


def _validate_inputs(S: float, K: float, T: float, r: float, sigma: float) -> None:
    if S <= 0:
        raise ValueError("Spot price S must be positive.")
    if K <= 0:
        raise ValueError("Strike price K must be positive.")
    if T <= 0:
        raise ValueError("Time to maturity T must be positive.")
    if sigma <= 0:
        raise ValueError("Volatility sigma must be positive.")
    if not math.isfinite(r):
        raise ValueError("Risk-free rate r must be finite.")


def _normalize_option_type(option_type: str) -> str:
    opt = option_type.strip().lower()
    if opt not in {"call", "put"}:
        raise ValueError("option_type must be either 'call' or 'put'.")
    return opt


def _d1_d2(S: float, K: float, T: float, r: float, sigma: float) -> Tuple[float, float]:
    _validate_inputs(S, K, T, r, sigma)
    sqrt_t = math.sqrt(T)
    d1 = (math.log(S / K) + (r + 0.5 * sigma * sigma) * T) / (sigma * sqrt_t)
    d2 = d1 - sigma * sqrt_t
    return d1, d2


def price_european_option(
    S: float, K: float, T: float, r: float, sigma: float, option_type: str = "call"
) -> float:
    """Return Black-Scholes price for a European call or put."""
    opt = _normalize_option_type(option_type)
    d1, d2 = _d1_d2(S, K, T, r, sigma)
    discount = math.exp(-r * T)

    if opt == "call":
        return S * norm.cdf(d1) - K * discount * norm.cdf(d2)
    return K * discount * norm.cdf(-d2) - S * norm.cdf(-d1)


def delta(
    S: float, K: float, T: float, r: float, sigma: float, option_type: str = "call"
) -> float:
    """Return Delta for a European call or put."""
    opt = _normalize_option_type(option_type)
    d1, _ = _d1_d2(S, K, T, r, sigma)
    if opt == "call":
        return norm.cdf(d1)
    return norm.cdf(d1) - 1.0


def gamma(S: float, K: float, T: float, r: float, sigma: float) -> float:
    """Return Gamma for a European option (same for call and put)."""
    d1, _ = _d1_d2(S, K, T, r, sigma)
    return norm.pdf(d1) / (S * sigma * math.sqrt(T))


def vega(S: float, K: float, T: float, r: float, sigma: float) -> float:
    """
    Return Vega for a European option.

    Vega here is per 1.00 volatility point (not per 1%).
    """
    d1, _ = _d1_d2(S, K, T, r, sigma)
    return S * norm.pdf(d1) * math.sqrt(T)


def theta(
    S: float, K: float, T: float, r: float, sigma: float, option_type: str = "call"
) -> float:
    """
    Return annualized Theta for a European call or put.

    Theta follows trader convention (time decay) and is typically negative
    for long calls and puts under standard assumptions.
    """
    opt = _normalize_option_type(option_type)
    d1, d2 = _d1_d2(S, K, T, r, sigma)
    first_term = -(S * norm.pdf(d1) * sigma) / (2.0 * math.sqrt(T))
    discount = math.exp(-r * T)

    if opt == "call":
        return first_term - r * K * discount * norm.cdf(d2)
    return first_term + r * K * discount * norm.cdf(-d2)


def rho(
    S: float, K: float, T: float, r: float, sigma: float, option_type: str = "call"
) -> float:
    """
    Return Rho for a European call or put.

    Rho here is per 1.00 rate move (not per 1%).
    """
    opt = _normalize_option_type(option_type)
    _, d2 = _d1_d2(S, K, T, r, sigma)
    discount = math.exp(-r * T)

    if opt == "call":
        return K * T * discount * norm.cdf(d2)
    return -K * T * discount * norm.cdf(-d2)
