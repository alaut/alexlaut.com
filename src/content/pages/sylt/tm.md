---
title: 'sylt: Transverse Motion'
kind: 'sub'
date: 2021-12-02
parent: 'sylt'
order: 3
updated: 2026-12-23
---

sylt tracks only the longitudinal coordinates of each particle. Transverse motion enters through the space-charge geometry factor: on every turn the code assigns each particle the turn-averaged factor $\bar{g}$ of a uniform round beam, computed from fixed betatron invariants and the particle's momentum deviation on that turn. This page states what `sylt/tracking.py` computes. [The Effective Space Charge Geometry Factor](/notes/g_bar) derives $\bar{g}$ in the smooth approximation and states its validity limits. Notation follows [Notation and Conventions](/notes/notation).

## Optics

`Ring` holds constant optics for the planes $i = x, y$: beta functions $\beta_x = \beta_y = 17$ m, dispersion $D_x = 2.66$ m and $D_y = 0$, and pipe half-apertures $b_x = 73$ mm and $b_y = 35$ mm.

## Betatron invariants

With `Bunch(eps=None)`, `Tracker.populate_emittance` draws the invariants $\epsilon_x$ and $\epsilon_y$ of every particle once and independently, as squares of Rayleigh variates $\xi$ of scale $\sqrt{\sigma_\epsilon}$, where $\sigma_\epsilon$ is `Bunch.sig_eps`:

$$
p(\xi) = \frac{\xi}{\sigma_\epsilon}\,e^{-\xi^2/2\sigma_\epsilon} \qquad \epsilon_i = \xi^2 \tag{1}
$$

Each invariant is therefore exponentially distributed,

$$
p(\epsilon_i) = \frac{1}{2\sigma_\epsilon}\,e^{-\epsilon_i/2\sigma_\epsilon} \qquad \langle\epsilon_i\rangle = 2\sigma_\epsilon \tag{2}
$$

This is the distribution of the invariants in a matched Gaussian beam, for which $\langle\epsilon\rangle = 2\epsilon_{rms}$ ([Transverse Beam Dynamics](/notes/tbd)); $\sigma_\epsilon$ is therefore the rms emittance $\epsilon_{rms}$ in each plane. The invariants stay fixed for the whole run, and the betatron phases are not tracked. With the default `eps=0`, every particle has $\epsilon_x = \epsilon_y = 0$.

## Mean-square radius

On every turn, `Tracker.V_SC` computes for each particle

$$
\overline{r^2} = \frac{\beta_x\epsilon_x + \beta_y\epsilon_y}{2} + \left(D_x^2 + D_y^2\right)\delta^2 \tag{3}
$$

where $\delta = w/(\beta_s^2E_s)$ is the particle's momentum deviation on that turn (`Bunch.delta`). For $\beta_x = \beta_y = \beta_0$ and $D_y = 0$, (3) is the turn-averaged mean-square radius derived in [The Effective Space Charge Geometry Factor](/notes/g_bar).

## Beam and pipe radii

`Tracker.a` evaluates, for each plane,

$$
a_i = 2\left[\left(\beta_i\sigma_\epsilon + D_i^2\sigma_\delta^2\right)\beta_i\sigma_\epsilon\right]^{1/4} \tag{4}
$$

where $\sigma_\delta = \sigma_w/(\beta_s^2E_s)$ (`Bunch.sig_delta`) and $\sigma_w$ is the rms energy spread, which `Bunch.update` recomputes from the particles on every turn unless `FROZEN_WIDTH` is set. `Tracker.V_SC` then takes geometric means over the two planes:

$$
a = \sqrt{a_xa_y} \qquad b = \sqrt{b_xb_y} \tag{5}
$$

The default apertures give $b = 50.5$ mm.

With the rms sizes $\sigma_i^2 = \beta_i\sigma_\epsilon + D_i^2\sigma_\delta^2$, (4) reads $a_i = 2(\sigma_i^2\beta_i\sigma_\epsilon)^{1/4}$, and $D_y = 0$ gives $a_y = 2\sigma_y$. For $D_x = 0$, $a$ equals the radius of the round beam of equal area, $\bar{a} = 2\sqrt{\sigma_x\sigma_y}$, used in [The Effective Space Charge Geometry Factor](/notes/g_bar). With dispersion and $\beta_x = \beta_y$, $a_x$ alone equals $\bar{a}$, and (5) gives

$$
a = 2\sigma_x^{1/4}\sigma_y^{3/4} = \bar{a}\left(\frac{\sigma_y}{\sigma_x}\right)^{1/4} \tag{6}
$$

Relative to $\bar{a}$, this radius raises $\ln(b/a)$ by $\ln(\sigma_x/\sigma_y)/4$ and multiplies $\overline{r^2}/(2a^2)$ by $(\sigma_x/\sigma_y)^{1/2}$. For the default optics with $\sigma_\epsilon = 10^{-6}$ m·rad, $\sigma_w = 5$ MeV and $E_s = 2.94$ GeV, $\sigma_x/\sigma_y = 1.58$, $a = 9.2$ mm and $\bar{a} = 10.4$ mm, so $\ln(\bar{a}/a) = 0.11$.

## Geometry factor

For each particle on each turn, `Tracker.V_SC` evaluates

$$
\bar{g} = \frac{1}{2} + \ln\frac{b}{a} - \frac{\overline{r^2}}{2a^2} \tag{7}
$$

the round-beam result of [The Effective Space Charge Geometry Factor](/notes/g_bar) with $a$ and $b$ from (5). The particle quantities $\epsilon_x$, $\epsilon_y$ and $\delta$ enter through $\overline{r^2}$; the bunch quantities $\sigma_\epsilon$ and $\sigma_\delta$ enter through $a$. The code applies (7) to every particle, including particles whose orbit leaves the beam, where the quadratic form underestimates $g$. It then forms the space-charge impedance of each particle, $Z/n = -jZ_0\bar{g}/(\beta_s\gamma_s^2)$; [sylt: Space-Charge Voltage](/sylt/sc) gives the resulting voltage.
