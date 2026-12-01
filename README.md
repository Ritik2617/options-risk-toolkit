# Options Pricing & Risk Toolkit

<p align="center">
  <strong>European option valuation · Greeks · Portfolio Value at Risk</strong><br/>
  A Python + Streamlit tool for exploring options pricing and market-risk concepts.
</p>

---

## Overview

This project brings together an interactive Black–Scholes option-pricing calculator and a portfolio risk module. Users can adjust market assumptions, view call and put prices, inspect option sensitivities (Greeks), and estimate one-day portfolio Value at Risk (VaR) using multiple approaches.

The dashboard is designed as a practical quantitative-finance learning project—with transparent model inputs, visual outputs, and test coverage.

## Features

### Option pricing and sensitivity
- Calculate European call and put prices using the Black–Scholes model.
- Inputs: spot price, strike, time to expiry, risk-free rate, volatility, and dividend yield.
- Calculate **Delta, Gamma, Vega, Theta, and Rho** for calls and puts.
- Plot option prices across a range of underlying spot prices.

### Portfolio risk
- Fetch historical price data using Yahoo Finance via `yfinance`.
- Estimate one-day VaR using:
  - **Historical VaR** — empirical return distribution.
  - **Parametric VaR** — normal-distribution assumption.
  - **Monte Carlo VaR** — simulated normal returns.
- Select tickers, lookback period, portfolio value, and confidence level.
- View VaR estimates and a daily-return histogram.

> VaR is a loss-threshold estimate, not a maximum-loss guarantee. The dashboard's portfolio returns are equal-weighted.

## Dashboard Preview

### 1. Option Pricing & Greeks
The dashboard displays call/put valuations and a Greeks table side by side. Adjust the assumptions to explore how price and sensitivity metrics respond.

### 2. Option Price vs. Spot Price
The chart compares call and put prices over a range of underlying spot prices, illustrating their different price responses.

### 3. Portfolio Value at Risk
Compare Historical, Parametric, and Monte Carlo one-day VaR estimates for a ticker basket and selected portfolio value.

### 4. Automated Tests
The test suite checks benchmark Black–Scholes prices, put–call parity, Delta relationships, Gamma/finite-difference behavior, Greek output, VaR behavior, and invalid input handling.

<details>
<summary>Screenshot files</summary>

Screenshots are available in the project conversation. They still need to be added to this repository under a `screenshots/` folder before they can be embedded here.
</details>

## Model notes and assumptions

- The pricing module is for **European options** and assumes the Black–Scholes framework.
- VaR methods estimate a one-day loss threshold at a selected confidence level.
- Parametric and Monte Carlo VaR use a normal-return assumption.
- Monte Carlo VaR is simulation-based; it does not eliminate model risk.
- Portfolio weights are equal-weighted in this dashboard implementation.

These assumptions mean results are illustrative and should not be treated as investment advice or a guarantee of future losses.

## Technology Stack

| Area | Tools |
|---|---|
| Language | Python |
| Quantitative calculations | NumPy, SciPy |
| Data handling | pandas |
| Market data | yfinance |
| Interactive dashboard | Streamlit |
| Charts | Plotly |
| Testing | pytest |

## Run Locally

### 1. Clone

```bash
git clone https://github.com/Ritik2617/options-risk-toolkit.git
cd options-risk-toolkit
```

### 2. Create and activate a virtual environment

Windows PowerShell:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

macOS / Linux:

```bash
python -m venv .venv
source .venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Launch dashboard

```bash
streamlit run app.py
```

## Run Tests

From the project root:

```bash
python -m pytest
```

**Local test run:** 7 tests passed (Python 3.12.10, pytest 9.2.0), as shown in the included test-run screenshot.

## Repository Structure

```
options-risk-toolkit/
├── app.py
├── src/
│   ├── black_scholes.py
│   ├── greeks.py
│   └── var.py
├── tests/
│   └── test_black_scholes.py
├── notebooks/
│   └── README.md
├── requirements.txt
└── pytest.ini
```

## Future Improvements

- Add an implied-volatility solver using market option quotes.
- Explore non-normal return distributions and stress scenarios.
- Add expected shortfall (CVaR) alongside VaR.
- Support configurable portfolio weights.
- Add pricing for American-style options using a binomial tree.
- Expand tests to cover edge cases and risk-module functions.

## Disclaimer

This is an educational analytics project. It is not financial advice and should not be used as the sole basis for investment or trading decisions.
