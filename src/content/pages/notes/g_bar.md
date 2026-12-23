---
title: 'The Effective Space Charge Geometry Factor'
kind: 'note'
date: 2021-10-28
description: 'Turn-averaged longitudinal space-charge geometry factor of a single particle as a function of its betatron invariants and momentum deviation, for round and elliptical beams.'
series: 'Beam dynamics'
order: 5
updated: 2026-12-23
---

Longitudinal tracking codes usually apply one space-charge geometry factor $g$, often its on-axis value, to every particle. A particle's distance from the beam axis changes around the ring through betatron oscillation and dispersion, so the space-charge voltage it receives per turn depends on its betatron invariants and its momentum deviation. This note derives the turn-averaged geometry factor $\bar{g}$ of a single particle in the smooth approximation, for a uniform round beam and a uniform elliptical beam in a round pipe. Laut and Lasheen [1] apply it in the tracking code BLonD for the CERN PS. Notation follows [Notation and Conventions](/notes/notation); the geometry factor is derived in [The Space Charge Geometry Factor](/notes/g) and the betatron motion in [Transverse Beam Dynamics](/notes/tbd).

## Space-charge voltage

Consider a synchrotron of circumference $C = 2\pi R$ and revolution angular frequency $\omega_s = \beta_sc/R$. At a fixed location the bunch passes as the current $\lambda(\tau) = \beta_sc\,\lambda_z$. With $z = -\beta_sc\tau$,

$$
\frac{\partial\lambda_z}{\partial z} = -\frac{1}{\beta_s^2c^2}\frac{d\lambda}{d\tau} \tag{1}
$$

A particle at radius $r$ sees the longitudinal field $E_z = -g(r)\,(2\pi\epsilon_0\gamma_s^2)^{-1}\,\partial\lambda_z/\partial z$. If $g$ is the same at every point of the ring, the energy gain per turn per unit charge is

$$
\begin{aligned}
V_{sc}(\tau) &= \oint E_z\,ds = C E_z \\
&= \frac{C\,g}{2\pi\epsilon_0\gamma_s^2\beta_s^2c^2}\,\frac{d\lambda}{d\tau} \\
&= \frac{Z_0\,g}{\beta_s\gamma_s^2\omega_s}\,\frac{d\lambda}{d\tau}
\end{aligned} \tag{2}
$$

where the last step uses $C = 2\pi\beta_sc/\omega_s$ and $Z_0 = 1/(\epsilon_0 c)$. Space charge accelerates the head of the bunch, where $d\lambda/d\tau > 0$, and decelerates the tail. Eq. (2) is the voltage induced by the space-charge impedance $Z/n = -jZ_0g/(\beta_s\gamma_s^2)$, derived in [Longitudinal Space Charge Impedance](/notes/sc).

## Turn-averaged geometry factor

For a particle at radius $r \le a$ inside a uniform round beam of radius $a$ in a pipe of radius $b$,

$$
g(r) = \frac{1}{2} + \ln\frac{b}{a} - \frac{r^2}{2a^2} \tag{3}
$$

When the particle's radius $r(s)$ varies with the path length $s$, the voltage per turn involves $\oint g\,ds$, and $g$ in (2) becomes the turn average

$$
\bar{g} = \frac{1}{C}\oint g\big(r(s)\big)\,ds \tag{4}
$$

The evaluation below assumes the following.

1. Smooth approximation: the beta functions $\beta_x = \beta_y = \beta_0$ and the horizontal dispersion $D$ are constant around the ring, and the vertical dispersion is zero. The tunes are $Q_x = Q_y = Q = R/\beta_0$.
2. The pipe radius $b$ is constant; with constant optics, the beam radius $a$ is constant too.
3. The particle stays inside the beam, $r(s) \le a$, at every $s$.
4. The particle's delay $\tau$ and momentum deviation $\delta$ do not change during one turn, because the synchrotron period is much longer than the revolution period.

With $a$ and $b$ constant,

$$
\bar{g} = \frac{1}{2} + \ln\frac{b}{a} - \frac{\overline{r^2}}{2a^2} \tag{5}
$$

### Mean-square radius

The particle's transverse position is

$$
\begin{aligned}
x(s) &= \sqrt{\beta_0\epsilon_x}\cos\psi_x(s) + D\delta \\
y(s) &= \sqrt{\beta_0\epsilon_y}\cos\psi_y(s)
\end{aligned} \tag{6}
$$

where $\epsilon_x$ and $\epsilon_y$ are the particle's Courant–Snyder invariants and $\psi(s) = s/\beta_0 + \psi_0$ is the betatron phase in either plane. The squared radius $r^2 = x^2 + y^2$ is

$$
\begin{aligned}
r^2 ={}& \beta_0\epsilon_x\cos^2\psi_x + \beta_0\epsilon_y\cos^2\psi_y \\
&+ D^2\delta^2 + 2D\delta\sqrt{\beta_0\epsilon_x}\cos\psi_x
\end{aligned} \tag{7}
$$

Over one turn the phase advances by $2\pi Q$, and the turn averages are

$$
\begin{aligned}
\overline{\cos^2\psi} &= \frac{1}{2} \\
&\quad + \frac{\sin(4\pi Q + 2\psi_0) - \sin 2\psi_0}{8\pi Q} \\
\overline{\cos\psi} &= \frac{\sin(2\pi Q + \psi_0) - \sin\psi_0}{2\pi Q}
\end{aligned} \tag{8}
$$

The oscillating terms are bounded by $1/(4\pi Q)$ and $1/(\pi Q)$ and vanish when averaged over many turns. For $Q \gg 1$,

$$
\boxed{\overline{r^2} = \frac{\beta_0}{2}\left(\epsilon_x + \epsilon_y\right) + D^2\delta^2} \tag{9}
$$

### Beam radius

A matched beam has rms sizes

$$
\begin{aligned}
\sigma_x^2 &= \beta_0\epsilon_{rms} + D^2\sigma_\delta^2 \\
\sigma_y^2 &= \beta_0\epsilon_{rms}
\end{aligned} \tag{10}
$$

where $\epsilon_{rms}$ is the rms emittance, taken equal in both planes, and $\sigma_\delta$ is the rms momentum spread. A uniform elliptical beam with the same rms sizes has semi-axes $a_x = 2\sigma_x$ and $a_y = 2\sigma_y$. The round beam of equal area replaces it; its radius is the geometric mean of the semi-axes,

$$
\begin{aligned}
\bar{a} &= \sqrt{a_x a_y} = 2\sqrt{\sigma_x\sigma_y} \\
&= 2\left[\left(\beta_0\epsilon_{rms} + D^2\sigma_\delta^2\right)\beta_0\epsilon_{rms}\right]^{1/4}
\end{aligned} \tag{11}
$$

### Result

$$
\boxed{\bar{g} = \frac{1}{2} + \ln\frac{b}{\bar{a}} - \frac{\overline{r^2}}{2\bar{a}^2}} \tag{12}
$$

The single-particle quantities $\epsilon_x$, $\epsilon_y$ and $\delta$ enter through $\overline{r^2}$; the bunch quantities $\epsilon_{rms}$ and $\sigma_\delta$ enter through $\bar{a}$. The factor $\bar{g}$ decreases linearly with $\epsilon_x$ and $\epsilon_y$ and quadratically with $\delta$. Particles with large betatron amplitudes or large momentum deviations therefore receive less space-charge voltage than the on-axis value $g(0) = 1/2 + \ln(b/\bar{a})$ predicts. Tracking through the CERN PS optics in [1] reproduces this dependence on $\epsilon_x$ and $\delta^2$.

In a Gaussian beam the invariants are exponentially distributed with mean $2\epsilon_{rms}$, and $\langle\delta^2\rangle = \sigma_\delta^2$, so $\langle\overline{r^2}\rangle = \sigma_x^2 + \sigma_y^2$. For $D = 0$, $\langle\bar{g}\rangle = 1/4 + \ln(b/\bar{a})$, equal to $\langle g\rangle$ over a uniform beam of radius $\bar{a}$.

The quadratic form holds only for $r \le a$. A particle whose orbit leaves the beam sees $g = \ln(b/r)$ there, and the quadratic form underestimates $g$, by 0.22 at $r = 1.5a$.

## Elliptical beam

The equal-area radius (11) is an approximation. A uniform elliptical beam with semi-axes $a_x \ge a_y$ in a round pipe gives, inside the beam,

$$
\begin{aligned}
g(x,y) = \frac{1}{2} &+ \ln\frac{2b}{a_x + a_y} \\
&- \frac{x^2}{a_x(a_x+a_y)} \\
&- \frac{y^2}{a_y(a_x+a_y)}
\end{aligned} \tag{13}
$$

This expression is exact on axis. Off axis it omits the image-charge term $-(a_x^2 - a_y^2)(x^2 - y^2)/(8b^4)$ and higher multipoles, which are negligible for $b \gg a_x$.

<details>
<summary>Derivation</summary>

Inside a uniform elliptical beam the field is linear,

$$
\begin{aligned}
E_x &= \frac{\lambda_z}{\pi\epsilon_0}\,\frac{x}{a_x(a_x+a_y)} \\
E_y &= \frac{\lambda_z}{\pi\epsilon_0}\,\frac{y}{a_y(a_x+a_y)}
\end{aligned} \tag{14}
$$

which gives the $x^2$ and $y^2$ terms. On the $x$ axis outside the beam, with $\ell^2 = a_x^2 - a_y^2$,

$$
E_x = \frac{\lambda_z}{\pi\epsilon_0}\,\frac{1}{x + \sqrt{x^2 - \ell^2}} \tag{15}
$$

This field is continuous at $x = a_x$ and tends to $\lambda_z/(2\pi\epsilon_0 x)$ at large $x$. Integrating both parts from the axis to $X \gg a_x$ gives

$$
\frac{2\pi\epsilon_0}{\lambda_z}\int_0^X E_x\,dx = \frac{1}{2} + \ln\frac{2X}{a_x + a_y} \tag{16}
$$

up to terms of order $\ell^2/X^2$. In a round pipe the image charges make $g(0) = \langle\ln(b/r)\rangle$ for any transverse distribution, so the free-space result applies with $X$ replaced by $b$:

$$
g(0) = \frac{1}{2} + \ln\frac{2b}{a_x + a_y} \tag{17}
$$

</details>

Turn averaging as above gives

$$
\begin{aligned}
\bar{g} = \frac{1}{2} &+ \ln\frac{2b}{a_x+a_y} \\
&- \frac{\overline{x^2}}{a_x(a_x+a_y)} \\
&- \frac{\overline{y^2}}{a_y(a_x+a_y)}
\end{aligned} \tag{18}
$$

with $\overline{x^2} = \beta_0\epsilon_x/2 + D^2\delta^2$ and $\overline{y^2} = \beta_0\epsilon_y/2$. For $a_x = a_y$, (18) reduces to (12). With $a_x = 2\sigma_x$ and $a_y = 2\sigma_y$, the equal-area radius (11) overestimates the on-axis $g$ of the elliptical beam by $\ln[(\sigma_x + \sigma_y)/(2\sqrt{\sigma_x\sigma_y})]$: 0.004 at $\sigma_x/\sigma_y = 1.2$, 0.06 at 2, and 0.22 at 4. In a Gaussian beam $\langle\overline{x^2}\rangle = \sigma_x^2$ and $\langle\overline{y^2}\rangle = \sigma_y^2$, so the bunch average of the two amplitude terms in (18) is $1/4$ for any aspect ratio.

## References

1. A. J. Laut and A. Lasheen, "Influence of transverse motion on longitudinal space charge in the CERN PS," in *Proc. 64th ICFA Adv. Beam Dyn. Workshop High-Intensity High-Brightness Hadron Beams (HB2021)*, Batavia, IL, USA, 2021, pp. 83–88, doi: [10.18429/JACoW-HB2021-MOP13](https://doi.org/10.18429/JACoW-HB2021-MOP13).
