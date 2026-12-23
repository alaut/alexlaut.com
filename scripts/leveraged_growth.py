"""Log growth of a daily-reset leveraged S&P 500 fund: closed form against daily compounding.

Needs the `arch` package for its bundled daily S&P 500 (1999-2018) and
Fama-French risk-free (one-month T-bill) data. Run from the repository root:
    python scripts/leveraged_growth.py
Writes public/assets/leverage_growth.svg, prints the table on /yolo, and
rewrites the simulated UPRO months (January 2005 to June 2009) in upro.csv.
s and f are UPRO's effective financing spread and expense ratio, as estimated
from the fund's record by yolo_advantage.py.
"""

import arch.data.frenchdata
import arch.data.sp500
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

from figstyle import ASSETS, BLUE, COPPER, INK2, save, use

s = 1.0 / 100  # effective financing spread over T-bills
f = 0.9 / 100  # expense ratio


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


def table():
    """sigma, g_1, g_3 (closed form), L* and the L = 3 threshold for the periods on /yolo;
    the split is UPRO's launch, 25 June 2009"""
    for a, b in [("2005", "2009-06-25"), ("2009-06-26", "2018"), ("2005", "2018")]:
        R, r = load(a, b)
        g1, sigma2, rb = 252 * np.log1p(R).mean(), 252 * (R**2).mean(), 252 * r.mean()
        mu = g1 + sigma2 / 2
        print(
            f"{a} to {b}: sigma {100 * np.sqrt(sigma2):.1f}%  g1 {100 * g1:.1f}%  "
            f"g3 daily {100 * growth_daily(3, R, r):.1f}% closed {100 * growth(3, R, r):.1f}%  "
            f"L* {(mu - rb - s) / sigma2:.1f}  r {100 * rb:.2f}%  "
            f"threshold {100 * (rb + s + f / 2 + 1.5 * sigma2):.1f}%"
        )


def prelaunch():
    """UPRO launched 25 June 2009; before that each day is 3R - 2(r + s) - f"""
    R, r = load("2005", "2009-06-30")
    x = 3 * R - 2 * (r + s / 252) - f / 252
    m = (1 + x).groupby(x.index.to_period("M")).prod() - 1
    csv = ASSETS / "upro.csv"
    d = pd.read_csv(csv, dtype={"month": str})
    k = d["month"] <= "2009-06"
    d.loc[k, "upro"] = m.reindex(pd.PeriodIndex(d.loc[k, "month"], freq="M")).round(8).values
    d.to_csv(csv, index=False, lineterminator="\n")


def test_growth():
    """closed form against daily compounding, 2005-2018"""
    R, r = load()
    L = np.linspace(0, 5, 101)
    daily = np.array([growth_daily(i, R, r) for i in L])
    closed = growth(L, R, r)
    k = L <= 3
    np.testing.assert_allclose(closed[k & (L >= 1)], daily[k & (L >= 1)], atol=2e-3)

    fig, ax = plt.subplots()
    ax.axhline(0, color=INK2, lw=0.8)
    ax.plot(L, 100 * closed, color=COPPER, label="closed form")
    ax.plot(L[::10], 100 * daily[::10], "o", color=BLUE, mfc="white", mew=1.4, label="daily compounding", clip_on=False)
    ax.set_ylim(top=100 * closed.max() + 2)
    for x in (1, 3):
        ax.axvline(x, color=INK2, lw=0.8, ls=":")
        ax.annotate("index" if x == 1 else "UPRO", (x, ax.get_ylim()[1]), xytext=(3, -12),
                    textcoords="offset points", color=INK2, fontsize=9)
    g1, sigma2 = 252 * np.log1p(R).mean(), 252 * (R**2).mean()
    best = (g1 + sigma2 / 2 - 252 * r.mean() - s) / sigma2  # Kelly fraction
    peak = 100 * growth(best, R, r)
    ax.plot(best, peak, "D", color=COPPER, ms=5)
    ax.annotate(f"$L^* = {best:.1f}$", (best, peak), xytext=(0, 9), textcoords="offset points",
                ha="center", va="bottom", fontsize=10)
    ax.set_xlim(0, 5)
    ax.grid(axis="x", visible=False)
    ax.set_xlabel("leverage $L$")
    ax.set_ylabel("annual log growth $g_L$ (%)")
    ax.legend(loc="lower left")
    save(fig, "leverage_growth.svg")


if __name__ == "__main__":
    use()
    table()
    test_growth()
    prelaunch()
