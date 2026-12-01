# Options Pricing & Risk Toolkit

A Python toolkit for pricing European options using Black-Scholes, calculating option Greeks, and estimating portfolio Value at Risk (VaR), with an interactive Streamlit dashboard.

Built as a quantitative finance learning project alongside an MBA in AI & Data Science.

## Features

- European call and put pricing (Black-Scholes), with continuous dividend yield
- Delta, Gamma, Vega, Theta and Rho calculations
- Historical, parametric and Monte Carlo VaR
- Stock price history using yfinance
- Streamlit dashboard for option pricing, Greek sensitivities and portfolio VaR
- Unit tests for pricing relationships and risk calculations

## Run locally

```bash
git clone https://github.com/Ritik2617/options-risk-toolkit.git
cd options-risk-toolkit
python -m venv venv
# Windows: venv\Scripts\activate
# macOS/Linux: source venv/bin/activate
pip install -r requirements.txt
streamlit run app.py
```

Run tests:

```bash
pytest
```

## Project structure

```
app.py
src/
  black_scholes.py
  greeks.py
  var.py
tests/
  test_black_scholes.py
notebooks/
requirements.txt
pytest.ini
```

## Model notes & limitations

- Black-Scholes assumes constant volatility and models European-style options.
- Parametric and Monte Carlo VaR use normally distributed returns and may understate extreme tail losses.
- The dashboard uses equal portfolio weights for its VaR illustration.
- This project is educational and is not investment advice.

## Potential extensions

Implied volatility solver, binomial pricing for American options, configurable portfolio weights, and Expected Shortfall (CVaR).
