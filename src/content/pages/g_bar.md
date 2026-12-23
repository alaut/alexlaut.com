---
title: 'The Effective Space Charge Geometry Factor'
kind: 'note'
date: 2021-10-28
description: 'Ring-averaged longitudinal space-charge geometry factor of a single particle as a function of its betatron amplitudes and momentum deviation.'
---

Longitudinal tracking codes usually apply one space-charge geometry factor $g$, often its on-axis value, to every particle. A particle's distance from the beam axis changes around the ring through betatron oscillation and dispersion, so the space-charge voltage it receives per turn depends on its transverse amplitudes and its momentum deviation. This note derives the ring-averaged geometry factor $\bar{g}$ of a single particle. It uses the notation and results of [The Space Charge Geometry Factor](/g); Laut and Lasheen [1] apply it in the tracking code BLonD for the CERN PS. SI units are used throughout.

## Space-charge voltage

Consider a synchrotron of circumference $C = 2\pi R$ and revolution angular frequency $\omega_0 = \beta c/R$. At a fixed location the bunch passes as a current $I(\tau) = \beta c\,\lambda$, where $\lambda$ is the line charge density and $\tau$ is the arrival time relative to the synchronous particle, positive toward the tail. With $z = -\beta c\tau$,

$$
\frac{\partial\lambda}{\partial z} = -\frac{1}{\beta^2c^2}\frac{dI}{d\tau}
$$

A particle at radius $r$ sees the longitudinal field $E_z = -g(r)\,(2\pi\epsilon_0\gamma^2)^{-1}\,\partial\lambda/\partial z$. If $g$ is the same at every point of the ring, the energy gain per turn per unit charge is

$$
\begin{aligned}
V(\tau) &= \oint E_z\,ds = C E_z \\
&= \frac{C\,g}{2\pi\epsilon_0\gamma^2\beta^2c^2}\,\frac{dI}{d\tau} \\
&= \frac{Z_0\,g}{\beta\gamma^2\omega_0}\,\frac{dI}{d\tau}
\end{aligned}
$$

where the last step uses $C = 2\pi\beta c/\omega_0$ and the impedance of free space $Z_0 = 1/(\epsilon_0 c) \approx 376.7\ \Omega$. Space charge accelerates the head of the bunch, where $dI/d\tau > 0$, and decelerates the tail.

A purely reactive impedance with constant $Z_\parallel/n$, where $n = \omega/\omega_0$, induces the voltage $V(\tau) = -\omega_0^{-1}\,\mathrm{Im}(Z_\parallel/n)\,dI/d\tau$ (time dependence $e^{j\omega t}$, $V = -Z_\parallel I$). Comparison identifies the space-charge impedance:

$$
\frac{Z_\parallel}{n} = -j\,\frac{Z_0}{\beta\gamma^2}\,g
$$

References that define the geometry factor through $E_z \propto g'/(4\pi\epsilon_0)$, such as [2], have $g' = 2g$; in that convention $Z_\parallel/n = -jZ_0 g'/(2\beta\gamma^2)$.

## Ring-averaged geometry factor

For a particle at radius $r \le a$ inside a uniform round beam of radius $a$ in a pipe of radius $b$,

$$
g(r) = \frac{1}{2} + \ln\frac{b}{a} - \frac{r^2}{2a^2}
$$

When the particle's radius $r(s)$ varies with the path length $s$, the voltage per turn involves $\oint g\,ds$, and $g$ in $V(\tau)$ becomes the ring average

$$
\bar{g} = \frac{1}{C}\oint g\big(r(s)\big)\,ds
$$

The evaluation below assumes the following.

1. Smooth approximation: the beta functions $\beta_x = \beta_y = \beta_0$ and the horizontal dispersion $D$ are constant around the ring, and the vertical dispersion is zero. The subscript distinguishes the beta function $\beta_0$ from the relativistic velocity factor $\beta$.
2. The pipe radius $b$ is constant; with constant optics, the beam radius $a$ is constant too.
3. The particle stays inside the beam, $r(s) \le a$, at every $s$.
4. The particle's arrival time $\tau$ and momentum deviation $\delta$ do not change during one turn, because the synchrotron period is much longer than the revolution period.

With $a$ and $b$ constant,

$$
\bar{g} = \frac{1}{2} + \ln\frac{b}{a} - \frac{\overline{r^2}}{2a^2}
$$

### Mean-square radius

The particle's transverse position is

$$
\begin{aligned}
x(s) &= \sqrt{\beta_0\epsilon_x}\cos\phi_x(s) + D\delta \\
y(s) &= \sqrt{\beta_0\epsilon_y}\cos\phi_y(s)
\end{aligned}
$$

where $\epsilon_x$ and $\epsilon_y$ are the particle's Courant-Snyder invariants (single-particle emittances), $\delta = (p - p_s)/p_s$ is its momentum deviation, and $\phi(s) = s/\beta_0 + \phi_0$ is the betatron phase. The tune is $Q = R/\beta_0$. The squared radius $r^2 = x^2 + y^2$ is

$$
\begin{aligned}
r^2 ={}& \beta_0\epsilon_x\cos^2\phi_x + \beta_0\epsilon_y\cos^2\phi_y \\
&+ D^2\delta^2 + 2D\delta\sqrt{\beta_0\epsilon_x}\cos\phi_x
\end{aligned}
$$

Over one turn the phase advances by $2\pi Q$, and the ring averages are

$$
\begin{aligned}
\overline{\cos^2\phi} &= \frac{1}{2} \\
&\quad + \frac{\sin(4\pi Q + 2\phi_0) - \sin 2\phi_0}{8\pi Q} \\
\overline{\cos\phi} &= \frac{\sin(2\pi Q + \phi_0) - \sin\phi_0}{2\pi Q}
\end{aligned}
$$

The oscillating terms are bounded by $1/(4\pi Q)$ and $1/(\pi Q)$ and vanish when averaged over many turns. For $Q \gg 1$,

$$
\boxed{\overline{r^2} = \frac{\beta_0}{2}\left(\epsilon_x + \epsilon_y\right) + D^2\delta^2}
$$

### Beam radius

A matched beam has rms sizes

$$
\begin{aligned}
\sigma_x^2 &= \beta_0\sigma_\epsilon + D^2\sigma_\delta^2 \\
\sigma_y^2 &= \beta_0\sigma_\epsilon
\end{aligned}
$$

where $\sigma_\epsilon$ is the rms (geometric) emittance, taken equal in both planes, and $\sigma_\delta$ is the rms momentum spread. A uniform elliptical beam with the same rms sizes has semi-axes $a_x = 2\sigma_x$ and $a_y = 2\sigma_y$. A round beam with the geometric-mean radius replaces it:

$$
\begin{aligned}
\bar{a} &= \sqrt{a_x a_y} = 2\sqrt{\sigma_x\sigma_y} \\
&= 2\left[\left(\beta_0\sigma_\epsilon + D^2\sigma_\delta^2\right)\beta_0\sigma_\epsilon\right]^{1/4}
\end{aligned}
$$

### Result

$$
\boxed{\bar{g} = \frac{1}{2} + \ln\frac{b}{\bar{a}} - \frac{\overline{r^2}}{2\bar{a}^2}}
$$

The factor $\bar{g}$ decreases linearly with $\epsilon_x$ and $\epsilon_y$ and quadratically with $\delta$. Particles with large betatron amplitudes or large momentum deviations therefore receive less space-charge voltage than the on-axis value $g(0) = 1/2 + \ln(b/\bar{a})$ predicts. Tracking through the CERN PS optics in [1] reproduces this dependence on $\epsilon_x$ and $\delta^2$.

In a Gaussian beam the invariants are exponentially distributed with mean $2\sigma_\epsilon$, and $\langle\delta^2\rangle = \sigma_\delta^2$, so the particle average of $\overline{r^2}$ is $\sigma_x^2 + \sigma_y^2$. For $D = 0$ the particle average of $\bar{g}$ is $1/4 + \ln(b/\bar{a})$, the cross-section average of $g$ over a uniform beam of radius $\bar{a}$.

The quadratic form holds only for $r \le a$. A particle whose orbit leaves the beam sees $g = \ln(b/r)$ there, and the quadratic form underestimates $g$, by 0.22 at $r = 1.5a$.

### Elliptical beam

The geometric-mean radius is an approximation. A uniform elliptical beam in a round pipe gives, inside the beam,

$$
\begin{aligned}
g(x,y) = \frac{1}{2} &+ \ln\frac{2b}{a_x + a_y} \\
&- \frac{x^2}{a_x(a_x+a_y)} \\
&- \frac{y^2}{a_y(a_x+a_y)}
\end{aligned}
$$

This expression is exact on axis. Off axis it omits the image-charge term $-(a_x^2 - a_y^2)(x^2 - y^2)/(8b^4)$, which is negligible for $b \gg a_x$.

<details>
<summary>Derivation</summary>

Inside a uniform elliptical beam the field is linear,

$$
\begin{aligned}
E_x &= \frac{\lambda}{\pi\epsilon_0}\,\frac{x}{a_x(a_x+a_y)} \\
E_y &= \frac{\lambda}{\pi\epsilon_0}\,\frac{y}{a_y(a_x+a_y)}
\end{aligned}
$$

which gives the $x^2$ and $y^2$ terms. On the $x$ axis outside the beam, with $\ell^2 = a_x^2 - a_y^2$,

$$
E_x = \frac{\lambda}{\pi\epsilon_0}\,\frac{1}{x + \sqrt{x^2 - \ell^2}}
$$

This field is continuous at $x = a_x$ and tends to $\lambda/(2\pi\epsilon_0 x)$ at large $x$. Integrating both parts from the axis to $X \gg a_x$ gives

$$
\frac{2\pi\epsilon_0}{\lambda}\int_0^X E_x\,dx = \frac{1}{2} + \ln\frac{2X}{a_x + a_y}
$$

up to terms of order $\ell^2/X^2$. In a round pipe the image charges make $g(0)$ equal to the cross-section average of $\ln(b/r)$ for any transverse distribution, so the free-space result applies with $X$ replaced by $b$:

$$
g(0) = \frac{1}{2} + \ln\frac{2b}{a_x + a_y}
$$

</details>

Ring averaging as above gives

$$
\begin{aligned}
\bar{g} = \frac{1}{2} &+ \ln\frac{2b}{a_x+a_y} \\
&- \frac{\overline{x^2}}{a_x(a_x+a_y)} \\
&- \frac{\overline{y^2}}{a_y(a_x+a_y)}
\end{aligned}
$$

with $\overline{x^2} = \beta_0\epsilon_x/2 + D^2\delta^2$ and $\overline{y^2} = \beta_0\epsilon_y/2$. For $a_x = a_y$ this reduces to the round-beam result. The round form with $\bar{a} = \sqrt{a_x a_y}$ overestimates the on-axis value by $\ln[(a_x + a_y)/2\sqrt{a_x a_y}]$: 0.004 at $\sigma_x/\sigma_y = 1.2$, 0.06 at 2, and 0.22 at 4. In a Gaussian beam the particle average of the two amplitude terms is $1/4$ for any aspect ratio.

## References

[1] A. Laut and A. Lasheen, “Influence of transverse motion on longitudinal space charge in the CERN PS,” in *Proc. 64th ICFA Adv. Beam Dyn. Workshop High-Intensity High-Brightness Hadron Beams (HB2021)*, Batavia, IL, USA, 2021, pp. 83–88, doi: [10.18429/JACoW-HB2021-MOP13](https://doi.org/10.18429/JACoW-HB2021-MOP13).

[2] M. Ferrario, M. Migliorati, and L. Palumbo, “Space charge effects,” CERN, Geneva, Switzerland, Rep. CERN-2014-009, pp. 331–356, 2014, doi: [10.5170/CERN-2014-009.331](https://doi.org/10.5170/CERN-2014-009.331).
