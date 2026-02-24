"""Finite-difference Greeks for validating analytical Black-Scholes Greeks."""

from __future__ import annotations

from .black_scholes import price_european_option


def _spot_step(S: float, rel_step: float) -> float:
    return max(S * rel_step, 1e-8)


def delta_fd(
    S: float,
    K: float,
    T: float,
    r: float,
    sigma: float,
    option_type: str = "call",
    rel_step: float = 1e-4,
) -> float:
    """Central-difference Delta."""
    h = _spot_step(S, rel_step)
    up = price_european_option(S + h, K, T, r, sigma, option_type)
    down = price_european_option(S - h, K, T, r, sigma, option_type)
    return (up - down) / (2.0 * h)


def gamma_fd(
    S: float,
    K: float,
    T: float,
    r: float,
    sigma: float,
    option_type: str = "call",
    rel_step: float = 1e-4,
) -> float:
    """Central-difference Gamma."""
    h = _spot_step(S, rel_step)
    up = price_european_option(S + h, K, T, r, sigma, option_type)
    mid = price_european_option(S, K, T, r, sigma, option_type)
    down = price_european_option(S - h, K, T, r, sigma, option_type)
    return (up - 2.0 * mid + down) / (h * h)


def vega_fd(
    S: float,
    K: float,
    T: float,
    r: float,
    sigma: float,
    option_type: str = "call",
    vol_step: float = 1e-4,
) -> float:
    """Central-difference Vega per 1.00 volatility move."""
    h = max(vol_step, 1e-8)
    up = price_european_option(S, K, T, r, sigma + h, option_type)
    down = price_european_option(S, K, T, r, sigma - h, option_type)
    return (up - down) / (2.0 * h)


def theta_fd(
    S: float,
    K: float,
    T: float,
    r: float,
    sigma: float,
    option_type: str = "call",
    time_step: float = 1e-4,
) -> float:
    """
    Finite-difference Theta in trader convention.

    Theta is defined as -dPrice/dT where T is time-to-maturity in years.
    Uses central differences when possible, forward differences near expiry.
    """
    h = max(time_step, 1e-8)
    if T > h:
        up = price_european_option(S, K, T + h, r, sigma, option_type)
        down = price_european_option(S, K, T - h, r, sigma, option_type)
        return -((up - down) / (2.0 * h))

    up = price_european_option(S, K, T + h, r, sigma, option_type)
    mid = price_european_option(S, K, T, r, sigma, option_type)
    return -((up - mid) / h)


def rho_fd(
    S: float,
    K: float,
    T: float,
    r: float,
    sigma: float,
    option_type: str = "call",
    rate_step: float = 1e-4,
) -> float:
    """Central-difference Rho per 1.00 rate move."""
    h = max(rate_step, 1e-8)
    up = price_european_option(S, K, T, r + h, sigma, option_type)
    down = price_european_option(S, K, T, r - h, sigma, option_type)
    return (up - down) / (2.0 * h)
