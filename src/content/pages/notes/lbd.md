---
title: 'Longitudinal Beam Dynamics'
kind: 'note'
date: 2021-11-26
updated: 2026-12-23
description: 'Equations of motion, Hamiltonian, synchrotron frequency at small and finite amplitude, and RF bucket for a particle in a synchrotron with a single-harmonic RF system.'
series: 'Beam dynamics'
order: 2
---

This note derives the longitudinal equations of motion of a charged particle in a synchrotron with a single-harmonic RF system, the Hamiltonian, the synchrotron frequency at small and finite amplitude, and the separatrix that bounds stable motion. It assumes one RF kick per turn, first order in the momentum deviation, and parameters that change little over a synchrotron period. The results are standard [1]. Notation follows [Notation and Conventions](/notes/notation); with energies in electronvolts, $q$ is the charge number.

## Coordinates

Each particle is described relative to the synchronous particle, which crosses the RF gap at the same phase $\varphi_s$ on every turn:

$$
\tau = t - t_s \qquad \phi = \varphi - \varphi_s = h\omega_s\tau
\tag{1}
$$

$$
w = E - E_s \qquad \delta = \frac{p - p_s}{p_s}
\tag{2}
$$

Here $t$ is the time at which the particle crosses the RF gap, so $\tau > 0$ means that it arrives late. $\varphi = h\omega_s t$ is the RF phase at that crossing, $h$ the harmonic number, and $\omega_s = 2\pi/T_s$ the angular revolution frequency of the synchronous particle, whose revolution period is $T_s$. $E$ is the total energy and $p$ the momentum. $\beta_s$, $\gamma_s$ and $E_s$ are the relativistic factors and total energy of the synchronous particle.

## Energy gain

A particle of charge $q$ that crosses the gap at RF phase $\varphi$ gains, per turn,

$$
\Delta E = qV_g\sin\varphi
\tag{3}
$$

where $V_g$ is the peak voltage summed over all cavities, including the transit-time factor. The phase origin is the rising zero crossing of the RF wave. Linac texts measure phase from the crest and write the same result as the Panofsky equation, with $\cos\varphi$ in place of $\sin\varphi$ [2]; the two phases differ by $\pi/2$. The synchronous particle gains $\Delta E_s = qV_g\sin\varphi_s$, the energy required by the magnetic ramp; without acceleration, $\sin\varphi_s = 0$. Relative to the synchronous particle,

$$
\begin{aligned}
\Delta w &= qV_g\,F(\phi)\\
F(\phi) &= \sin(\varphi_s + \phi) - \sin\varphi_s .
\end{aligned}
\tag{4}
$$

When the phase changes little from one turn to the next, the kick can be spread uniformly over the revolution period (smooth approximation):

$$
\dot{w} \approx \frac{\Delta w}{T_s} = \frac{qV_g}{T_s}\,F(\phi) .
\tag{5}
$$

This requires $\Omega_sT_s \ll 1$, with the synchrotron frequency $\Omega_s$ of (18).

## Phase slip

The revolution period is $T = C/v$ for a path of length $C$ traversed at speed $v$. To first order in $\delta$,

$$
\begin{aligned}
\frac{dT}{T} &= \frac{dC}{C} - \frac{dv}{v}\\
&= \left(\alpha_c - \frac{1}{\gamma_s^2}\right)\delta = \eta\,\delta
\end{aligned}
\tag{6}
$$

where $\alpha_c = (dC/C)/\delta$ is the momentum compaction factor and $dv/v = \delta/\gamma_s^2$. The phase-slip factor

$$
\eta = \alpha_c - \frac{1}{\gamma_s^2} = \frac{1}{\gamma_t^2} - \frac{1}{\gamma_s^2}
\tag{7}
$$

defines the transition gamma $\gamma_t = \alpha_c^{-1/2}$. Below transition ($\gamma_s < \gamma_t$), $\eta < 0$ and a particle with excess energy arrives early; above transition, $\eta > 0$ and it arrives late. Since $E\,dE = c^2p\,dp$, the momentum and energy deviations are related by $\delta = w/(\beta_s^2E_s)$, and the arrival time changes per turn by

$$
\Delta\tau = \eta T_s\delta = \kappa T_s w, \qquad \kappa = \frac{\eta}{\beta_s^2E_s} .
\tag{8}
$$

Terms of order $\delta^2$, including higher-order momentum compaction, are neglected.

## Equations of motion

In the smooth approximation the motion obeys

$$
\boxed{\dot{\tau} = \kappa w \qquad \dot{w} = \frac{q}{T_s}V(\tau)}
\tag{9}
$$

with $V(\tau) = V_gF(h\omega_s\tau)$, the voltage relative to that seen by the synchronous particle. Any other voltage per turn, such as the space-charge voltage, adds to $V$. A tracking code applies the same physics once per turn as a kick followed by a drift,

$$
\begin{aligned}
w_{i+1} &= w_i + qV(\tau_i)\\
\tau_{i+1} &= \tau_i + \kappa T_s w_{i+1}
\end{aligned}
\tag{10}
$$

where $i$ counts turns. Each line is a shear of unit Jacobian, so the map preserves phase-space area; [sylt: Longitudinal Tracking](/sylt/spm) documents one implementation. If $E_s$, $\eta$ or $V_g$ vary, they are updated every turn; the continuous equations assume that they change little over one synchrotron period (adiabatic condition).

## Hamiltonian

The equations of motion follow from $\dot{\tau} = \partial H/\partial w$ and $\dot{w} = -\partial H/\partial\tau$ with

$$
\boxed{H(\tau, w) = \frac{1}{2}\kappa w^2 - \frac{q}{T_s}\int_0^\tau V(\tau')\,d\tau'}
\tag{11}
$$

$H$ is a constant of the motion when the parameters are constant. Expanding $\sin(\varphi_s + \phi)$,

$$
\begin{aligned}
F(\phi) &= \cos\varphi_s\sin\phi\\
&\quad + \sin\varphi_s\,(\cos\phi - 1)
\end{aligned}
\tag{12}
$$

and integrating from $0$ to $\phi$,

$$
\begin{aligned}
G(\phi) &= \int_0^\phi F(\phi')\,d\phi'\\
&= \cos\varphi_s\,(1 - \cos\phi)\\
&\quad + \sin\varphi_s\,(\sin\phi - \phi) .
\end{aligned}
\tag{13}
$$

With $d\tau = d\phi/(h\omega_s)$ and $h\omega_sT_s = 2\pi h$, the Hamiltonian becomes

$$
H(\phi, w) = \frac{1}{2}\kappa w^2 - \frac{qV_g}{2\pi h}\,G(\phi) .
\tag{14}
$$

For several RF systems with harmonics $h_\ell$ and voltages $V_\ell$,

$$
\begin{aligned}
V(\tau) = \sum_\ell V_\ell\Big[&\sin(h_\ell\omega_s\tau + \varphi_{s,\ell})\\
&- \sin\varphi_{s,\ell}\Big]
\end{aligned}
\tag{15}
$$

where $\varphi_{s,\ell}$ is the phase of system $\ell$ at the synchronous particle and $q\sum_\ell V_\ell\sin\varphi_{s,\ell} = \Delta E_s$. The potential term of $H$ is then the sum over $\ell$ of $qV_\ell G_\ell/(2\pi h_\ell)$, where $G_\ell$ is $G$ evaluated with $\varphi_{s,\ell}$ at the phase $h_\ell\omega_s\tau$.

## Small-amplitude oscillations

For $|\phi| \ll 1$, $F(\phi) \approx \phi\cos\varphi_s = h\omega_s\tau\cos\varphi_s$. Differentiating $\dot{\tau} = \kappa w$ and substituting $\dot{w}$ gives

$$
\ddot{\tau} = \frac{\kappa qV_gh\omega_s\cos\varphi_s}{T_s}\,\tau
\tag{16}
$$

so that

$$
\ddot{\tau} + \Omega_s^2\tau = 0 \qquad \ddot{w} + \Omega_s^2w = 0
\tag{17}
$$

with the small-amplitude synchrotron frequency

$$
\boxed{\Omega_s^2 = -\frac{h\omega_s^2\eta\,qV_g\cos\varphi_s}{2\pi\beta_s^2E_s}}
\tag{18}
$$

The motion is stable when $\Omega_s^2 > 0$, that is, when $\eta\cos\varphi_s < 0$. For acceleration ($\sin\varphi_s > 0$) this requires $0 < \varphi_s < \pi/2$ below transition and $\pi/2 < \varphi_s < \pi$ above it. The solution

$$
\tau = \hat{\tau}\cos\Omega_st \qquad w = \hat{w}\sin\Omega_st
\tag{19}
$$

with $\hat{w} = -\Omega_s\hat{\tau}/\kappa$, traces an upright ellipse in $(\tau, w)$. At larger amplitude the RF wave is no longer linear and the frequency decreases as in (26).

## Fixed points and separatrix

The fixed points have $w = 0$ and $F(\phi) = 0$. When $\eta\cos\varphi_s < 0$, $\phi = 0$ is stable and $\phi_u = \pi - 2\varphi_s$ is unstable. The separatrix is the level curve of $H$ through the unstable point, $H(\phi, w) = H(\phi_u, 0)$:

$$
w^2 = \frac{qV_g}{\pi h\kappa}\left[G(\phi) - G(\phi_u)\right]
\tag{20}
$$

$$
G(\phi_u) = 2\cos\varphi_s - (\pi - 2\varphi_s)\sin\varphi_s
\tag{21}
$$

Trajectories inside the separatrix (the RF bucket) are closed; outside it the phase slips without bound. Evaluating at $\phi = 0$, where $G = 0$, gives the bucket half-height

$$
\hat{w}_b(\varphi_s) = \beta_s\sqrt{\frac{2qV_gE_s}{\pi h\lvert\eta\rvert}}\;Y(\varphi_s)
\tag{22}
$$

$$
Y^2 = \left\lvert\cos\varphi_s - \left(\frac{\pi}{2} - \varphi_s\right)\sin\varphi_s\right\rvert
\tag{23}
$$

with $Y(0) = 1$ for the stationary bucket. The bucket spans $\phi_{min} \le \phi \le \phi_u$, where $\phi_{min} < 0$ is the other root of $G(\phi) = G(\phi_u)$ and is found numerically. Fig. 1 shows the separatrix below transition. Above transition, the phase-space portrait for $\varphi_s$ is the mirror image, $\phi \to -\phi$, of the portrait below transition for $\pi - \varphi_s$.

<figure>
<img src="/assets/notes_separatrix.svg" alt="Separatrices of the RF bucket for synchronous phases of 0, 15, 30 and 45 degrees, plotted as normalized energy deviation against phase deviation">
<figcaption>

**Fig. 1.** Separatrix below transition ($\eta < 0$) for $\varphi_s = 0^\circ$, $15^\circ$, $30^\circ$ and $45^\circ$. The energy deviation is normalized to the stationary-bucket half-height $\hat{w}_b(0)$. The filled dot is the stable fixed point, open circles are the unstable fixed points $\phi_u = \pi - 2\varphi_s$, and small dots are $\phi_{min}$.

</figcaption>
</figure>

## Amplitude-dependent synchrotron frequency

Replacing $\phi_u$ by a turning point $\hat{\phi}$, where $w = 0$, in (20) gives the orbit of phase amplitude $\hat{\phi}$. With $\dot{\phi} = h\omega_s\kappa w$ and (18),

$$
\begin{gathered}
\dot{\phi}^2 = 2\Omega_s^2\left[U(\hat{\phi}) - U(\phi)\right], \\
U(\phi) = \frac{G(\phi)}{\cos\varphi_s} .
\end{gathered}
\tag{24}
$$

The oscillation period is $\oint d\phi/|\dot{\phi}|$, so the synchrotron frequency normalized to its small-amplitude value is

$$
\begin{aligned}
\mu = \frac{\Omega}{\Omega_s} &= \frac{2\pi}{\Omega_s}\left[\oint\frac{d\phi}{|\dot{\phi}|}\right]^{-1} \\
&= 2\pi\left[\oint\frac{d\phi}{\sqrt{2\,\Delta U}}\right]^{-1}, \\
\Delta U &= U(\hat{\phi}) - U(\phi) .
\end{aligned}
\tag{25}
$$

In a stationary bucket, $\varphi_s = 0$ below transition or $\varphi_s = \pi$ above it, $U(\phi) = 1 - \cos\phi$ and the orbit is symmetric about $\phi = 0$. The substitution $\sin(\phi/2) = k\sin\theta$ reduces the integral to $4K(k)$, where $K$ is the complete elliptic integral of the first kind [3]:

$$
\mu = \frac{\pi}{2K(k)}, \qquad k = \sin\frac{\hat{\phi}}{2}
\tag{26}
$$

$$
\mu = 1 - \frac{\hat{\phi}^2}{16} + O(\hat{\phi}^4)
\tag{27}
$$

The frequency falls with amplitude and reaches zero at the separatrix, $\hat{\phi} = \pi$ (Fig. 2). The particles of a bunch therefore oscillate at a spread of frequencies set by their amplitude distribution. For $\sin\varphi_s \ne 0$ the orbit is asymmetric, and $\mu$ follows from numerical quadrature of (25).

<figure>
<img src="/assets/sylt/tune_spread.svg" alt="Normalized synchrotron frequency against phase amplitude in a stationary bucket, exact and quadratic approximation">
<figcaption>

**Fig. 2.** Normalized synchrotron frequency $\mu = \Omega/\Omega_s$ against phase amplitude $\hat{\phi}$ in a stationary bucket ($\varphi_s = 0$): exact result (26) and the quadratic approximation $1 - \hat{\phi}^2/16$.

</figcaption>
</figure>

## References

1. S. Y. Lee, *Accelerator Physics*, 4th ed. Singapore: World Scientific, 2019, doi: [10.1142/11111](https://doi.org/10.1142/11111).
2. T. P. Wangler, *RF Linear Accelerators*, 2nd ed. Weinheim, Germany: Wiley-VCH, 2008, doi: [10.1002/9783527623426](https://doi.org/10.1002/9783527623426).
3. F. W. J. Olver *et al.*, Eds., *NIST Digital Library of Mathematical Functions*, ch. 19. [Online]. Available: [https://dlmf.nist.gov/19](https://dlmf.nist.gov/19)
