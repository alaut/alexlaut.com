---
title: 'sylt: Longitudinal Tracking'
kind: 'sub'
date: 2021-12-02
updated: 2026-12-23
parent: 'sylt'
order: 1
---

This page documents the longitudinal model that [sylt](/sylt) implements in `sylt/tracking.py`: the one-turn map, the RF voltage, the loss criterion, the matched energy spread and the initial distribution. The ring has one RF system, and the synchronous energy $E_s$, slip factor $\eta$ and gap voltage $V_g$ stay fixed during a run. [Longitudinal Beam Dynamics](/notes/lbd) derives the equations used here. Notation follows [Notation and Conventions](/notes/notation). The code stores energies in electronvolts, so $q$ is the charge number and $qV$ is an energy in eV.

## One-turn map

`Tracker` evaluates $\eta = 1/\gamma_t^2 - 1/\gamma_s^2$, $\kappa = \eta/(\beta_s^2E_s)$, $\omega_s = \beta_sc/R$, $T_s = 2\pi/\omega_s$ and $\Omega_s$ once, at construction. Each call of `track()` applies a kick at the RF gap followed by a drift around the ring:

$$
\begin{aligned}
w_{i+1} &= w_i + q\left(V_{rf} + V_{sc}\right)\\
\tau_{i+1} &= \tau_i + \kappa T_sw_{i+1}
\end{aligned}
\tag{1}
$$

where $i$ counts turns and both voltages are evaluated with the coordinates of turn $i$. The space-charge voltage $V_{sc}$ of [sylt: Space-Charge Voltage](/sylt/sc) enters only when the bunch intensity $N_b > 0$. Before the kick, `track()` updates the bunch moments $\langle\tau\rangle$, $\langle w\rangle$, $\sigma_\tau$ and $\sigma_w$ that the space-charge model uses, unless `FROZEN_MEAN` or `FROZEN_WIDTH` is set.

The smooth equations of motion in [Longitudinal Beam Dynamics](/notes/lbd) are the limit of (1) for $\Omega_sT_s \ll 1$. With $V = V_{rf}(\tau)$ each line of (1) is a shear of unit Jacobian, so the map preserves phase-space area. Linearized about $\tau = 0$, the map has trace $2 - (\Omega_sT_s)^2$: it advances the oscillation phase per turn by $2\arcsin(\Omega_sT_s/2) = \Omega_sT_s[1 + (\Omega_sT_s)^2/24 + \cdots]$ and is stable for $\Omega_sT_s < 2$. For the default `Ring()` ($R = 100$ m, $h = 8$, $V_g = 80$ kV, $\gamma_t = 6.1$) and protons at $E_s = 2.938$ GeV, $\Omega_sT_s = 0.011$.

## RF voltage

`V_RF()` returns the RF voltage relative to that seen by the synchronous particle,

$$
\begin{aligned}
V_{rf}(\tau) &= V_g\left[\sin(h\omega_s\tau + \varphi_s) - \sin\varphi_s\right]\\
&= V_gF(h\omega_s\tau)
\end{aligned}
\tag{2}
$$

with $\varphi_s = 0$ by default. The code does not add the synchronous gain $qV_g\sin\varphi_s$ to $E_s$; a run with $\varphi_s \ne 0$ models acceleration with $E_s$, $\eta$ and $\kappa$ frozen at their initial values.

## Hamiltonian and losses

`H()` returns the Hamiltonian of the smooth equations,

$$
H(\tau, w) = \frac{1}{2}\kappa w^2 - \frac{qV_g}{2\pi h}\,G(h\omega_s\tau)
\tag{3}
$$

with $G(\phi) = \cos\varphi_s - \cos(\varphi_s + \phi) - \phi\sin\varphi_s$. `clean()` sets $\tau$ and $w$ to NaN for every particle with

$$
\begin{gathered}
H(\tau, w) < H(\hat{\tau}_b, 0)\ \text{ or }\ \lvert\tau\rvert > \hat{\tau}_b,\\
\hat{\tau}_b = \frac{T_s}{2h} .
\end{gathered}
\tag{4}
$$

At $\hat{\tau}_b$ the phase is $\phi = \pi$. For $\varphi_s = 0$ this is the unstable fixed point, $H(\hat{\tau}_b, 0) = -qV_g/(\pi h)$ is the separatrix value, and below transition ($\kappa < 0$) $H$ exceeds it inside the bucket. The first condition then removes particles outside the separatrix, and the second those in adjacent buckets, where $H$ repeats with period $2\pi$ in $\phi$. For $\varphi_s \ne 0$ the unstable fixed point moves to $\phi = \pi - 2\varphi_s$, and above transition the inequality reverses; (4) is exact only for $\varphi_s = 0$ below transition. `track()` does not call `clean()`, so particles are removed only when the user calls it.

## Matched energy spread

Given a bunch length $\sigma_\tau$, `match()` sets $\sigma_w$ to the energy deviation at $\phi = 0$ on the orbit whose turning point is $\sigma_\phi = h\omega_s\sigma_\tau$. Equating $H(\sigma_\tau, 0)$ and $H(0, \sigma_w)$ from (3) gives

$$
\begin{aligned}
\sigma_w^2 &= -\frac{qV_g}{\pi h\kappa}\,G(\sigma_\phi)\\
&= \frac{qV_g}{\pi h\lvert\kappa\rvert}\left(1 - \cos\sigma_\phi\right)
\end{aligned}
\tag{5}
$$

where the second line, the expression in the code, uses $G(\phi) = 1 - \cos\phi$ for $\varphi_s = 0$ and $\kappa < 0$. It also holds for $\varphi_s = \pi$ above transition; the code ignores $\varphi_s$. For $\sigma_\phi \ll 1$, (5) reduces to $\sigma_w = \Omega_s\sigma_\tau/\lvert\kappa\rvert$, the aspect ratio of the small-amplitude ellipse, so a distribution with elliptical level curves of that aspect ratio is stationary. At finite $\sigma_\phi$ the orbits are not ellipses, and the elliptical distribution (6) is matched only in the limit $\sigma_\phi \to 0$. The argument `k` then mismatches the bunch on purpose, $\sigma_\tau \to (1 + k)\sigma_\tau$ and $\sigma_w \to (1 - k)\sigma_w$, and `match()` resamples the distribution. For plotting, `separatrix()` evaluates the same level set, $w = \pm\Omega_s\sqrt{2[U(\hat{\phi}) - U(\phi)]}/(h\omega_s\lvert\kappa\rvert)$, with the default $\hat{\phi} = \pi - \varphi_s$, the separatrix for $\varphi_s = 0$.

## Initial distribution

`Bunch()` draws `n` macroparticles from `bivariate_binomial()`, which samples the phase-space density

$$
\begin{gathered}
f(\tau, w) \propto \left(1 - \frac{\rho^2}{\hat{\rho}^2}\right)^{m - 1/2},\\
\rho^2 = \frac{\tau^2}{\sigma_\tau^2} + \frac{w^2}{\sigma_w^2}
\end{gathered}
\tag{6}
$$

for $\rho < \hat{\rho}$, centered on $\tau = w = 0$, with

$$
\hat{\rho}^2 = \frac{(2m + 2)(m + 4)}{m + 3}
\tag{7}
$$

and $m = 1.1$ by default (`mu_l`). Integrating $(1 - x^2 - y^2)^{m - 1/2}$ over $y$ gives a multiple of $(1 - x^2)^m$, so both projections of (6) are [binomial distributions](/notes/binomial) of exponent $m$, with full widths $2\hat{\rho}\sigma_\tau$ and $2\hat{\rho}\sigma_w$ and rms widths $\hat{\rho}\sigma_\tau/\sqrt{2m + 3}$ and $\hat{\rho}\sigma_w/\sqrt{2m + 3}$. For $m = 1$, $\hat{\rho}^2 = 2m + 3 = 5$ and the rms widths equal $\sigma_\tau$ and $\sigma_w$; for $m = 1.1$ they exceed them by 0.23%. The same exponent sets the binomial line density that the space-charge model differentiates.
