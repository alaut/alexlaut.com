---
title: 'Binomial Distribution'
kind: 'note'
date: 2021-11-26
description: 'A family of densities with finite support that spans the uniform and Gaussian profiles: normalization, moments, derivative, and Gaussian limit.'
series: 'Mathematics'
order: 1
updated: 2026-12-23
---

This note defines the binomial distribution and derives its normalization, moments, derivative, and Gaussian limit.

The normal distribution with mean $\mu$ and standard deviation $\sigma$ is

$$
f_G(x) = \frac{1}{\sqrt{2\pi}\,\sigma}\,e^{-(x-\mu)^2/(2\sigma^2)}. \tag{1}
$$

Its support is unbounded. The limit

$$
e^z = \lim_{m\to\infty}\left(1+\frac{z}{m}\right)^m \tag{2}
$$

suggests a family of densities with finite support that contains the uniform $(m = 0)$ and parabolic $(m = 1)$ profiles and approaches the Gaussian as $m \to \infty$. In accelerator physics this family is called the binomial distribution.

## Definition

For centre $\mu$, full width $L$, and exponent $m > -1$, let $u = 2(x-\mu)/L$. The binomial density is

$$
f(x; m) = C\,(1-u^2)^m \tag{3}
$$

for $|u| \le 1$ and zero for $|u| > 1$, where

$$
C = \frac{2\,\Gamma(m+3/2)}{\sqrt{\pi}\,L\,\Gamma(m+1)}. \tag{4}
$$

The constant (4) follows from $dx = (L/2)\,du$, the substitution $v = u^2$, and the beta-function integral [1, §5.12]:

$$
\begin{aligned}
&\int_{-1}^{1}(1-u^2)^m\,du\\
&\quad = B\left(\tfrac{1}{2}, m+1\right)\\
&\quad = \frac{\sqrt{\pi}\,\Gamma(m+1)}{\Gamma(m+3/2)},
\end{aligned} \tag{5}
$$

which converges for $m > -1$. Equivalently, $(x-\mu)/L + 1/2$ follows the symmetric beta distribution $\mathrm{Beta}(m+1, m+1)$ [2].

Special cases include the uniform density $(m = 0)$, the semicircle $(m = 1/2)$, and the parabola $(m = 1)$. For $-1 < m < 0$ the density diverges at the edges but remains integrable. A uniform density inside a $d$-dimensional ellipsoid has a binomial marginal along any direction, with $m = (d-1)/2$. A uniformly filled ellipse thus projects to $m = 1/2$, a uniformly filled ellipsoid to $m = 1$, and a uniform density inside a hyperellipsoid in four-dimensional transverse phase space (the waterbag distribution) to $m = 3/2$.

## Moments

Odd central moments vanish. The second moment of $u$ is

$$
\begin{aligned}
\langle u^2\rangle &= \frac{B\left(\tfrac{3}{2}, m+1\right)}{B\left(\tfrac{1}{2}, m+1\right)}\\
&= \frac{1}{2m+3},
\end{aligned} \tag{6}
$$

so the variance and the full width are related by

$$
\begin{gathered}
\sigma^2 = \frac{L^2}{4(2m+3)},\\
L = 2\sigma\sqrt{2m+3}.
\end{gathered} \tag{7}
$$

The uniform density thus has $L = 2\sqrt{3}\,\sigma$ and the parabolic density $L = 2\sqrt{5}\,\sigma$. The excess kurtosis is $-6/(2m+5)$: negative for every finite $m$ and zero in the Gaussian limit. For $m > 0$ the full width at half maximum is

$$
\mathrm{FWHM} = L\sqrt{1-2^{-1/m}}, \tag{8}
$$

which tends to the Gaussian value $2\sqrt{2\ln 2}\,\sigma$ as $m \to \infty$.

## Gaussian limit

At fixed $\sigma$, substituting (7) into (3) gives

$$
(1-u^2)^m = \left(1+\frac{z_m}{m}\right)^m, \tag{9}
$$

where

$$
z_m = -\frac{m}{2m+3}\,\frac{(x-\mu)^2}{\sigma^2}. \tag{10}
$$

As $m \to \infty$, $z_m \to z = -(x-\mu)^2/(2\sigma^2)$, and $(1+z_m/m)^m \to e^z$ by (2) because $z_m$ converges. The ratio $\Gamma(m+3/2)/\Gamma(m+1) \sim \sqrt{m}$ for large $m$ [1, §5.11], so (4) gives $C \to 1/(\sqrt{2\pi}\,\sigma)$. Hence $f(x; m) \to f_G(x)$ pointwise as $m \to \infty$ at fixed $\sigma$ (Fig. 1a). For finite $m$ the density vanishes for $|x-\mu| > \sigma\sqrt{2m+3}$; the binomial distribution truncates the Gaussian tails.

<figure>
<img src="/assets/dist_binomial.svg" alt="Two panels: binomial densities and their derivatives versus x in units of sigma for m equal to 0, 1, 2 and 5, approaching the dashed Gaussian">
<figcaption>

**Fig. 1.** (a) Binomial density $\sigma f$ and (b) its derivative $\sigma^2 f'$ versus $(x-\mu)/\sigma$ at fixed $\sigma$, for $m = 0$, $1$, $2$, and $5$. Dashed: Gaussian ($m \to \infty$). Dotted lines in (a) mark the edges of the uniform density, $x - \mu = \pm\sqrt{3}\,\sigma$.

</figcaption>
</figure>

## Derivative

For $|u| < 1$,

$$
f' = -\frac{4mC}{L}\,u\,(1-u^2)^{m-1}. \tag{11}
$$

Substituting (4) and $u$ into (11) gives the explicit form $f' = -16m(x-\mu)\,\Gamma(m+3/2)\,(1-u^2)^{m-1}/[\sqrt{\pi}\,L^3\,\Gamma(m+1)]$. At the edges $|u| \to 1$, $f'$ tends to zero for $m > 1$, tends to $\mp 4C/L$ as $u \to \pm 1$ for $m = 1$, and diverges for $-1 < m < 1$, $m \ne 0$. For $m = 0$, $f'$ vanishes inside the support and $f$ steps to zero at the edges (Fig. 1b).

## References

1. F. W. J. Olver *et al.*, Eds., *NIST Digital Library of Mathematical Functions*, ch. 5. [Online]. Available: [https://dlmf.nist.gov/5](https://dlmf.nist.gov/5)
2. N. L. Johnson, S. Kotz, and N. Balakrishnan, *Continuous Univariate Distributions*, vol. 2, 2nd ed. New York, NY, USA: Wiley, 1995, ch. 25.
