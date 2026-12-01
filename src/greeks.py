"""Option Greeks under Black-Scholes."""
from math import sqrt, exp
from scipy.stats import norm
from .black_scholes import d1_d2

def delta(S, K, T, r, sigma, option_type="call", q=0.0):
    d1, _ = d1_d2(S, K, T, r, sigma, q)
    if option_type == "call":
        return exp(-q * T) * norm.cdf(d1)
    return exp(-q * T) * (norm.cdf(d1) - 1)

def gamma(S, K, T, r, sigma, q=0.0):
    d1, _ = d1_d2(S, K, T, r, sigma, q)
    return exp(-q * T) * norm.pdf(d1) / (S * sigma * sqrt(T))

def vega(S, K, T, r, sigma, q=0.0):
    d1, _ = d1_d2(S, K, T, r, sigma, q)
    return S * exp(-q * T) * norm.pdf(d1) * sqrt(T) / 100

def theta(S, K, T, r, sigma, option_type="call", q=0.0):
    d1, d2 = d1_d2(S, K, T, r, sigma, q)
    decay = -S * exp(-q * T) * norm.pdf(d1) * sigma / (2 * sqrt(T))
    if option_type == "call":
        value = decay - r * K * exp(-r * T) * norm.cdf(d2) + q * S * exp(-q * T) * norm.cdf(d1)
    else:
        value = decay + r * K * exp(-r * T) * norm.cdf(-d2) - q * S * exp(-q * T) * norm.cdf(-d1)
    return value / 365

def rho(S, K, T, r, sigma, option_type="call", q=0.0):
    _, d2 = d1_d2(S, K, T, r, sigma, q)
    if option_type == "call":
        return K * T * exp(-r * T) * norm.cdf(d2) / 100
    return -K * T * exp(-r * T) * norm.cdf(-d2) / 100

def all_greeks(S, K, T, r, sigma, option_type="call", q=0.0):
    """Return every Greek in one dictionary."""
    return {
        "Delta": delta(S, K, T, r, sigma, option_type, q),
        "Gamma": gamma(S, K, T, r, sigma, q),
        "Vega": vega(S, K, T, r, sigma, q),
        "Theta": theta(S, K, T, r, sigma, option_type, q),
        "Rho": rho(S, K, T, r, sigma, option_type, q),
    }
