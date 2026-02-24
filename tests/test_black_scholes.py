"""Tests for Black-Scholes pricing."""

import math

import pytest

from quanttrader.black_scholes import price_european_option


def test_known_atm_prices_match_reference_values() -> None:
    # Classic textbook setup.
    S, K, T, r, sigma = 100.0, 100.0, 1.0, 0.05, 0.20
    call = price_european_option(S, K, T, r, sigma, "call")
    put = price_european_option(S, K, T, r, sigma, "put")
    assert call == pytest.approx(10.4506, rel=1e-4, abs=1e-4)
    assert put == pytest.approx(5.5735, rel=1e-4, abs=1e-4)


def test_put_call_parity_holds() -> None:
    S, K, T, r, sigma = 105.0, 100.0, 0.75, 0.03, 0.25
    call = price_european_option(S, K, T, r, sigma, "call")
    put = price_european_option(S, K, T, r, sigma, "put")
    lhs = call - put
    rhs = S - K * math.exp(-r * T)
    assert lhs == pytest.approx(rhs, rel=1e-10, abs=1e-10)


@pytest.mark.parametrize(
    "S,K,T,r,sigma,option_type",
    [
        (125.0, 100.0, 0.5, 0.04, 0.2, "call"),  # ITM call
        (100.0, 100.0, 30.0 / 365.0, 0.05, 0.2, "call"),  # ATM short maturity
        (85.0, 100.0, 1.2, 0.02, 0.3, "call"),  # OTM call
        (85.0, 100.0, 1.2, 0.02, 0.3, "put"),  # ITM put
    ],
)
def test_prices_are_positive_for_representative_cases(
    S: float, K: float, T: float, r: float, sigma: float, option_type: str
) -> None:
    price = price_european_option(S, K, T, r, sigma, option_type)
    assert price > 0.0


def test_invalid_inputs_raise_value_error() -> None:
    with pytest.raises(ValueError):
        price_european_option(-1.0, 100.0, 1.0, 0.05, 0.2, "call")
    with pytest.raises(ValueError):
        price_european_option(100.0, 100.0, 0.0, 0.05, 0.2, "call")
    with pytest.raises(ValueError):
        price_european_option(100.0, 100.0, 1.0, 0.05, 0.0, "call")
    with pytest.raises(ValueError):
        price_european_option(100.0, 100.0, 1.0, 0.05, 0.2, "bad")
