import arch.data.frenchdata
import arch.data.sp500
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

s = 0.4 / 100  # financing spread over T-bills
f = 0.92 / 100  # expense ratio


def load(start="2005", stop="2018"):
    """daily S&P 500 total return R and T-bill return r
    https://github.com/datasets/s-and-p-500 (dividends)"""
    R = arch.data.sp500.load()["Adj Close"].pct_change().dropna()
    month = R.index.to_period("M")
    days = R.groupby(month).transform("size")
    div = pd.read_csv("https://raw.githubusercontent.com/datasets/s-and-p-500/main/data/data.csv", index_col="Date", parse_dates=True)
    y = (div["Dividend"] / div["SP500"]).to_period("M").reindex(month).values / 12
    rf = arch.data.frenchdata.load()["RF"].to_period("M").reindex(month).ffill().values / 100
    return (R + y / days)[start:stop], (rf / days)[start:stop]


def growth_daily(L, R, r):
    """annual log growth of a fund reset daily to leverage L"""
    x = L * R - (L - 1) * (r + s / 252) - f / 252
    return 252 * np.log1p(x).mean()


def growth(L, R, r):
    """annual log growth from index growth and variance alone
    https://doi.org/10.1137/090760805"""
    g1, sigma2 = 252 * np.log1p(R).mean(), 252 * (R**2).mean()
    return L * g1 - (L - 1) * (252 * r.mean() + s) - f - (L**2 - L) * sigma2 / 2


def test_growth():
    """closed form against daily compounding, 2005-2018"""
    R, r = load()
    L = np.linspace(1, 5, 81)
    daily = np.array([growth_daily(i, R, r) for i in L])
    np.testing.assert_allclose(growth(L, R, r)[L <= 3], daily[L <= 3], atol=2e-3)

    fig, ax = plt.subplots(constrained_layout=True)
    ax.plot(L, 100 * growth(L, R, r), label="closed form")
    ax.plot(L[::5], 100 * daily[::5], "o", label="daily compounding")
    ax.set_xlabel("leverage $L$")
    ax.set_ylabel("log growth (%/yr)")
    ax.legend()
    fig.savefig("./public/assets/leverage_growth.svg")


if __name__ == "__main__":
    test_growth()
