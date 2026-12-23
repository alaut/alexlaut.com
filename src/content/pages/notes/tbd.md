---
title: 'Transverse Beam Dynamics'
kind: 'note'
description: 'Courant–Snyder solution of linear betatron motion, geometry of the phase-space ellipse, and the change of invariant and phase caused by a position offset.'
series: 'Beam dynamics'
order: 1
updated: 2026-12-23
---

This note collects relations for linear, uncoupled betatron motion: the Courant–Snyder solution of Hill's equation [1], the geometry of the phase-space ellipse, the conversion from polar angle to betatron phase, and the change of a particle's invariant and phase under a position offset. Focusing is linear and uncoupled, and space charge and other intensity effects are neglected. Notation follows [Notation and Conventions](/notes/notation).

## Betatron motion

A particle with the reference momentum obeys Hill's equation

$$
u'' + K(s)\,u = 0 \tag{1}
$$

where the focusing strength $K(s)$ is periodic in the circumference. Its solution is

$$
\begin{aligned}
u &= \sqrt{\epsilon\beta}\cos\psi\\
u' &= -\sqrt{\frac{\epsilon}{\beta}}\left(\alpha\cos\psi + \sin\psi\right)
\end{aligned} \tag{2}
$$

where $\beta(s)$ is the periodic beta function,

$$
\alpha = -\frac{\beta'}{2} \qquad \gamma = \frac{1 + \alpha^2}{\beta} \tag{3}
$$

and the betatron phase is

$$
\psi(s) = \psi_0 + \int_0^s\frac{ds'}{\beta(s')} \tag{4}
$$

so that $\psi' = 1/\beta$. The constants $\epsilon$ and $\psi_0$ are set by the initial conditions. Eliminating $\psi$ gives the Courant–Snyder invariant, or single-particle emittance,

$$
\boxed{\epsilon = \gamma u^2 + 2\alpha uu' + \beta u'^2} \tag{5}
$$

At fixed $s$ the particle lies on an ellipse of area $\pi\epsilon$ in $(u, u')$. Some texts use the action $J = \epsilon/2$ instead.

In the bending plane, a particle with relative momentum deviation $\delta$ obeys $u'' + Ku = \delta/\rho$ to first order in $\delta$, where $\rho$ is the bending radius. The dispersion function $D(s)$ is the periodic solution of $D'' + KD = 1/\rho$, and

$$
\begin{aligned}
u &= \sqrt{\epsilon\beta}\cos\psi + D\delta\\
u' &= -\sqrt{\frac{\epsilon}{\beta}}\left(\alpha\cos\psi + \sin\psi\right) + D'\delta
\end{aligned} \tag{6}
$$

This treats $\delta$ as constant over a betatron period, which holds when the synchrotron tune is much smaller than the betatron tune; the term $D\,d\delta/ds$ is then negligible. The dependence of $K$, and therefore of $\beta$ and $\psi$, on $\delta$ (chromaticity) is neglected. The invariant is then evaluated with $u - D\delta$ and $u' - D'\delta$.

## Phase-space ellipse

### Beam matrix

A beam is matched when its distribution in $(u, u')$ depends only on $\epsilon$, so that it repeats every turn. For a matched, centered beam without dispersion, the matrix of second moments is

$$
\begin{aligned}
\Sigma &= \begin{bmatrix}\langle u^2\rangle & \langle uu'\rangle\\ \langle uu'\rangle & \langle u'^2\rangle\end{bmatrix}\\
&= \epsilon_{rms}\begin{bmatrix}\beta & -\alpha\\ -\alpha & \gamma\end{bmatrix}
\end{aligned} \tag{7}
$$

where, since $\beta\gamma - \alpha^2 = 1$, the rms emittance is

$$
\epsilon_{rms} = \sqrt{\det\Sigma} . \tag{8}
$$

The mean single-particle invariant of a matched beam is $\langle\epsilon\rangle = 2\epsilon_{rms}$; for a Gaussian beam, $\epsilon$ is exponentially distributed with this mean.

### Tilt and semi-axes

An ellipse with semi-axes $a$ and $b$, whose $a$ axis is rotated counterclockwise by $\Theta$ from the $u$ axis, is traced by

$$
\begin{aligned}
u &= a\cos\chi\cos\Theta - b\sin\chi\sin\Theta\\
u' &= a\cos\chi\sin\Theta + b\sin\chi\cos\Theta
\end{aligned} \tag{9}
$$

for $0 \le \chi < 2\pi$. With $c_\Theta = \cos\Theta$ and $s_\Theta = \sin\Theta$, rotating back by $-\Theta$ gives the implicit form

$$
\frac{(c_\Theta u + s_\Theta u')^2}{a^2} + \frac{(c_\Theta u' - s_\Theta u)^2}{b^2} = 1 \tag{10}
$$

or, expanded,

$$
\begin{aligned}
1 &= \left(\frac{c_\Theta^2}{a^2} + \frac{s_\Theta^2}{b^2}\right)u^2\\
&\quad + 2c_\Theta s_\Theta\left(\frac{1}{a^2} - \frac{1}{b^2}\right)uu'\\
&\quad + \left(\frac{s_\Theta^2}{a^2} + \frac{c_\Theta^2}{b^2}\right)u'^2 .
\end{aligned} \tag{11}
$$

The Courant–Snyder ellipse (5) requires these coefficients to equal $\gamma/\epsilon$, $\alpha/\epsilon$ and $\beta/\epsilon$. The quadratic form has determinant $1/(a^2b^2)$ and $\beta\gamma - \alpha^2 = 1$, so $ab = \epsilon$, consistent with the area $\pi\epsilon$. Then

$$
\begin{aligned}
\epsilon\gamma &= s_\Theta^2a^2 + c_\Theta^2b^2\\
\epsilon\alpha &= c_\Theta s_\Theta\,(b^2 - a^2)\\
\epsilon\beta &= c_\Theta^2a^2 + s_\Theta^2b^2
\end{aligned} \tag{12}
$$

or, in matrix form,

$$
\begin{bmatrix}s_\Theta^2 & c_\Theta^2\\ -c_\Theta s_\Theta & c_\Theta s_\Theta\\ c_\Theta^2 & s_\Theta^2\end{bmatrix}
\begin{bmatrix}a^2\\ b^2\end{bmatrix}
= \epsilon\begin{bmatrix}\gamma\\ \alpha\\ \beta\end{bmatrix} . \tag{13}
$$

Since $\epsilon(\gamma - \beta) = (b^2 - a^2)\cos 2\Theta$ and $2\epsilon\alpha = (b^2 - a^2)\sin 2\Theta$, the tilt is

$$
\boxed{\tan 2\Theta = \frac{2\alpha}{\gamma - \beta}} \tag{14}
$$

The second row of (12) gives $b^2 = a^2 + \epsilon\alpha/(c_\Theta s_\Theta)$. Substituting into the first and third rows, with $t_\Theta = \tan\Theta$,

$$
\boxed{\begin{aligned}
a^2 &= \epsilon\,(\beta - \alpha t_\Theta)\\
b^2 &= \epsilon\,(\gamma + \alpha t_\Theta)
\end{aligned}} \tag{15}
$$

Eq. (14) fixes $\Theta$ only modulo $\pi/2$. Either root is valid, and $a$ is the semi-axis along the root chosen. The eigenvalues of the quadratic form give the major ($+$) and minor ($-$) semi-axes without that choice:

$$
a_\pm^2 = \frac{\epsilon}{2}\left[\beta + \gamma \pm \sqrt{(\beta + \gamma)^2 - 4}\right] \tag{16}
$$

At a waist ($\alpha = 0$), $\Theta = 0$ gives $a = \sqrt{\epsilon\beta}$ and $b = \sqrt{\epsilon/\beta}$. In general the ellipse extends to $|u| \le \sqrt{\epsilon\beta}$ and $|u'| \le \sqrt{\epsilon\gamma}$ (Fig. 1).

<figure>
<img src="/assets/notes_twiss_ellipse.svg" alt="Tilted phase-space ellipse with its semi-axes, tilt angle and extents, and a larger ellipse reached by a particle displaced in position">
<figcaption>

**Fig. 1.** Phase-space ellipse $\epsilon$ for $\beta = 2$, $\alpha = -1$, $\gamma = 1$ and $\epsilon = 1$ (arbitrary units), with semi-axes $a = 1.62$ and $b = 0.62$ at tilt $\Theta = 31.7^\circ$. A particle at $\psi = 0$ displaced by $\Delta u = 0.6$ moves onto the ellipse $\tilde{\epsilon} = 2.21$ (dashed), which has the same $\alpha$, $\beta$ and $\gamma$.

</figcaption>
</figure>

### Polar angle and betatron phase

In polar form,

$$
u = r\cos\theta \qquad u' = r\sin\theta \tag{17}
$$

and substituting into (5) gives the radius of the ellipse at polar angle $\theta$, with $c_\theta = \cos\theta$ and $s_\theta = \sin\theta$:

$$
\boxed{r^2 = \frac{\epsilon}{\gamma c_\theta^2 + 2\alpha c_\theta s_\theta + \beta s_\theta^2}} \tag{18}
$$

Because $u$ and $u'$ have different units, $\theta$ depends on the choice of units; it is a coordinate, not a physical angle. From (2),

$$
\tan\theta = \frac{u'}{u} = -\frac{\alpha + \tan\psi}{\beta} \tag{19}
$$

so the polar angle and the betatron phase are related by

$$
\boxed{\tan\psi + \alpha + \beta\tan\theta = 0} \tag{20}
$$

This relation, like $\psi = \arctan(-\beta u'/u - \alpha)$, determines $\psi$ only modulo $\pi$. The quadrant follows from $\cos\psi = u/\sqrt{\epsilon\beta}$ and $\sin\psi = -(\alpha u + \beta u')/\sqrt{\epsilon\beta}$:

$$
\boxed{\psi = \operatorname{atan2}\left(-(\alpha u + \beta u'),\ u\right)} \tag{21}
$$

where $\operatorname{atan2}(y, x)$ is the four-quadrant arctangent.

## Position offset

A particle with invariant $\epsilon$ and phase $\psi$ at $s_0$ is displaced in position by $\Delta u$, for example by an injection steering error, while its angle is unchanged:

$$
\tilde{u} = u + \Delta u \qquad \tilde{u}' = u' \tag{22}
$$

The lattice functions at $s_0$ do not change, so the particle moves onto a new ellipse of the same shape. Using $\gamma u + \alpha u' = \sqrt{\epsilon/\beta}\,(\cos\psi - \alpha\sin\psi)$, its invariant is

$$
\begin{aligned}
\tilde{\epsilon} &= \gamma\tilde{u}^2 + 2\alpha\tilde{u}\tilde{u}' + \beta\tilde{u}'^2\\
&= \epsilon + 2\Delta u\sqrt{\frac{\epsilon}{\beta}}\left(\cos\psi - \alpha\sin\psi\right)\\
&\quad + \gamma\Delta u^2
\end{aligned} \tag{23}
$$

and its phase is

$$
\tilde{\psi} = \operatorname{atan2}\left(-(\alpha\tilde{u} + \beta\tilde{u}'),\ \tilde{u}\right) . \tag{24}
$$

Downstream of $s_0$ the particle follows

$$
\boxed{\tilde{u}(s) = \sqrt{\tilde{\epsilon}\,\beta(s)}\,\cos(\tilde{\psi} + \Delta\psi)} \tag{25}
$$

where $\Delta\psi = \psi(s) - \psi(s_0)$ is the phase advance from $s_0$.

The same result follows in polar coordinates, where the offset forms a triangle with sides $r$ and $\Delta u$. The law of cosines gives $\tilde{r}^2 = r^2 + \Delta u^2 + 2r\Delta u\cos\theta$, and the polar angle is $\tilde{\theta} = \operatorname{atan2}(r\sin\theta,\ r\cos\theta + \Delta u)$. The law of sines, $\sin\tilde{\theta} = r\sin\theta/\tilde{r}$, does not determine the quadrant and fails for $\tilde{u} < 0$. $\tilde{\epsilon}$ then follows from (18), and $\tilde{\psi}$ from (20) with the quadrant of $\tilde{u}$.

Whether $\tilde{\epsilon}$ exceeds $\epsilon$ depends on $\psi$: for small $\Delta u$, particles with $\cos\psi - \alpha\sin\psi < 0$ move to smaller invariants. In a matched beam the phase is uniform and uncorrelated with $\epsilon$, so the cross term averages to zero:

$$
\langle\tilde{\epsilon}\rangle = \langle\epsilon\rangle + \gamma\Delta u^2 \tag{26}
$$

The displaced beam is no longer centered on the closed orbit. As the betatron tune spread decoheres the phases (filamentation), the beam fills the larger ellipse, and its rms emittance grows to

$$
\tilde{\epsilon}_{rms} = \epsilon_{rms} + \frac{1}{2}\gamma\Delta u^2 . \tag{27}
$$

For an offset in both position and angle, $\gamma\Delta u^2$ becomes $\gamma\Delta u^2 + 2\alpha\Delta u\Delta u' + \beta\Delta u'^2$ [2].

## References

1. E. D. Courant and H. S. Snyder, "Theory of the alternating-gradient synchrotron," *Ann. Phys.*, vol. 3, no. 1, pp. 1–48, 1958, doi: [10.1016/0003-4916(58)90012-5](https://doi.org/10.1016/0003-4916(58)90012-5).
2. M. G. Minty and F. Zimmermann, *Measurement and Control of Charged Particle Beams*. Berlin, Germany: Springer, 2003, doi: [10.1007/978-3-662-08581-3](https://doi.org/10.1007/978-3-662-08581-3).
