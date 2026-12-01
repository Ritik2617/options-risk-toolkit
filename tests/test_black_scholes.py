import numpy as np
import pytest
from src.black_scholes import bs_price
from src.greeks import delta, gamma, all_greeks
from src.var import historical_var, parametric_var

S, K, T, r, sigma = 100, 100, 1, 0.05, 0.20

def test_known_call_and_put_prices():
    assert bs_price(S, K, T, r, sigma, "call") == pytest.approx(10.4506, abs=1e-3)
    assert bs_price(S, K, T, r, sigma, "put") == pytest.approx(5.5735, abs=1e-3)

def test_put_call_parity():
    call = bs_price(S, K, T, r, sigma, "call")
    put = bs_price(S, K, T, r, sigma, "put")
    assert call - put == pytest.approx(S - K * np.exp(-r * T), abs=1e-6)

def test_delta_bounds_and_relationship():
    dc = delta(S, K, T, r, sigma, "call")
    dp = delta(S, K, T, r, sigma, "put")
    assert 0 < dc < 1
    assert dc - dp == pytest.approx(1.0, abs=1e-9)

def test_gamma_positive_and_delta_matches_finite_difference():
    assert gamma(S, K, T, r, sigma) > 0
    h = 0.01
    fd = (bs_price(S + h, K, T, r, sigma) - bs_price(S - h, K, T, r, sigma)) / (2 * h)
    assert delta(S, K, T, r, sigma, "call") == pytest.approx(fd, abs=1e-4)

def test_all_greeks_keys():
    assert set(all_greeks(S, K, T, r, sigma)) == {"Delta", "Gamma", "Vega", "Theta", "Rho"}

def test_var_is_positive_and_methods_agree_roughly():
    rng = np.random.default_rng(0)
    rets = rng.normal(0.0005, 0.01, 5000)
    h = historical_var(rets, 0.95)
    p = parametric_var(rets, 0.95)
    assert h > 0 and p > 0
    assert h == pytest.approx(p, rel=0.1)

def test_invalid_inputs_raise():
    with pytest.raises(ValueError):
        bs_price(S, K, 0, r, sigma)
