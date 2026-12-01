# Options Pricing & Risk Toolkit

A Python toolkit that prices European options with the Black-Scholes model, calculates the
Greeks, and estimates portfolio Value at Risk (VaR), with an interactive Streamlit dashboard.

Built while studying Quantitative Finance as part of my MBA (AI & Data Science).

## Features

- **Black-Scholes pricing** for European calls and puts, with continuous dividend yield
- **Greeks**: Delta, Gamma, Vega, Theta, Rho
- **Value at Risk** using three methods: historical, parametric (normal), and Monte Carlo
- **Live market data** via `yfinance` for the VaR calculation
- **Streamlit dashboard** with price-vs-spot charts and a returns histogram
- **Unit tests** covering known prices, put-call parity, Greek relationships, and VaR

## Project structure

```
options-risk-toolkit/
├── app.py                  # Streamlit dashboard
├── src/
│   ├── black_scholes.py    # option pricing
│   ├── greeks.py           # Delta, Gamma, Vega, Theta, Rho
│   └── var.py              # historical / parametric / Monte Carlo VaR
├── tests/
│   └── test_black_scholes.py
├── notebooks/              # exploratory analysis
├── requirements.txt
└── pytest.ini
```

## Getting started

```bash
git clone https://github.com/YOUR-USERNAME/options-risk-toolkit.git
cd options-risk-toolkit
python -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate
pip install -r requirements.txt
streamlit run app.py
```

Run the tests:

```bash
pytest
```

## Example

```python
from src.black_scholes import bs_price
from src.greeks import all_greeks

# Spot 100, strike 100, 1 year, 5% rate, 20% volatility
print(bs_price(100, 100, 1, 0.05, 0.20, "call"))   # ~10.45
print(all_greeks(100, 100, 1, 0.05, 0.20, "call"))
```

## The maths in plain English

- **Black-Scholes**: the fair price of an option is the expected payoff at expiry, discounted
  back to today, assuming the stock follows a random walk with constant volatility.
- **Greeks**: how much the option price changes when one input moves. Delta is the stock
  price, Gamma is how fast Delta changes, Vega is volatility, Theta is time passing, and Rho is
  interest rates.
- **VaR**: the loss that should not be exceeded on a given day with a given confidence (for
  example, a 95% 1-day VaR of 2,000 means a loss bigger than 2,000 is expected on only about
  1 day in 20).

## Limitations

- Black-Scholes assumes constant volatility and applies to European options only.
- Parametric and Monte Carlo VaR assume normally distributed returns, which understates tail risk.
- VaR in the dashboard uses equal weights; this is for learning, not investment advice.

## Possible next steps

- Implied volatility solver
- Binomial tree for American options
- Custom portfolio weights and expected shortfall (CVaR)

## License

MIT