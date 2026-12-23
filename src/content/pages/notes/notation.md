---
title: 'Notation and Conventions'
kind: 'note'
description: 'Symbols, units and sign conventions shared by the beam-dynamics notes and the sylt model pages.'
series: 'Beam dynamics'
order: 0
updated: 2026-12-23
---

The beam-dynamics notes and the [sylt](/sylt) model pages use the symbols below. Quantities are in SI units. Equations are numbered per page and cited as (n); references are numbered per page and cited as [n]. Symbols that appear on one page only are defined there.

## Conventions

- The imaginary unit is $j$, and signals vary as $e^{j\omega\tau}$. An impedance $Z(\omega)$ acting on a current component $\Lambda(\omega)$ induces the voltage $V(\omega) = -Z(\omega)\Lambda(\omega)$.
- The delay $\tau$ is positive for a particle that arrives after the synchronous particle. The head of a bunch has $\tau < 0$ and the tail $\tau > 0$. A particle a distance $z$ ahead of the synchronous particle has $z = -\beta_sc\tau$.
- Relativistic factors carry the subscript $s$ of the synchronous particle: $\beta_s$, $\gamma_s$. Unsubscripted $\alpha$, $\beta$, $\gamma$ are Twiss parameters.
- An overline denotes an average over time along one particle's orbit, $\overline{r^2}$. Angle brackets denote an average over the particles of a bunch, $\langle g\rangle$.
- A hat denotes an oscillation amplitude, $\hat{\phi}$.
- A prime denotes $d/ds$ on transverse coordinates, $u' = du/ds$, and $d/d\tau$ at the bunch center on voltages, $V_{sc}' = dV_{sc}/d\tau$.
- The geometry factor $g$ is defined by $E_z = -g\,(2\pi\epsilon_0\gamma_s^2)^{-1}\,\partial\lambda_z/\partial z$. References that write $4\pi\epsilon_0$ in place of $2\pi\epsilon_0$ use $g_0 = 2g$.

## Ring and synchronous particle

| Symbol | Quantity | Unit |
|---|---|---|
| $C = 2\pi R$ | circumference; $R$ is the mean radius | m |
| $\beta_s$, $\gamma_s$ | relativistic factors of the synchronous particle | |
| $v$ | particle speed | m/s |
| $E_s$, $p_s$ | total energy and momentum of the synchronous particle | J, kg·m/s |
| $\omega_s = \beta_sc/R$ | angular revolution frequency | rad/s |
| $T_s = 2\pi/\omega_s$ | revolution period | s |
| $h$ | harmonic number | |
| $V_g$ | peak gap voltage | V |
| $\varphi_s$ | synchronous phase | rad |
| $\alpha_c$ | momentum compaction factor | |
| $\gamma_t$ | transition gamma, $\alpha_c = 1/\gamma_t^2$ | |
| $\eta = \alpha_c - 1/\gamma_s^2$ | slip factor | |
| $\kappa = \eta/(\beta_s^2E_s)$ | delay per turn per unit energy, in units of $T_s$ | J⁻¹ |

## Longitudinal motion

| Symbol | Quantity | Unit |
|---|---|---|
| $t$ | time at which a particle crosses the RF gap | s |
| $\tau = t - t_s$ | delay relative to the synchronous particle | s |
| $\varphi = h\omega_st$ | RF phase at the crossing | rad |
| $\phi = \varphi - \varphi_s = h\omega_s\tau$ | phase deviation | rad |
| $E$, $w = E - E_s$ | total energy and its deviation | J |
| $\delta = (p - p_s)/p_s$ | relative momentum deviation | |
| $F(\phi) = \sin(\varphi_s + \phi) - \sin\varphi_s$ | RF waveform relative to the synchronous kick | |
| $G(\phi) = \int_0^\phi F\,d\phi'$ | potential function | |
| $U(\phi) = G(\phi)/\cos\varphi_s$ | normalized potential | |
| $H(\phi, w)$ | Hamiltonian | |
| $\Omega_s$ | small-amplitude synchrotron angular frequency | rad/s |
| $\Omega$, $\mu = \Omega/\Omega_s$ | synchrotron angular frequency of one particle, and its ratio to $\Omega_s$ | rad/s |
| $\phi_u = \pi - 2\varphi_s$ | unstable fixed point | rad |
| $\hat{\phi}$, $\hat{\tau}$, $\hat{w}$ | oscillation amplitudes | rad, s, J |
| $K(k)$, $k = \sin(\hat{\phi}/2)$ | complete elliptic integral of the first kind; its modulus | |
| $\mu_A$, $\mu_{sc}$ | frequency ratio from amplitude alone; from space charge alone | |
| $\sigma_\tau$, $\sigma_\phi = h\omega_s\sigma_\tau$, $\sigma_w$ | rms bunch length, phase spread and energy spread | s, rad, J |
| $L$ | full length of a bunch with finite support | s |
| $m$ | exponent of the binomial profile ([Binomial Distribution](/notes/binomial)) | |

## Space charge and impedance

| Symbol | Quantity | Unit |
|---|---|---|
| $q$ | particle charge | C |
| $N_b$, $Q = qN_b$ | particles and charge per bunch | C |
| $\lambda(\tau)$ | line density in time: the beam current at a fixed location | A |
| $\lambda_z(z) = \lambda/(\beta_sc)$ | line charge density | C/m |
| $a$, $b$ | radius of a uniform beam; radius of the beam pipe | m |
| $\bar{a} = 2\sqrt{\sigma_x\sigma_y}$ | radius of the round beam with the area of an elliptical beam | m |
| $g(r)$ | geometry factor at radius $r$ | |
| $\langle g\rangle$ | geometry factor averaged over the transverse distribution of the beam | |
| $\bar{g}$ | geometry factor averaged over one particle's betatron motion | |
| $W(\tau)$ | longitudinal wake function | V/C |
| $Z(\omega)$, $n = \omega/\omega_s$ | longitudinal impedance; revolution harmonic | Ω |
| $Z_0 = 1/(\epsilon_0c)$ | impedance of free space, 376.73 Ω | Ω |
| $V_{rf}$, $V_{sc}$ | RF and space-charge voltage per turn | V |
| $V_{rf}'$, $V_{sc}'$ | their slopes $dV/d\tau$ at the bunch center | V/s |

## Transverse motion

| Symbol | Quantity | Unit |
|---|---|---|
| $s$ | path length along the reference orbit | m |
| $u$ | transverse coordinate, $x$ or $y$ | m |
| $\alpha$, $\beta$, $\gamma$ | Twiss parameters; $\beta(s)$ is the beta function | m (β), m⁻¹ (γ) |
| $\psi$, $\Delta\psi$ | betatron phase, $\psi' = 1/\beta$; phase advance | rad |
| $Q_x$, $Q_y$ | betatron tunes | |
| $\beta_0 = R/Q$ | beta function in the smooth approximation, with $Q_x = Q_y = Q$ | m |
| $D$ | dispersion function | m |
| $\epsilon$, $\epsilon_x$, $\epsilon_y$ | Courant–Snyder invariant of one particle (single-particle emittance) | m·rad |
| $\epsilon_{rms}$ | rms emittance of the beam | m·rad |
| $\sigma_x$, $\sigma_y$, $\sigma_\delta$ | rms beam sizes; rms momentum spread | m |
| $r^2 = x^2 + y^2$ | squared distance from the beam axis | m² |
