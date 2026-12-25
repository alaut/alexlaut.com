"""Excess log growth of a daily-reset L-times fund over the index, with UPRO's costs.

    g_L - g_1 = (L - 1) mu - (L^2 - 1) sigma^2 / 2 - (L - 1)(r + s) - f,   sigma^2 = 252 sigma_d^2

upro_record() estimates UPRO's effective financing spread s over the 4-week
T-bill from its 2017-2026 record: daily S&P 500 prices and 4-week bill rates
from FRED, monthly UPRO and S&P 500 (SPY from 2019) total returns from upro.csv. FRED serves only
the last ten years of the S&P 500 series.

Writes public/assets/yolo/advantage_L2.svg and advantage_L3.svg.
"""

from io import StringIO
from urllib.request import urlopen

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from matplotlib.colors import TwoSlopeNorm
from scipy.optimize import brentq

from figstyle import ASSETS, INK, INK2, save, use

DAYS = 252
S, F = 1.0, 0.9  # effective financing spread and expense ratio, %/yr
SPY_ER = 0.0945  # %/yr; the spx column is SPY from 2019, so this is added back for those months
# (sigma, g_1) in %/yr from leveraged_growth.py table(): daily S&P 500 total returns
PERIODS = {"2005–09": (24.7, -4.1), "2009–18": (15.1, 12.6)}


def fred(series_id):
    with urlopen(f"https://fred.stlouisfed.org/graph/fredgraph.csv?id={series_id}") as r:
        return pd.read_csv(StringIO(r.read().decode()), index_col=0, parse_dates=True).iloc[:, 0].dropna()


def upro_record(windows=(("2017-01", "2026-11"), ("2019-01", "2026-11"), ("2022-01", "2026-11"))):
    """sigma, g_1, r and the spread s that reproduces UPRO's realized log growth under daily
    compounding, for each window; returns the first window's (sigma, g_1) and the last 4-week bill rate"""
    px, tb = fred("SP500"), fred("DTB4WK")
    d = pd.read_csv(ASSETS / "upro.csv")
    d.index = pd.PeriodIndex(d["month"], freq="M")
    first = None
    for a, b in windows:
        R = px.pct_change().dropna()[a:b]
        rd = tb.reindex(R.index).ffill().bfill() / 100 / DAYS
        m = d.loc[a:b]
        yrs = len(m) / 12
        g1 = (np.log1p(m["spx"]).sum() + SPY_ER / 1200 * (m.index >= pd.Period("2019-01", "M")).sum()) / yrs
        gu = np.log1p(m["upro"]).sum() / yrs
        q = g1 - DAYS * np.log1p(R).mean()  # dividend yield, so daily returns compound to g_1
        Rt = R + q / DAYS
        var, r = DAYS * (Rt**2).mean(), DAYS * rd.mean()
        g3 = lambda s: DAYS * np.log1p(3 * Rt - 2 * (rd + s / DAYS) - F / 100 / DAYS).mean()
        s = brentq(lambda s: g3(s) - gu, -0.05, 0.05)
        first = first or (f"{a[:4]}–{b[2:4]}", (100 * np.sqrt(var), 100 * g1))
        print(f"{a} to {b}: sigma {100 * np.sqrt(var):.1f}%  sigma_d {100 * np.sqrt(var / DAYS):.2f}%  "
              f"g1 {100 * g1:.1f}%  mu {100 * (g1 + var / 2):.1f}%  r {100 * r:.2f}%  "
              f"UPRO {100 * gu:.1f}%  implied s {100 * s:.2f}%  "
              f"g3 closed (S) {100 * (3 * g1 - 2 * (r + S / 100) - F / 100 - 3 * var):.1f}%  "
              f"L* {(g1 + var / 2 - r - S / 100) / var:.1f}  threshold {100 * (r + S / 100 + F / 200 + 1.5 * var):.1f}%")
    r_now = fred("TB4WK")
    print(f"4-week bill, {r_now.index[-1]:%b %Y}: {r_now.iloc[-1]:.2f}%")
    return {first[0]: first[1]}, round(r_now.iloc[-1], 1)


def advantage(L, sigma_d, mu, r=0.0, s=0.0, f=0.0):
    """g_L - g_1 in %/yr for daily volatility sigma_d (%), annual mean mu (%), costs in %/yr"""
    var = DAYS * (sigma_d / 100) ** 2
    return 100 * ((L - 1) * mu / 100 - (L**2 - 1) * var / 2) - (L - 1) * (r + s) - f


def figure(L, points, r):
    sd = np.linspace(0, 2, 401)
    mu = np.linspace(-4, 20, 481)
    X, Y = np.meshgrid(sd, mu)
    D = advantage(L, X, Y, r, S, F)

    fig, ax = plt.subplots()
    norm = TwoSlopeNorm(vmin=-30, vcenter=0, vmax=30)
    fill = ax.contourf(X, Y, np.clip(D, -30, 30), levels=np.arange(-30, 31, 2.5), cmap="purple_teal", norm=norm)
    fill.set_rasterized(True)
    cb = fig.colorbar(fill, ax=ax, ticks=range(-30, 31, 10), fraction=0.04, pad=0.02, aspect=30)
    cb.set_label(f"$g_{L} - g_1$ (%/yr)")
    cb.outline.set_visible(False)
    edge = lambda sd, r=r, s=S, f=F: (L + 1) * DAYS * sd**2 / 200 + r + s + f / (L - 1)  # breakeven mu
    zero = ax.contour(X, Y, D, levels=[0], colors=INK, linewidths=1.6)
    ax.clabel(zero, fmt=lambda v: "breakeven", fontsize=9, inline_spacing=4, manual=[(0.5, edge(0.5))])
    free = ax.contour(X, Y, advantage(L, X, Y), levels=[0], colors=INK, linewidths=1, linestyles=[(0, (4, 3))])
    ax.clabel(free, fmt=lambda v: "no costs", fontsize=9, inline_spacing=4, manual=[(1.35, edge(1.35, 0, 0, 0))])

    for name, (sigma, g1) in points.items():
        p = (sigma / np.sqrt(DAYS), g1 + sigma**2 / 200)
        ax.plot(*p, "o", color="white", mec=INK, mew=1.2, ms=6.5, zorder=5)
        left = name != "2017–26"  # keep labels clear of each other and of the L label
        ax.annotate(name, p, xytext=(-7 if left else 7, 0), textcoords="offset points", fontsize=10,
                    va="center", ha="right" if left else "left", color=INK)

    ax.set_xlim(0, 2)
    ax.set_ylim(-4, 20)
    ax.set_xlabel(r"daily volatility $\sigma_d$ (%)")
    ax.set_ylabel(r"annual mean return $\mu$ (%)")
    ax.grid(False)
    top = ax.secondary_xaxis("top", functions=(lambda x: x * np.sqrt(DAYS), lambda x: x / np.sqrt(DAYS)))
    top.set_xlabel(r"annual volatility $\sigma = \sigma_d\sqrt{252}$ (%)", color=INK2)
    top.set_xticks(np.arange(0, 33, 5))
    ax.text(0.98, 0.04, f"$L = {L}$", transform=ax.transAxes, ha="right", fontsize=12, color=INK)
    save(fig, f"yolo/advantage_L{L}.svg")


if __name__ == "__main__":
    use()
    recent, r_now = upro_record()
    points = PERIODS | recent
    for L in (2, 3):
        figure(L, points, r_now)
        for name, (sigma, g1) in points.items():
            sd, mu = sigma / np.sqrt(DAYS), g1 + sigma**2 / 200
            print(f"L={L} {name}: sigma_d {sd:.2f}% mu {mu:.1f}%  excess at r={r_now}%: "
                  f"{advantage(L, sd, mu, r_now, S, F):+.1f}%  breakeven mu "
                  f"{(L + 1) * DAYS * sd**2 / 200 + r_now + S + F / (L - 1):.1f}%")
        print(f"L={L} example sigma_d 1%, mu 10%: no costs {advantage(L, 1, 10):+.1f}%, "
              f"r=0 {advantage(L, 1, 10, 0, S, F):+.1f}%, r={r_now}% {advantage(L, 1, 10, r_now, S, F):+.1f}%")
