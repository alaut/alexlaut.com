---
title: 'Daily Leverage and Dollar-Cost Averaging'
kind: 'yolo'
date: 2026-12-22
description: 'Growth of a daily-reset leveraged fund, UPRO financing costs estimated from its record, and a constant-dollar monthly simulation since 2005.'
---

Ayres and Nalebuff (*Lifecycle Investing*, Basic Books, 2010; [*J. Portfolio Manage.*, 2013](https://doi.org/10.3905/jpm.2013.39.2.073)) propose that young investors hold equities at up to 2:1 leverage and reduce it with age, which spreads market exposure more evenly over a working life. A daily-reset fund is one way to hold that leverage. UPRO targets three times the *daily* return of the S&P 500, and over longer spans its return depends on the variance of the index as well as its growth. This note derives that dependence, estimates UPRO's costs from its record, and applies the result to a fixed monthly investment, held constant in real terms, since 2005.

<div class="dca" data-csv="/assets/upro.csv">
  <div id="when">Dec 2026</div>
  <div class="k"><div><span>UPRO (3× daily)</span><b id="upro">$3,512,665</b></div><div><span>S&amp;P 500</span><b id="spx">$873,725</b></div><div><span>Paid in</span><b id="paid">$264,000</b></div></div>
  <p class="u" id="unit">Dec 2026 dollars</p>
  <canvas role="img" aria-label="Value of monthly investments in UPRO and the S&amp;P 500, 2005 to 2026"></canvas>
  <div class="c"><button id="play">Play</button><button id="real" aria-pressed="true">Constant $</button><button id="log" aria-pressed="false">Log scale</button><label>$/month <input id="C" type="number" min="1" step="100" value="1000"></label><input id="t" type="range" min="0" max="263" value="263" aria-label="Month"></div>
</div>
<script defer src="/assets/dca.js"></script>

## Growth of a daily-reset fund

Let the index follow geometric Brownian motion with drift $\mu$ and volatility $\sigma$, both annualized:

$$
\frac{dS}{S} = \mu\,dt + \sigma\,dW
$$

A fund with leverage $L$ borrows $L-1$ times its assets at the bill rate $r$ plus a spread $s$, and charges fees $f$. With the cost rate $c = (L-1)(r+s) + f$,

$$
\frac{dV}{V} = L\frac{dS}{S} - c\,dt
$$

The fund rebalances continuously; a daily reset approximates this when the daily return is small (Fig. 3).

<details>

<summary>Integrate with Itô's lemma</summary>

$$
\begin{aligned}
d\ln S &= \frac{dS}{S} - \frac{\sigma^2}{2}dt\\
d\ln V &= L\frac{dS}{S} - c\,dt - \frac{L^2\sigma^2}{2}dt
\end{aligned}
$$

Eliminating $dS/S$:

$$
\begin{aligned}
d\ln V &= L\,d\ln S - c\,dt \\
&\quad - \frac{L^2-L}{2}\sigma^2dt
\end{aligned}
$$

</details>

With $c$ and $\sigma$ constant over $[0, T]$:

$$
\boxed{\begin{aligned}
\frac{V_T}{V_0} &= \left(\frac{S_T}{S_0}\right)^{L} \\
&\quad \times \exp\left[-cT - \frac{L^2-L}{2}\sigma^2T\right]
\end{aligned}}
$$

This is the result of [Avellaneda and Zhang (2010)](https://doi.org/10.1137/090760805) with constant coefficients; with time-varying coefficients, $cT$ and $\sigma^2T$ become the integrals $\int_0^T c\,dt$ and $\int_0^T\sigma^2dt$, the latter the realized variance. The path enters only through the realized variance. At $L=3$ the variance term is $3\sigma^2$ per year.

## When leverage pays

Write $g_1 = \mu - \sigma^2/2$ for the log growth of the index. The fund grows at

$$
g_L = L g_1 - c - \frac{L^2-L}{2}\sigma^2 .
$$

It beats the index, $g_L > g_1$, when

$$
\boxed{g_1 > r + s + \frac{f}{L-1} + \frac{L\sigma^2}{2}}
$$

### Without borrowing costs

Setting $r=s=f=0$ leaves a criterion on the mean return alone, from [an earlier version of this page](https://github.com/alaut/yolo) (January 2025):

$$
\boxed{\mu \geq \frac{\sigma^2}{2}\,\frac{L^2-1}{L-1} = \frac{L+1}{2}\,\sigma^2}
$$

At $\mu = 10\%$ and daily volatility $\sigma_d = \sigma/\sqrt{252} = 1\%$ ($\sigma = 15.9\%$), round numbers near the S&P 500's history, the excess growth $g_L - g_1$ is then 9.9% per year at $L = 3$ and 6.2% at $L = 2$. The dashed curves in Figs. 1 and 2 mark this breakeven.

### UPRO's costs

UPRO obtains its leverage from index swaps and futures. Its expense ratio is about $f = 0.9\%$. The financing spread $s$ is not published, but inverting the daily-compounded model on the fund's record recovers it. From January 2017 to November 2026 the index had $\sigma = 18.4\%$ ($\sigma_d = 1.16\%$) and $g_1 = 13.6\%$, the 4-week T-bill averaged $r = 2.4\%$, and UPRO grew at 22.8% per year. The model reproduces that growth for $s = 0.92\%$. Windows starting in 2019 and 2022 give 0.96% and 1.07%. While bills were near zero, from 2010 to 2016, the same inversion gives 0.3 to 0.5%. The spread absorbs everything the model omits, including the swap spread, tracking error and cash drag. This page uses $s = 1.0\%$.

At the 4-week bill rate of November 2026, $r = 4.0\%$, the costs raise the $L = 3$ breakeven by $c/(L-1) = r + s + f/2 = 5.45$ points (Fig. 1). At $\sigma_d = 1\%$ and $\mu = 10\%$ the excess falls from 9.9% per year without costs to 7.0% at $r = 0$ and to −1.0% at $r = 4.0\%$. The 2017–26 market ($\sigma_d = 1.16\%$, $\mu = 15.3\%$) clears its breakeven of 12.2% and gives +6.2% at today's rate; the 2009–18 market gives +7.5%.

<figure>
<img src="/assets/yolo/advantage_L3.svg" alt="Map of the excess annual log growth of a 3x daily-reset fund over the index against daily volatility and annual mean return, with breakeven curves with and without UPRO's costs and three measured periods">
<figcaption>

**Fig. 1.** Excess log growth $g_3 - g_1$ of a daily-reset fund with $L = 3$ over the index, for $r = 4.0\%$, $s = 1.0\%$ and $f = 0.9\%$. The solid curve is the breakeven with these costs; the dashed curve is the breakeven for $r = s = f = 0$. Markers give the measured $\sigma_d$ and $\mu$ of three periods; their shading is the excess those markets would give at the present bill rate.

</figcaption>
</figure>

At $L=2$ the costs raise the breakeven by $r + s + f = 5.9$ points. The excess at $\sigma_d = 1\%$, $\mu = 10\%$ falls from 6.2% to 4.3% at $r = 0$ and to 0.3% at $r = 4.0\%$; the 2017–26 market gives +4.3% (Fig. 2).

<figure>
<img src="/assets/yolo/advantage_L2.svg" alt="Map of the excess annual log growth of a 2x daily-reset fund over the index against daily volatility and annual mean return">
<figcaption>

**Fig. 2.** Excess log growth $g_2 - g_1$ for $L = 2$, with the costs of Fig. 1.

</figcaption>
</figure>

### Growth-optimal leverage

Setting $dg_L/dL=0$ gives the growth-optimal leverage, the [Kelly](https://en.wikipedia.org/wiki/Kelly_criterion) fraction:

$$
\boxed{L^* = \frac{\mu-r-s}{\sigma^2}}
$$

The table evaluates the closed form from daily S&P 500 total returns and T-bill rates, with $s = 1.0\%$, $f = 0.9\%$ and $\mu = g_1 + \sigma^2/2$.

| | 2005–Jun 2009 | Jun 2009–2018 | 2005–2018 | 2017–Nov 2026 |
|---|---|---|---|---|
| $\sigma$ | 24.7% | 15.1% | 18.8% | 18.4% |
| $r$ | 3.1% | 0.3% | 1.2% | 2.4% |
| $g_1$ | −4.1% | 12.6% | 7.2% | 13.6% |
| $g_3$ | −39.7% | 27.3% | 5.8% | 22.9% |
| $L^*$ | −0.8 | 5.4 | 1.9 | 3.5 |

Over 2005 to 2018, 3× leverage fell short of the index: 5.8% against 7.2%, with a breakeven of 7.9%. $L^*$ ranges from −0.8 to 5.4 between the first two periods, so a leverage chosen from one period's statistics is not growth-optimal in the next. UPRO's own record starts three months after the March 2009 low, so it omits the first column; for the last column the fund's realized growth was 22.8%. For June 2009 to 2018, when bills were near zero, the fund's record implies $s = 0.44\%$; the spread of 1.0% overstates the costs there and understates $g_3$ by 1.1 points.

<figure>
<img src="/assets/leverage_growth.svg" alt="Annual log growth against leverage from the closed form and from daily compounding, 2005 to 2018">
<figcaption>

**Fig. 3.** Annual log growth $g_L$ against leverage $L$, 2005 to 2018: closed form (line) and daily compounding of the same daily returns (markers), with $s = 1.0\%$ and $f = 0.9\%$.

</figcaption>
</figure>

The closed form is within 0.2% per year of daily compounding up to $L=3$. The gap grows with $L$ because the continuous-time expansion drops third- and higher-order terms in the daily return.

## Fixed monthly contributions

A contribution $c_k$ at the start of month $k$ buys $c_k/P_k$ shares at price $P_k$, so after $N$ months

$$
V_N = P_N\sum_{k=0}^{N-1}\frac{c_k}{P_k} .
$$

The contribution is fixed in real terms: $c_k = C\,I_k/I_N$, with $I_k$ the consumer price index, and every balance is reported in dollars of the final month, $V_n I_N/I_n$. The investor keeps contributing through drawdowns, which is when each contribution buys the most shares. The average cost per share is then the contribution-weighted harmonic mean of the prices, so the lowest prices carry the most weight. That matters more for a fund that falls 94%.

| Final value / amount invested, Dec 2026 dollars | UPRO | S&P 500 |
|---|---|---|
| All invested January 2005 | 10.3 | 5.1 |
| Equal real monthly amounts | 13.3 | 3.3 |

For the index, investing everything first was better by a factor of 1.55. For UPRO, spreading it out did better. The 54 contributions made before July 2009 supply 31.5% of the final balance, and more than half of that comes from the nine made from October 2008 to June 2009.

The cost was holding on. In February 2009 the account held \$5,906 against \$50,000 paid in, and it did not pass the S&P 500 account for good until January 2013.

With a flat \$1,000 a month in current dollars (the **Constant \$** toggle off), the ratios are 20.0 for UPRO and 4.9 for the index, against 18.2 and 9.0 for a lump sum, and the dates above are unchanged.

## Data

- **January 2005 to June 2009 is simulated.** UPRO launched on 25 June 2009. Before that each day is $3R - 2(r+s) - f$, with $R$ the S&P 500 total return, $r$ the one-month T-bill rate, $s=1.0\%$ and $f=0.9\%$ per year.
- **July 2009 to 2013** is the same model scaled to UPRO's published calendar-year returns. Unscaled, with $s = 0.4\%$, 2010 to 2013 agree within 1.5 points a year.
- **From 2014** the months are UPRO's published total returns. December 2026 runs to about the 21st and is set by the published year-to-date return.
- **The S&P 500 series** is the index total return through 2018 and SPY's total return from 2019, which carries SPY's 0.0945% expense ratio; the cost estimate above adds it back.
- **Inflation** is the CPI-U, all items, U.S. city average, not seasonally adjusted ([FRED CPIAUCNS](https://fred.stlouisfed.org/series/CPIAUCNS)). December 2026 repeats November 2026, the last release. Prices rose by a factor of 1.76 over the period.
- **Daily data.** 2005 to 2018: S&P 500 prices and one-month T-bill returns bundled with the [arch](https://github.com/bashtage/arch) package, with dividends from Shiller's dataset. 2017 to 2026: [FRED SP500](https://fred.stlouisfed.org/series/SP500) prices and [4-week T-bill rates](https://fred.stlouisfed.org/series/DTB4WK), with the dividend yield set so the daily returns compound to the monthly total return.
- Distributions are reinvested. Taxes and trading costs are ignored.
- Monthly returns and CPI are in [upro.csv](/assets/upro.csv), from [PortfoliosLab](https://portfolioslab.com/symbol/UPRO), [Testfol.io](https://testfol.io/assets/upro), [ChartRow](https://chartrow.com/quote/spy/monthly-returns), [Shiller's dataset](https://github.com/datasets/s-and-p-500) and FRED ([yolo_data.py](https://github.com/alaut/alexlaut.com/blob/master/scripts/yolo_data.py)). Figs. 1 and 2 and the cost estimate are from [yolo_advantage.py](https://github.com/alaut/alexlaut.com/blob/master/scripts/yolo_advantage.py); Fig. 3, the table and the simulated months from [leveraged_growth.py](https://github.com/alaut/alexlaut.com/blob/master/scripts/leveraged_growth.py).

This is a backtest of one history, not investment advice.
