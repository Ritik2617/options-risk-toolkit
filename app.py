"""Streamlit dashboard for the Options Pricing & Risk Toolkit.
Run with: streamlit run app.py
"""
import numpy as np
import pandas as pd
import plotly.graph_objects as go
import streamlit as st

from src.black_scholes import bs_price
from src.greeks import all_greeks
from src.var import historical_var, monte_carlo_var, parametric_var, portfolio_returns

st.set_page_config(page_title="Options & Risk Toolkit", layout="wide")
st.title("Options Pricing & Risk Toolkit")
tab_opt, tab_var = st.tabs(["Option pricing & Greeks", "Portfolio VaR"])

with tab_opt:
    st.sidebar.header("Option inputs")
    S = st.sidebar.number_input("Spot price (S)", min_value=0.01, value=100.0)
    K = st.sidebar.number_input("Strike price (K)", min_value=0.01, value=100.0)
    T = st.sidebar.number_input("Time to expiry (years)", min_value=0.01, value=1.0)
    r = st.sidebar.number_input("Risk-free rate (e.g. 0.05 = 5%)", value=0.05, format="%.4f")
    sigma = st.sidebar.number_input("Volatility (e.g. 0.20 = 20%)", min_value=0.001, value=0.20, format="%.4f")
    q = st.sidebar.number_input("Dividend yield", value=0.0, format="%.4f")
    call = bs_price(S, K, T, r, sigma, "call", q)
    put = bs_price(S, K, T, r, sigma, "put", q)
    c1, c2 = st.columns(2)
    c1.metric("Call price", f"{call:,.4f}")
    c2.metric("Put price", f"{put:,.4f}")
    greeks = pd.DataFrame({
        "Call": all_greeks(S, K, T, r, sigma, "call", q),
        "Put": all_greeks(S, K, T, r, sigma, "put", q),
    }).round(4)
    st.subheader("Greeks")
    st.dataframe(greeks, use_container_width=True)
    st.caption("Vega is per 1% change in volatility, Theta per day, Rho per 1% change in rate.")
    spots = np.linspace(S * 0.5, S * 1.5, 100)
    fig = go.Figure()
    fig.add_scatter(x=spots, y=[bs_price(s, K, T, r, sigma, "call", q) for s in spots], name="Call")
    fig.add_scatter(x=spots, y=[bs_price(s, K, T, r, sigma, "put", q) for s in spots], name="Put")
    fig.update_layout(title="Option price vs spot price", xaxis_title="Spot", yaxis_title="Option price")
    st.plotly_chart(fig, use_container_width=True)

with tab_var:
    st.subheader("Portfolio Value at Risk")
    tickers = st.text_input("Tickers (comma separated)", "AAPL, MSFT, GOOGL")
    period = st.selectbox("History", ["1y", "2y", "5y"], index=1)
    value = st.number_input("Portfolio value", min_value=1.0, value=100000.0)
    conf = st.slider("Confidence level", 0.90, 0.99, 0.95, 0.01)
    if st.button("Calculate VaR"):
        try:
            import yfinance as yf
            names = [t.strip().upper() for t in tickers.split(",") if t.strip()]
            prices = yf.download(names, period=period, auto_adjust=True, progress=False)["Close"]
            if isinstance(prices, pd.Series):
                prices = prices.to_frame(names[0])
            prices = prices.dropna()
            rets = portfolio_returns(prices, np.ones(prices.shape[1]))
            results = pd.DataFrame({
                "Method": ["Historical", "Parametric", "Monte Carlo"],
                "1-day VaR": [
                    historical_var(rets, conf, value),
                    parametric_var(rets, conf, value),
                    monte_carlo_var(rets, conf, value),
                ],
            })
            results["1-day VaR"] = results["1-day VaR"].round(2)
            st.dataframe(results, use_container_width=True)
            st.caption(f"With {conf:.0%} confidence, the portfolio should not lose more than these amounts in one day (equal-weighted).")
            hist = go.Figure(go.Histogram(x=rets, nbinsx=50))
            hist.add_vline(x=-historical_var(rets, conf), line_dash="dash", line_color="red")
            hist.update_layout(title="Daily portfolio returns", xaxis_title="Return")
            st.plotly_chart(hist, use_container_width=True)
        except Exception as exc:
            st.error(f"Could not fetch data: {exc}")
