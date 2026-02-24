"""Tests for analytical Greeks vs finite-difference Greeks."""

import pytest

from quanttrader.black_scholes import delta, gamma, rho, theta, vega
from quanttrader.numerical_greeks import delta_fd, gamma_fd, rho_fd, theta_fd, vega_fd


@pytest.mark.parametrize(
    "S,K,T,r,sigma,option_type",
    [
        (95.0, 100.0, 0.4, 0.02, 0.25, "call"),
        (100.0, 100.0, 30.0 / 365.0, 0.05, 0.20, "call"),
        (110.0, 100.0, 0.8, 0.01, 0.18, "call"),
        (95.0, 100.0, 0.4, 0.02, 0.25, "put"),
        (100.0, 100.0, 30.0 / 365.0, 0.05, 0.20, "put"),
        (110.0, 100.0, 0.8, 0.01, 0.18, "put"),
    ],
)
def test_analytical_and_numerical_greeks_align(
    S: float, K: float, T: float, r: float, sigma: float, option_type: str
) -> None:
    assert delta(S, K, T, r, sigma, option_type) == pytest.approx(
        delta_fd(S, K, T, r, sigma, option_type), rel=2e-4, abs=2e-4
    )
    assert gamma(S, K, T, r, sigma) == pytest.approx(
        gamma_fd(S, K, T, r, sigma, option_type), rel=2e-3, abs=2e-3
    )
    assert vega(S, K, T, r, sigma) == pytest.approx(
        vega_fd(S, K, T, r, sigma, option_type), rel=2e-4, abs=2e-4
    )
    assert theta(S, K, T, r, sigma, option_type) == pytest.approx(
        theta_fd(S, K, T, r, sigma, option_type), rel=3e-3, abs=3e-3
    )
    assert rho(S, K, T, r, sigma, option_type) == pytest.approx(
        rho_fd(S, K, T, r, sigma, option_type), rel=2e-4, abs=2e-4
    )


def test_greek_sanity_constraints() -> None:
    S, K, T, r, sigma = 100.0, 100.0, 0.5, 0.03, 0.2
    call_delta = delta(S, K, T, r, sigma, "call")
    put_delta = delta(S, K, T, r, sigma, "put")
    gamma_value = gamma(S, K, T, r, sigma)
    call_theta = theta(S, K, T, r, sigma, "call")

    assert 0.0 < call_delta < 1.0
    assert -1.0 < put_delta < 0.0
    assert gamma_value > 0.0
    assert call_theta < 0.0
