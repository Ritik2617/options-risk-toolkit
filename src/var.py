"""Value at Risk (VaR) for a portfolio of returns."""
import numpy as np
from scipy.stats import norm

def historical_var(returns, confidence=0.95, portfolio_value=1.0):
    """Historical VaR; returns a positive loss estimate."""
    returns = np.asarray(returns)
    cutoff = np.percentile(returns, (1 - confidence) * 100)
    return -cutoff * portfolio_value

def parametric_var(returns, confidence=0.95, portfolio_value=1.0):
    """Parametric VaR assuming normal returns."""
    returns = np.asarray(returns)
    mu, sigma = returns.mean(), returns.std(ddof=1)
    z = norm.ppf(1 - confidence)
    return -(mu + z * sigma) * portfolio_value

def monte_carlo_var(returns, confidence=0.95, portfolio_value=1.0, n_sims=100_000, seed=42):
    """Monte Carlo VaR using normally distributed simulated returns."""
    returns = np.asarray(returns)
    rng = np.random.default_rng(seed)
    sims = rng.normal(returns.mean(), returns.std(ddof=1), n_sims)
    return -np.percentile(sims, (1 - confidence) * 100) * portfolio_value

def portfolio_returns(price_df, weights):
    """Weighted daily returns from a DataFrame of prices."""
    weights = np.asarray(weights, dtype=float)
    weights = weights / weights.sum()
    daily = price_df.pct_change().dropna()
    return daily.dot(weights)
