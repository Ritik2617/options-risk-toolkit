"""Black-Scholes pricing for European options."""
from math import log, sqrt, exp
from scipy.stats import norm

def d1_d2(S, K, T, r, sigma, q=0.0):
    """Return d1 and d2 terms used throughout Black-Scholes."""
    if T <= 0 or sigma <= 0 or S <= 0 or K <= 0:
        raise ValueError("S, K, T and sigma must all be positive.")
    d1 = (log(S / K) + (r - q + 0.5 * sigma**2) * T) / (sigma * sqrt(T))
    d2 = d1 - sigma * sqrt(T)
    return d1, d2

def bs_price(S, K, T, r, sigma, option_type="call", q=0.0):
    """Price a European call or put."""
    d1, d2 = d1_d2(S, K, T, r, sigma, q)
    if option_type == "call":
        return S * exp(-q * T) * norm.cdf(d1) - K * exp(-r * T) * norm.cdf(d2)
    if option_type == "put":
        return K * exp(-r * T) * norm.cdf(-d2) - S * exp(-q * T) * norm.cdf(-d1)
    raise ValueError("option_type must be 'call' or 'put'.")
