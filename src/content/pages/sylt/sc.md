---
title: 'sylt: Space-Charge Voltage'
kind: 'sub'
date: 2021-12-02
parent: 'sylt'
order: 2
updated: 2026-12-23
---

This page documents the space-charge voltage that sylt adds to the RF voltage on every turn (`Tracker.V_SC` in `sylt/tracking.py`) and its gap-voltage estimate (`Tracker.estimate_voltage`). [Longitudinal Space Charge Impedance](/notes/sc) derives the equations; [sylt: Longitudinal Tracking](/sylt/spm) gives the tracking map and [sylt: Transverse Motion](/sylt/tm) the geometry factor of each particle. Notation follows [Notation and Conventions](/notes/notation). sylt stores energies in electronvolts with $q$ the charge number, so the energy kick $qV$ is in eV.

## Voltage

`Tracker.track()` adds $V_{sc}$ to the RF voltage when the bunch population $N_b$ is nonzero. `Tracker.V_W` evaluates the voltage of a purely reactive impedance with constant $\operatorname{Im}(Z/n)$,

$$
V_{sc}(\tau) = -\frac{1}{\omega_s}\operatorname{Im}\frac{Z}{n}\,\frac{d\lambda}{d\tau} , \tag{1}
$$

which follows from $V = -Z\Lambda$ because $d/d\tau$ multiplies a current component by $jn\omega_s$. `Tracker.V_SC` calls it with the space-charge impedance of [Longitudinal Space Charge Impedance](/notes/sc),

$$
\operatorname{Im}\frac{Z}{n} = -\frac{gZ_0}{\beta_s\gamma_s^2} , \tag{2}
$$

so that $V_{sc} = gZ_0(\beta_s\gamma_s^2\omega_s)^{-1}\,d\lambda/d\tau$.

## Line density

`Bunch.derivative()` evaluates $d\lambda/d\tau$ analytically, not from a histogram of the macroparticles. It assumes a binomial profile ([Binomial Distribution](/notes/binomial)) of exponent $m$ (`Bunch.mu_l`, default 1.1):

$$
\begin{gathered}
\lambda(\tau) = eN_b\,f(\tau; m),\\
L = 2\sigma_\tau\sqrt{2m+3} ,
\end{gathered}
\tag{3}
$$

where $f$ is the binomial density with center $\langle\tau\rangle$ and full width $L$. Its analytic derivative $f'$ gives $d\lambda/d\tau = eN_bf'$, which is zero for $|\tau - \langle\tau\rangle| > L/2$.

`Bunch.update()`, called at the start of each turn, sets the centroid $\langle\tau\rangle$ and the rms length $\sigma_\tau$ to the mean and standard deviation of the delays of the macroparticles not yet lost. With `FROZEN_MEAN = True` the centroid keeps its initial value; with `FROZEN_WIDTH = True` the rms length and the rms energy spread $\sigma_w$, which enters the beam size, do. The exponent $m$ and the population $N_b$ stay fixed. `V_W` multiplies by the elementary charge $e$, so (3) carries the bunch charge $eN_b$; for a charge number $q > 1$, $\lambda$ and $V_{sc}$ are low by the factor $q$. `FUDGE_FACTOR` (default 1) multiplies $\sigma_\tau$ in (3) and divides $N_b$ by the same factor; a value other than 1 changes the charge in (3), and the central slope $V_{sc}'$ scales as the inverse fourth power of the factor.

## Geometry factor and pipe radius

`V_SC` evaluates $g$ for each macroparticle on every turn from its transverse invariants, its momentum deviation and the rms beam size, as given on [sylt: Transverse Motion](/sylt/tm). The pipe radius is the geometric mean of the horizontal and vertical half-apertures in `Ring.b`,

$$
b = \sqrt{b_xb_y} , \tag{4}
$$

which is 50.5 mm for the default $b_x = 73$ mm, $b_y = 35$ mm.

## Gap voltage from the synchrotron frequency

`Tracker.estimate_voltage(Omega)` takes a measured synchrotron angular frequency $\Omega$, inverts the small-amplitude, zero-intensity relation $\Omega_s^2 = -2\pi h\kappa qV_g\cos\varphi_s/T_s^2$ for the apparent voltage, corrects it for amplitude, writes the result to `Ring.Vg` and recomputes $\Omega_s$:

$$
\begin{gathered}
V_{app} = -\frac{\Omega^2T_s^2}{2\pi h\kappa q\cos\varphi_s},\\
V_g = \frac{V_{app}}{\mu_{eff}^2}, \qquad \mu_{eff} = 1 - \frac{\sigma_\phi^2}{16} .
\end{gathered}
\tag{5}
$$

$\mu_{eff}$ is the small-amplitude expansion of $\mu_A$ evaluated at $\hat{\phi} = \sigma_\phi$, and (5) has no space-charge term. The bunch-averaged result in [Longitudinal Space Charge Impedance](/notes/sc) averages over the amplitude distribution, $\langle\hat{\phi}^2\rangle = 2\sigma_\phi^2$, and subtracts the space-charge term $V_{sc}'/(h\omega_s\cos\varphi_s)$ from $V_{app}$. To first order in $\sigma_\phi^2$, $\mu_{eff}^2 \approx 1 - \sigma_\phi^2/8$, which is half the amplitude correction of the bunch average $\langle\mu_A^2\rangle \approx 1 - \sigma_\phi^2/4$. Below transition both differences make (5) lower than the bunch-averaged $V_g$.

In `sylt/sylt.py`, `benchmark_bunch_profiles()` calls `estimate_voltage` with $\Omega$ equal to half the angular frequency of the fitted oscillation of the rms bunch length.
