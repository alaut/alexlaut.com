---
title: 'Longitudinal Beam Dynamics'
kind: 'note'
date: 2021-11-26
description: 'Equations of motion, Hamiltonian, small-amplitude synchrotron frequency and RF bucket for a particle in a synchrotron with a single-harmonic RF system.'
---

This note derives the longitudinal equations of motion of a charged particle in a synchrotron with a single-harmonic RF system, the corresponding Hamiltonian, the synchrotron frequency for small oscillations, and the separatrix that bounds stable motion. The results are standard [1]. Quantities are in SI units; with energies in electronvolts, $q$ is the charge number. The subscript $s$ denotes the synchronous particle, which crosses the RF gap at the same phase on every turn.

## Coordinates

Each particle is described relative to the synchronous particle:

$$
\tau = t - t_s \qquad \phi = \varphi - \varphi_s = h\omega_s\tau
$$

$$
w = W - W_s \qquad \delta = \frac{p - p_s}{p_s}
$$

Here $t$ is the time at which the particle crosses the RF gap, so $\tau > 0$ means that it arrives late. $\varphi = h\omega_s t$ is the RF phase at that crossing, $h$ the harmonic number, and $\omega_s = 2\pi/T_s$ the angular revolution frequency of the synchronous particle, whose revolution period is $T_s$. $W$ is the kinetic energy and $p$ the momentum; the deviation $w$ is also the deviation of the total energy $E$. $\beta_s$, $\gamma_s$ and $E_s$ are the relativistic factors and total energy of the synchronous particle.

## Energy gain

A particle of charge $q$ that crosses the gap at RF phase $\varphi$ gains, per turn,

$$
\Delta W = qV_g\sin\varphi
$$

where $V_g$ is the peak voltage summed over all cavities, including the transit-time factor. The phase origin is the rising zero crossing of the RF wave. Linac texts measure phase from the crest and write the same result as the Panofsky equation, $\Delta W = qE_0TL\cos\varphi$ [2]; the two phases differ by $\pi/2$. The synchronous particle gains $\Delta W_s = qV_g\sin\varphi_s$, the energy required by the magnetic ramp; without acceleration, $\sin\varphi_s = 0$. Relative to the synchronous particle,

$$
\begin{aligned}
\Delta w &= qV_g\,g(\phi)\\
g(\phi) &= \sin(\phi + \varphi_s) - \sin\varphi_s .
\end{aligned}
$$

When the phase changes little from one turn to the next, the kick can be spread uniformly over the revolution period (smooth approximation):

$$
\dot{w} \approx \frac{\Delta w}{T_s} = \frac{qV_g}{T_s}\,g(\phi) .
$$

This requires a synchrotron tune $Q_s = \Omega_s/\omega_s \ll 1$, with the synchrotron frequency $\Omega_s$ derived below.

## Phase slip

The revolution period is $T = C/(\beta c)$ for a path of length $C$ traversed at speed $\beta c$. To first order in $\delta$,

$$
\begin{aligned}
\frac{dT}{T} &= \frac{dC}{C} - \frac{d\beta}{\beta}\\
&= \left(\alpha_c - \frac{1}{\gamma_s^2}\right)\delta = \eta\,\delta
\end{aligned}
$$

where $\alpha_c = (dC/C)/\delta$ is the momentum compaction factor and $d\beta/\beta = \delta/\gamma_s^2$. The phase-slip factor

$$
\eta = \alpha_c - \frac{1}{\gamma_s^2} = \frac{1}{\gamma_t^2} - \frac{1}{\gamma_s^2}
$$

defines the transition energy $\gamma_t = \alpha_c^{-1/2}$. Below transition ($\gamma_s < \gamma_t$), $\eta < 0$ and a particle with excess energy arrives early; above transition, $\eta > 0$ and it arrives late. Since $E\,dE = c^2p\,dp$, the momentum and energy deviations are related by $\delta = w/(\beta_s^2E_s)$, and the arrival time changes per turn by

$$
\Delta\tau = \eta T_s\delta = \kappa T_s w, \qquad \kappa = \frac{\eta}{\beta_s^2E_s} .
$$

Terms of order $\delta^2$, including higher-order momentum compaction, are neglected.

## Equations of motion

In the smooth approximation the motion obeys

$$
\boxed{\dot{\tau} = \kappa w \qquad \dot{w} = \frac{q}{T_s}V(\tau)}
$$

with $V(\tau) = V_g\,g(h\omega_s\tau)$. A tracking code applies the same physics once per turn as a kick followed by a drift,

$$
\begin{aligned}
w_{k+1} &= w_k + qV(\tau_k)\\
\tau_{k+1} &= \tau_k + \kappa T_s w_{k+1}
\end{aligned}
$$

which preserves phase-space area. If $E_s$, $\eta$ or $V_g$ vary, they are updated every turn; the continuous equations assume that they change little over one synchrotron period (adiabatic condition).

## Hamiltonian

The equations of motion follow from $\dot{\tau} = \partial H/\partial w$ and $\dot{w} = -\partial H/\partial\tau$ with

$$
\boxed{H(\tau, w) = \frac{1}{2}\kappa w^2 - \frac{q}{T_s}\int_0^\tau V(\tau')\,d\tau'}
$$

$H$ is a constant of the motion when the parameters are constant. Expanding $\sin(\phi + \varphi_s)$,

$$
\begin{aligned}
g(\phi) &= \cos\varphi_s\sin\phi\\
&\quad + \sin\varphi_s\,(\cos\phi - 1)
\end{aligned}
$$

and integrating from $0$ to $\phi$,

$$
\begin{aligned}
G(\phi) &= \int_0^\phi g(\phi')\,d\phi'\\
&= \cos\varphi_s\,(1 - \cos\phi)\\
&\quad + \sin\varphi_s\,(\sin\phi - \phi) .
\end{aligned}
$$

With $d\tau = d\phi/(h\omega_s)$ and $h\omega_sT_s = 2\pi h$, the Hamiltonian becomes

$$
H(\phi, w) = \frac{1}{2}\kappa w^2 - \frac{qV_g}{2\pi h}\,G(\phi) .
$$

For several RF systems with harmonics $h_k$ and voltages $V_k$,

$$
\begin{aligned}
V(\tau) = \sum_k V_k\Big[&\sin(h_k\omega_s\tau + \varphi_{s,k})\\
&- \sin\varphi_{s,k}\Big]
\end{aligned}
$$

where $\varphi_{s,k}$ is the phase of system $k$ at the synchronous particle and $q\sum_k V_k\sin\varphi_{s,k} = \Delta W_s$. The potential term of $H$ is then the sum over $k$ of $qV_kG_k/(2\pi h_k)$, where $G_k$ is $G$ evaluated with $\varphi_{s,k}$ at the phase $h_k\omega_s\tau$.

## Small-amplitude oscillations

For $|\phi| \ll 1$, $g(\phi) \approx \phi\cos\varphi_s = h\omega_s\tau\cos\varphi_s$. Differentiating $\dot{\tau} = \kappa w$ and substituting $\dot{w}$ gives

$$
\ddot{\tau} = \frac{\kappa qV_gh\omega_s\cos\varphi_s}{T_s}\,\tau
$$

so that

$$
\ddot{\tau} + \Omega_s^2\tau = 0 \qquad \ddot{w} + \Omega_s^2w = 0
$$

with the small-amplitude synchrotron frequency

$$
\boxed{\Omega_s^2 = -\frac{h\omega_s^2\eta\,qV_g\cos\varphi_s}{2\pi\beta_s^2E_s}}
$$

The motion is stable when $\Omega_s^2 > 0$, that is, when $\eta\cos\varphi_s < 0$. For acceleration ($\sin\varphi_s > 0$) this requires $0 < \varphi_s < \pi/2$ below transition and $\pi/2 < \varphi_s < \pi$ above it. The solution

$$
\tau = \hat{\tau}\cos\Omega_st \qquad w = \hat{w}\sin\Omega_st
$$

with $\hat{w} = -\Omega_s\hat{\tau}/\kappa$, traces an upright ellipse in $(\tau, w)$. At larger amplitude the RF wave is no longer linear and the frequency decreases; for $\varphi_s = 0$, $\Omega/\Omega_s \approx 1 - \hat{\phi}^2/16$, where $\hat{\phi} = h\omega_s\hat{\tau}$ ([single-particle motion](/sylt/spm)).

## Fixed points and separatrix

The fixed points have $w = 0$ and $g(\phi) = 0$. When $\eta\cos\varphi_s < 0$, $\phi = 0$ is stable and $\phi_u = \pi - 2\varphi_s$ is unstable. The separatrix is the level curve of $H$ through the unstable point, $H(\phi, w) = H(\phi_u, 0)$:

$$
w^2 = \frac{qV_g}{\pi h\kappa}\left[G(\phi) - G(\phi_u)\right]
$$

$$
G(\phi_u) = 2\cos\varphi_s - (\pi - 2\varphi_s)\sin\varphi_s
$$

Trajectories inside the separatrix (the RF bucket) are closed; outside it the phase slips without bound. Evaluating at $\phi = 0$, where $G = 0$, gives the bucket half-height

$$
\hat{w}_b(\varphi_s) = \beta_s\sqrt{\frac{2qV_gE_s}{\pi h\lvert\eta\rvert}}\;Y(\varphi_s)
$$

$$
Y^2 = \left\lvert\cos\varphi_s - \left(\frac{\pi}{2} - \varphi_s\right)\sin\varphi_s\right\rvert
$$

with $Y(0) = 1$ for the stationary bucket. The bucket spans $\phi_{min} \le \phi \le \phi_u$, where $\phi_{min} < 0$ is the other root of $G(\phi) = G(\phi_u)$ and is found numerically. Fig. 1 shows the separatrix below transition. Above transition, the phase-space portrait for $\varphi_s$ is the mirror image, $\phi \to -\phi$, of the portrait below transition for $\pi - \varphi_s$.

<figure>
<img src="/assets/notes_separatrix.svg" alt="Separatrices of the RF bucket for synchronous phases of 0, 15, 30 and 45 degrees, plotted as normalized energy deviation against phase deviation">
<figcaption>

**Fig. 1.** Separatrix below transition ($\eta < 0$) for $\varphi_s = 0^\circ$, $15^\circ$, $30^\circ$ and $45^\circ$. The energy deviation is normalized to the stationary-bucket half-height $\hat{w}_b(0)$. The filled dot is the stable fixed point, open circles are the unstable fixed points $\phi_u = \pi - 2\varphi_s$, and small dots are $\phi_{min}$.

</figcaption>
</figure>

## References

1. S. Y. Lee, *Accelerator Physics*, 4th ed. Singapore: World Scientific, 2019, doi: [10.1142/11111](https://doi.org/10.1142/11111).
2. T. P. Wangler, *RF Linear Accelerators*. Weinheim, Germany: Wiley-VCH, 2008, doi: [10.1002/9783527623426](https://doi.org/10.1002/9783527623426).
