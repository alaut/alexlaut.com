---
title: 'Transverse Motion'
kind: 'sub'
date: 2021-12-02
parent: 'sylt'
---

The longitudinal space-charge field a particle sees depends on its transverse position through the geometry factor $g$. This page gives the turn-averaged geometry factor that sylt assigns to each particle. [The Effective Space Charge Geometry Factor](/g_bar) derives it in full, states its validity limits and gives the result for an elliptical beam.

## Betatron motion

For linear, uncoupled optics, the horizontal position of a particle at longitudinal position $s$ is

$$
x(s) = \sqrt{\beta_x(s)\,\epsilon_x}\,\cos\phi_x(s) + D(s)\,\delta ,
$$

where $\beta_x$ and $D$ are the horizontal beta and dispersion functions, $\epsilon_x$ is the particle's Courant-Snyder invariant, $\delta = (p - p_s)/p_s$ is its momentum deviation, and

$$
\phi_x(s) = \phi_{x0} + \int_0^s\frac{ds'}{\beta_x(s')}
$$

is its betatron phase. The vertical motion has the same form with $\beta_y$, $\epsilon_y$ and no dispersion.

## Geometry factor of a uniform beam

For a uniform round beam of radius $a$ centered in a perfectly conducting round pipe of radius $b$,

$$
g(r) = \begin{cases}\dfrac{1}{2} + \ln\dfrac{b}{a} - \dfrac{r^2}{2a^2}, & r \le a \\[1ex] \ln\dfrac{b}{r}, & r \ge a \end{cases}
$$

## Turn-averaged geometry factor

A particle completes many betatron oscillations during one synchrotron oscillation, so the longitudinal motion responds to $g$ averaged over the betatron phases. In the smooth approximation the beta functions equal a constant $\beta_0$ in both planes and $D$ is constant. With $\delta$ fixed over a turn and the betatron phases uniformly sampled (non-resonant tunes), the cross terms average to zero and

$$
\overline{r^2} = \overline{x^2} + \overline{y^2} = \frac{\beta_0}{2}\left(\epsilon_x + \epsilon_y\right) + D^2\delta^2 .
$$

The subscript on $\beta_0$ distinguishes the beta function from the relativistic factor $\beta_s$. With $\sigma_\epsilon$ the rms emittance in both planes and $\sigma_\delta$ the rms momentum spread, the rms beam sizes are $\sigma_x^2 = \beta_0\sigma_\epsilon + D^2\sigma_\delta^2$ and $\sigma_y^2 = \beta_0\sigma_\epsilon$. A uniform elliptical beam with these sizes has semi-axes $2\sigma_x$ and $2\sigma_y$; sylt replaces it with the round beam of equal area, of radius

$$
\begin{aligned}
\bar{a} &= 2\sqrt{\sigma_x\sigma_y} \\
&= 2\left[\left(\beta_0\sigma_\epsilon + D^2\sigma_\delta^2\right)\beta_0\sigma_\epsilon\right]^{1/4} .
\end{aligned}
$$

For a particle whose orbit stays inside this beam, $r \le \bar{a}$ at every turn, $g$ is quadratic in $r$ and its average is exact:

$$
\boxed{\bar{g} = \frac{1}{2} + \ln\frac{b}{\bar{a}} - \frac{\overline{r^2}}{2\bar{a}^2}}
$$

The single-particle quantities $\delta$, $\epsilon_x$ and $\epsilon_y$ enter through $\overline{r^2}$; the bunch quantities $\sigma_\epsilon$ and $\sigma_\delta$ enter through $\bar{a}$. sylt evaluates both on every turn. Where the orbit leaves the beam, the quadratic form underestimates $g$. The equal-area radius overestimates the on-axis $g$ of the elliptical beam by $\ln[(\sigma_x + \sigma_y)/(2\sqrt{\sigma_x\sigma_y})]$, which is 0.06 at $\sigma_x/\sigma_y = 2$ ([derivation](/g_bar)).
