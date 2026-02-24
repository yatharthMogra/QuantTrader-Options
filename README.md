# QuantTrader: Black-Scholes Pricing & Greeks Lab

This repo is a compact options lab I built to deepen my understanding of
European options pricing and risk sensitivities. It implements the
Black-Scholes model, analytical Greeks, and numerical Greeks for validation.

## What it does

- Prices European call and put options using the Black-Scholes model.
- Computes analytical Greeks (Delta, Gamma, Vega, Theta, Rho) for calls and puts.
- Validates analytical Greeks against numerical finite-difference approximations.
- Provides small, readable scripts to inspect how option risk changes across
  moneyness, volatility, and time-to-expiration.

## Quick start

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python -m pytest -q
```

## Quick demo

Example: price an at-the-money call, and inspect its risk profile.

```python
from quanttrader.black_scholes import price_european_option, delta, gamma, vega, theta, rho

S, K, T, r, sigma = 100, 100, 30/365, 0.05, 0.20  # spot, strike, 30 days, 5% rate, 20% vol

price = price_european_option(S, K, T, r, sigma, option_type="call")
print(f"Call Price: {price:.2f}")

print("Greeks:")
print(f"  Delta: {delta(S, K, T, r, sigma, 'call'):.4f}")
print(f"  Gamma: {gamma(S, K, T, r, sigma):.6f}")
print(f"  Vega : {vega(S, K, T, r, sigma):.4f}")
print(f"  Theta: {theta(S, K, T, r, sigma, 'call'):.4f}")
print(f"  Rho  : {rho(S, K, T, r, sigma, 'call'):.4f}")
```

For this short-dated, at-the-money call:

- Delta is around 0.5, so the option behaves like roughly half a share.
- Gamma tends to peak near ATM, so small spot moves shift Delta quickly.
- Vega shows sensitivity to implied volatility changes.
- Theta is negative, reflecting time decay in long option positions.

These are the basic building blocks of hedging and risk management for a
market-maker.

## Sanity checks

I also validate analytical Greeks against numerical finite-difference
approximations to catch implementation errors.

```python
from quanttrader.black_scholes import delta
from quanttrader.numerical_greeks import delta_fd

S, K, T, r, sigma = 105, 100, 0.5, 0.03, 0.25

print("Analytical Delta:", delta(S, K, T, r, sigma, "call"))
print("Numerical Delta  :", delta_fd(S, K, T, r, sigma, "call"))
```

In typical cases, the values match within a small tolerance, giving confidence
in the implementation.

## Example scripts

- `python examples/example_basic_greeks.py`
- `python examples/example_sanity_checks.py`

## Why I built this

I built this project as part of my preparation for options trading roles.
Instead of only reading about Black-Scholes and Greeks, I wanted to implement
them from scratch, validate the math numerically, and use the outputs to build
real intuition for option risk.
