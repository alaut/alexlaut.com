---
title: 'The Space Charge Geometry Factor'
kind: 'note'
date: 2021-11-26
description: 'Longitudinal space-charge field of a round beam in a perfectly conducting pipe, and its geometry factor for uniform, parabolic and Gaussian transverse profiles.'
series: 'Beam dynamics'
order: 4
updated: 2026-12-23
---

A bunch whose line charge density varies along its length produces a longitudinal electric field $E_z$ that acts on its own particles. This note derives $E_z$ for a rigid, round beam in a round, perfectly conducting pipe in the long-beam limit, expresses it through the geometry factor $g(r)$, and evaluates $g$ for uniform, parabolic and Gaussian transverse profiles. The average of $g$ over one particle's betatron motion is treated in [The Effective Space Charge Geometry Factor](/notes/g_bar). Notation follows [Notation and Conventions](/notes/notation).

## Model

The derivation rests on four assumptions.

1. The beam pipe is straight, round, perfectly conducting, and of radius $b$.
2. The beam moves along the pipe axis with velocity $v = \beta_sc$, and $\gamma_s = (1-\beta_s^2)^{-1/2}$.
3. The beam is rigid and azimuthally symmetric. Its charge density is $\lambda_z(z - vt)\,\rho_\perp(r)$, where $\lambda_z$ is the line charge density and $\rho_\perp$ is the transverse profile, normalized so that $2\pi\int_0^b \rho_\perp(r)\,r\,dr = 1$. Particles have no transverse velocity, so the current density is purely longitudinal.
4. Long-beam approximation: $\lambda_z$ changes little over a distance $b/\gamma_s$. Only the transverse fields use it.

Fig. 1 shows the geometry and the integration surfaces used below.

<figure>
<img src="/assets/g_geometry.svg" alt="Half-plane section of a round beam in a conducting pipe, with a cylindrical Gaussian surface of radius r and a rectangular loop extending from radius r to the pipe wall">
<figcaption>

**Fig. 1.** Half-plane section ($r \ge 0$) of the axisymmetric geometry. The beam (copper, radius $a$; shading proportional to $\lambda_z(z)$) moves in $+z$ inside a perfectly conducting pipe of radius $b$. The dashed cylinder $S$ of radius $r$ gives $E_r$ by Gauss's law. The loop $C$, traversed in the direction of the arrows, gives $E_z$ by Faraday's law; its normal and $B_\theta$ point out of the page.

</figcaption>
</figure>

## Transverse fields

Gauss's law over the cylinder $S$ of radius $r$ and length $\Delta z$ reads

$$
\oint_S \vec{E}\cdot d\vec{A} = \frac{Q_\text{enc}}{\epsilon_0} \tag{1}
$$

The enclosed charge is $Q_\text{enc} = f(r)\,\lambda_z(z)\,\Delta z$, where

$$
f(r) = 2\pi\int_0^r \rho_\perp(r')\,r'\,dr' \tag{2}
$$

is the fraction of the line charge inside radius $r$; $f(0) = 0$, and $f = 1$ outside the beam. The side of $S$ contributes $2\pi r\,\Delta z\,E_r$ to the flux. The end faces contribute $\Delta z\int_0^r (\partial E_z/\partial z)\,2\pi r'\,dr'$, which is smaller by a factor of order $(b/\gamma_s\ell)^2$, where $\ell$ is the length over which $\lambda_z$ changes; the long-beam approximation neglects it. Hence

$$
E_r(r, z) = \frac{\lambda_z(z)}{2\pi\epsilon_0}\,\frac{f(r)}{r} \tag{3}
$$

A circle of radius $r$ encloses the current $\beta_sc\,f(r)\lambda_z(z)$. Ampère's law, with the displacement current neglected under the same approximation, gives

$$
\begin{aligned}
B_\theta(r, z) &= \frac{\mu_0\,\beta_sc\,f(r)\lambda_z(z)}{2\pi r} \\
&= \frac{\beta_s}{c}\,E_r(r, z)
\end{aligned} \tag{4}
$$

where $\mu_0\epsilon_0 = 1/c^2$. The relation $B_\theta = \beta_sE_r/c$ holds exactly for a rigid beam: in the beam rest frame the field of the beam and of the wall charges is electrostatic, and the Lorentz transformation to the laboratory frame gives $\vec{B} = \vec{v}\times\vec{E}/c^2$.

## Longitudinal field

Faraday's law over the rectangular loop $C$ with corners $(r, z)$, $(r, z+\Delta z)$, $(b, z+\Delta z)$ and $(b, z)$ reads

$$
\oint_C \vec{E}\cdot d\vec{l} = -\frac{\partial}{\partial t}\int_{A_C}\vec{B}\cdot d\vec{A} \tag{5}
$$

Traversed as in Fig. 1, the loop has normal $\hat{\theta}$, so the flux through it is $\Delta z\int_r^b B_\theta\,dr'$. The two radial sides combine through $E_r(r', z+\Delta z) - E_r(r', z) = \Delta z\,\partial E_r/\partial z$. To first order in $\Delta z$,

$$
\begin{aligned}
\oint_C \vec{E}\cdot d\vec{l} ={}& \left[E_z(r,z) - E_z(b,z)\right]\Delta z \\
&+ \Delta z\int_r^b \frac{\partial E_r}{\partial z}\,dr'
\end{aligned} \tag{6}
$$

Dividing by $\Delta z$,

$$
\begin{aligned}
&E_z(r,z) - E_z(b,z) \\
&\quad = -\int_r^b \left[\frac{\partial E_r}{\partial z} + \frac{\partial B_\theta}{\partial t}\right]dr'
\end{aligned} \tag{7}
$$

For a rigid beam every field depends on $z$ and $t$ only through $z - vt$, so $\partial/\partial t = -v\,\partial/\partial z$. With $B_\theta = \beta_sE_r/c$ the integrand becomes

$$
\frac{\partial E_r}{\partial z} - \beta_s^2\frac{\partial E_r}{\partial z} = \frac{1}{\gamma_s^2}\frac{\partial E_r}{\partial z} \tag{8}
$$

The perfectly conducting wall sets the tangential field to zero, $E_z(b, z) = 0$. Therefore

$$
\boxed{E_z(r,z) = -\frac{1}{\gamma_s^2}\frac{\partial}{\partial z}\int_r^b E_r(r',z)\,dr'} \tag{9}
$$

This step uses no long-beam approximation; it agrees exactly with the Lorentz transformation of the rest-frame electrostatic field. The magnetic term cancels a fraction $\beta_s^2$ of the electric term. A wall of finite conductivity gives $E_z(b,z) \neq 0$ and adds a resistive-wall field, which this note does not treat. Ferrario *et al.* [1, App. B] use the same construction.

## Geometry factor

Substituting (3) into (9) gives

$$
\boxed{E_z(r,z) = -\frac{g(r)}{2\pi\epsilon_0\gamma_s^2}\,\frac{\partial\lambda_z}{\partial z}} \tag{10}
$$

with the geometry factor

$$
\boxed{g(r) = \int_r^b \frac{f(r')}{r'}\,dr'} \tag{11}
$$

The geometry factor is dimensionless and depends only on the transverse profile and the pipe radius. It has the following properties.

- Outside the beam $f = 1$, so $g(r) = \ln(b/r)$ for every profile.
- On axis, integration by parts with $f(b) = 1$, $f(r)\ln r \to 0$ as $r \to 0$, and $df/dr = 2\pi r\rho_\perp$ gives the cross-section average of $\ln(b/r)$:

  $$
  \begin{aligned}
  g(0) &= \left\langle\ln\frac{b}{r}\right\rangle \\
  &= 2\pi\int_0^b \rho_\perp(r)\,\ln\frac{b}{r}\,r\,dr
  \end{aligned} \tag{12}
  $$

- For $\lambda_z > 0$, $E_z > 0$ where $\partial\lambda_z/\partial z < 0$: the field accelerates the head of the bunch and decelerates the tail.
- References that write $4\pi\epsilon_0$ in place of $2\pi\epsilon_0$, including [1], use $g_0 = 2g$; for the uniform beam below, $g_0(r) = 1 + 2\ln(b/a) - r^2/a^2$.

The long-beam approximation requires $\gamma_s\ell \gg b$. For a Gaussian bunch of rms length $\sigma_z$ and a uniform beam with $a = b/4$, a numerical solution of the full field equations in the pipe gives an on-axis field at $z = \sigma_z$ that is 1% smaller than (10) at $\gamma_s\sigma_z = 5b$, and 5% smaller at $\gamma_s\sigma_z = 2b$.

## Transverse profiles

### Uniform beam

$$
\begin{aligned}
\rho_\perp(r) &= \frac{1}{\pi a^2} \\
f(r) &= \frac{r^2}{a^2}
\end{aligned}
\qquad (r \le a) \tag{13}
$$

Outside the beam, $\rho_\perp = 0$ and $f = 1$. The radial field rises linearly inside the beam, $E_r = \lambda_z r/(2\pi\epsilon_0 a^2)$, and falls as $1/r$ outside.

<details>
<summary>Integration</summary>

For $r \le a$, split the integral at $a$:

$$
\begin{aligned}
g(r) &= \int_r^a \frac{r'}{a^2}\,dr' + \int_a^b\frac{dr'}{r'} \\
&= \frac{a^2 - r^2}{2a^2} + \ln\frac{b}{a}
\end{aligned} \tag{14}
$$

</details>

$$
\boxed{g(r) = \frac{1}{2} - \frac{r^2}{2a^2} + \ln\frac{b}{a}} \tag{15}
$$

for $r \le a$, and $g(r) = \ln(b/r)$ for $a < r \le b$. On axis, $g(0) = 1/2 + \ln(b/a)$. Averaged over the beam cross section, where $\langle r^2\rangle = a^2/2$, the factor is $\langle g\rangle = 1/4 + \ln(b/a)$.

### Parabolic beam

$$
\rho_\perp(r) = \frac{2}{\pi a^2}\left(1 - \frac{r^2}{a^2}\right) \qquad (r \le a) \tag{16}
$$

<details>
<summary>Integration</summary>

For $r \le a$,

$$
\begin{aligned}
f(r) &= \frac{4}{a^2}\int_0^r \left(r' - \frac{r'^3}{a^2}\right)dr' \\
&= \frac{2r^2}{a^2} - \frac{r^4}{a^4}
\end{aligned} \tag{17}
$$

and

$$
\begin{aligned}
g(r) &= \ln\frac{b}{a} \\
&\quad + \int_r^a \left(\frac{2r'}{a^2} - \frac{r'^3}{a^4}\right)dr' \\
&= \ln\frac{b}{a} + \frac{a^2 - r^2}{a^2} - \frac{a^4 - r^4}{4a^4}
\end{aligned} \tag{18}
$$

</details>

$$
\boxed{g(r) = \frac{3}{4} - \frac{r^2}{a^2} + \frac{r^4}{4a^4} + \ln\frac{b}{a}} \tag{19}
$$

for $r \le a$, and $g(r) = \ln(b/r)$ for $a < r \le b$. On axis, $g(0) = 3/4 + \ln(b/a)$.

### Gaussian beam

$$
\rho_\perp(r) = \frac{1}{2\pi\sigma_r^2}\exp\left(-\frac{r^2}{2\sigma_r^2}\right) \tag{20}
$$

where $\sigma_r$ is the rms beam size in each transverse plane. The profile extends beyond the wall; the fraction of charge outside it, $\exp[-b^2/(2\sigma_r^2)]$, is assumed negligible ($b \gtrsim 4\sigma_r$). Then

$$
f(r) = 1 - \exp\left(-\frac{r^2}{2\sigma_r^2}\right) \tag{21}
$$

<details>
<summary>Integration</summary>

$$
g(r) = \ln\frac{b}{r} - \int_r^b e^{-r'^2/2\sigma_r^2}\,\frac{dr'}{r'} \tag{22}
$$

The substitution $u = r'^2/(2\sigma_r^2)$, $dr'/r' = du/(2u)$, turns the remaining integral into

$$
\begin{aligned}
&\frac{1}{2}\int_{u_r}^{u_b}\frac{e^{-u}}{u}\,du \\
&= \frac{1}{2}\left[E_1(u_r) - E_1(u_b)\right]
\end{aligned} \tag{23}
$$

with $u_r = r^2/(2\sigma_r^2)$, $u_b = b^2/(2\sigma_r^2)$, and the exponential integral

$$
E_1(x) = \int_x^\infty \frac{e^{-t}}{t}\,dt \tag{24}
$$

which equals $-\mathrm{Ei}(-x)$ and the upper incomplete gamma function $\Gamma(0, x)$.

</details>

$$
\boxed{\begin{aligned}
g(r) = \ln\frac{b}{r} &- \frac{1}{2}E_1\!\left(\frac{r^2}{2\sigma_r^2}\right) \\
&+ \frac{1}{2}E_1\!\left(\frac{b^2}{2\sigma_r^2}\right)
\end{aligned}} \tag{25}
$$

The series $E_1(x) = -\gamma_\text{E} - \ln x + x + O(x^2)$ [2, Eq. (6.6.2)], with Euler's constant $\gamma_\text{E} \approx 0.5772$, cancels the logarithmic singularity as $r \to 0$:

$$
\begin{aligned}
g(0) &= \frac{1}{2}\left[\ln\frac{b^2}{2\sigma_r^2} + \gamma_\text{E} + E_1\!\left(\frac{b^2}{2\sigma_r^2}\right)\right] \\
&\approx \ln\frac{b}{\sigma_r} + \frac{\gamma_\text{E} - \ln 2}{2}
\end{aligned} \tag{26}
$$

The approximation drops $E_1\big(b^2/(2\sigma_r^2)\big)/2$, which is $1.0\times10^{-3}$ at $b = 3\sigma_r$ and decreases rapidly with $b$. For the same reason, $g(r)$ differs from $\ln(b/r)$ by at most $1.0\times10^{-3}$ for $r \ge 3\sigma_r$.

## Comparison

| Profile | $\rho_\perp(r)$ | $\sigma_x$ | $g(0)$ |
| :-- | :-: | :-: | :-: |
| Uniform | $\frac{1}{\pi a^2}$ | $\frac{a}{2}$ | $\ln\frac{b}{a} + \frac{1}{2}$ |
| Parabolic | $\frac{2}{\pi a^2}\left(1 - \frac{r^2}{a^2}\right)$ | $\frac{a}{\sqrt{6}}$ | $\ln\frac{b}{a} + \frac{3}{4}$ |
| Gaussian | $\frac{1}{2\pi\sigma_r^2}e^{-r^2/2\sigma_r^2}$ | $\sigma_r$ | $\ln\frac{b}{\sigma_r} - 0.058$ |

The column $\sigma_x$ gives the rms size in one plane, $\sigma_x^2 = \langle r^2\rangle/2$. In terms of $\sigma_x$, the on-axis factor is $g(0) = \ln(b/\sigma_x) + c$, with $c = 1/2 - \ln 2 = -0.193$ (uniform), $c = 3/4 - \ln(6)/2 = -0.146$ (parabolic) and $c = (\gamma_\text{E} - \ln 2)/2 = -0.058$ (Gaussian). At equal rms size the on-axis values therefore differ by at most 0.135, and outside the beam all three profiles give $g = \ln(b/r)$ (Fig. 2).

<figure>
<img src="/assets/g_profiles.svg" alt="Transverse density and geometry factor versus radius for uniform, parabolic and Gaussian beams of equal rms size; all three geometry factors approach ln(b/r) outside the beam">
<figcaption>

**Fig. 2.** (a) Normalized transverse density $2\pi\sigma_x^2\rho_\perp(r)$ and (b) geometry factor $g(r)$ for uniform, parabolic and Gaussian beams of equal rms size $\sigma_x = 5.85$ mm (uniform radius $a = 11.7$ mm, parabolic radius $a = 14.3$ mm) in a pipe of radius $b = 50.5$ mm. Dashed: $\ln(b/r)$. On axis, $g = 1.96$, 2.01 and 2.10.

</figcaption>
</figure>

## References

1. M. Ferrario, M. Migliorati, and L. Palumbo, "Space charge effects," in *Proc. CAS-CERN Accelerator School: Advanced Accelerator Physics*, Trondheim, Norway, 2013, CERN-2014-009, pp. 331–356, doi: [10.5170/CERN-2014-009.331](https://doi.org/10.5170/CERN-2014-009.331).
2. F. W. J. Olver *et al.*, Eds., "NIST Digital Library of Mathematical Functions," Release 1.2.9, Dec. 2026. [Online]. Available: [dlmf.nist.gov/6.6](https://dlmf.nist.gov/6.6)
