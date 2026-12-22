---
title: 'Daily Leverage and Dollar-Cost Averaging'
kind: 'yolo'
date: 2026-12-22
description: 'Growth of a daily-reset leveraged fund, with a monthly UPRO simulation since 2005.'
---

UPRO targets three times the *daily* return of the S&P 500. Over longer spans its return depends on the index's variance as well as its growth. This note derives that dependence, then applies it to a fixed monthly investment since 2005.

<div class="dca" data-csv="/assets/upro.csv">
  <div id="when">Dec 2026</div>
  <div class="k"><div><span>UPRO (3× daily)</span><b id="upro">$5,313,576</b></div><div><span>S&amp;P 500</span><b id="spx">$1,281,804</b></div><div><span>Paid in</span><b id="paid">$264,000</b></div></div>
  <canvas role="img" aria-label="Value of monthly investments in UPRO and the S&amp;P 500, 2005 to 2026"></canvas>
  <div class="c"><button id="play">Play</button><button id="log" aria-pressed="false">Log scale</button><label>$/month <input id="C" type="number" min="1" step="100" value="1000"></label><input id="t" type="range" min="0" max="263" value="263" aria-label="Month"></div>
</div>
<script defer src="/assets/dca.js"></script>

## Growth of a daily-reset fund

Let the index follow geometric Brownian motion:

$$
\frac{dS}{S} = \mu\,dt + \sigma\,dW
$$

A fund with leverage $L$ borrows $L-1$ times its assets at the bill rate $r$ plus a spread $s$, and charges fees $f$:

$$
\frac{dV}{V} = L\frac{dS}{S} - (L-1)(r+s)\,dt - f\,dt
$$

<details>

<summary>Integrate with Itô's lemma</summary>

$$
\begin{aligned}
d\ln S &= \frac{dS}{S} - \frac{\sigma^2}{2}dt\\
d\ln V &= L\frac{dS}{S} - (L-1)(r+s)\,dt - f\,dt - \frac{L^2\sigma^2}{2}dt
\end{aligned}
$$

Eliminating $dS/S$:

$$
d\ln V = L\,d\ln S - (L-1)(r+s)\,dt - f\,dt - \frac{L^2-L}{2}\sigma^2dt
$$

</details>

$$
\boxed{\frac{V_T}{V_0} = \left(\frac{S_T}{S_0}\right)^L \exp\left[-(L-1)(r+s)T - fT - \frac{L^2-L}{2}\sigma^2T\right]}
$$

This is the result of [Avellaneda and Zhang (2010)](https://doi.org/10.1137/090760805) with constant coefficients. The path enters only through the realized variance $\sigma^2T$. At $L=3$ the variance term is $3\sigma^2$ per year.

## When leverage pays

Write $g_1 = \mu - \sigma^2/2$ for the log growth of the index. The fund grows at:

$$
g_L = L g_1 - (L-1)(r+s) - f - \frac{L^2-L}{2}\sigma^2
$$

It beats the index when:

$$
\boxed{g_1 > r + s + \frac{f}{L-1} + \frac{L\sigma^2}{2}}
$$

### Without borrowing costs

Dropping financing and fees ($r=s=f=0$) leaves a criterion on the mean return alone, from [an earlier version of this page](https://github.com/alaut/yolo) (January 2025):

$$
\boxed{\mu \geq \frac{\sigma^2}{2}\frac{L^2-1}{L-1}}
$$

At a 10% annual mean and 1% daily volatility, roughly the S&P 500, $L=3$ still adds about 10% per year over the unlevered fund:

![Advantage of 3x leverage against daily volatility and annual mean](/assets/yolo/3.png)

Lowering the leverage to $L=2$ extends the breakeven to more volatile assets, but the advantage for the S&P 500 drops to about 6% per year:

![Advantage of 2x leverage against daily volatility and annual mean](/assets/yolo/2.png)

### Growth-optimal leverage

Setting $dg_L/dL=0$ gives the growth-optimal leverage, the [Kelly](https://en.wikipedia.org/wiki/Kelly_criterion) fraction:

$$
\boxed{L^* = \frac{\mu-r-s}{\sigma^2}}
$$

| | 2005 to June 2009 | June 2009 to 2018 | 2005 to 2018 |
|---|---|---|---|
| $\sigma$ | 24.7% | 15.1% | 18.8% |
| $g_1$ | −4.1% | 12.6% | 7.2% |
| $g_3$ | −38.5% | 28.4% | 7.0% |
| $L^*$ | −0.7 | 5.7 | 2.1 |

Over 2005 to 2018, 3× leverage fell just short of the index: the threshold was 7.3% against a realized 7.2%. UPRO's own record starts three months after the March 2009 low, so it omits the first column.

![Log growth against leverage, closed form and daily compounding](/assets/leverage_growth.svg)

The closed form is within 0.2% per year of daily compounding up to $L=3$. The gap grows with $L$ because the expansion drops third-order terms in the daily return.

## Fixed monthly contributions

A contribution $C$ at the start of each month buys $C/P_k$ shares at price $P_k$, so:

$$
V_N = C\,P_N\sum_{k=0}^{N-1}\frac{1}{P_k}
$$

The average cost is the harmonic mean of the prices, so the lowest prices carry the most weight. That matters more for a fund that falls 94%.

| Final value / amount invested | UPRO | S&P 500 |
|---|---|---|
| All invested January 2005 | 19.2 | 9.0 |
| Equal monthly amounts | 20.1 | 4.9 |

For the index, investing everything first was better by almost a factor of two. For UPRO, spreading it out did slightly better. The 54 contributions made before July 2009 supply 34% of the final balance, and more than half of that comes from the nine made from October 2008 to June 2009.

The cost was holding on. In February 2009 the account held \$6,169 against \$50,000 paid in, and it did not pass the S&P 500 account for good until January 2013.

## Data

- **January 2005 to June 2009 is simulated.** UPRO launched in June 2009. Before that the series is $3R - 2(r+s) - f$ daily, with $s=0.4\%$ and $f=0.92\%$ per year.
- **July 2009 to 2013** is the same model scaled to UPRO's published calendar-year returns. Unscaled, 2010 to 2013 agree within about 1.6 points a year.
- **From 2014** the months are UPRO's published total returns. December 2026 runs to about the 21st and is set by the published year-to-date return.
- Distributions are reinvested. Taxes, trading costs and inflation are ignored.
- Monthly returns are in [upro.csv](/assets/upro.csv), from [PortfoliosLab](https://portfolioslab.com/symbol/UPRO), [Testfol.io](https://testfol.io/assets/upro), [ChartRow](https://chartrow.com/quote/spy/monthly-returns), and [Shiller's dataset](https://github.com/datasets/s-and-p-500). The figure is from [leveraged_growth.py](https://github.com/alaut/alexlaut.com/blob/master/scripts/leveraged_growth.py).

This is a backtest of one history, not investment advice.
