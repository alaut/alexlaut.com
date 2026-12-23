---
title: 'Single Particle Motion'
kind: 'sub'
date: 2021-12-02
parent: 'sylt'
---

This page summarizes the longitudinal equations of motion that sylt integrates and the dependence of the synchrotron frequency on oscillation amplitude. [Longitudinal Beam Dynamics](/notes/lbd) gives the full derivation, the separatrix and the bucket height. Quantities are in SI units; with energies in electronvolts, $q$ is the charge number. The subscript $s$ denotes the synchronous particle.

## Equations of motion

A particle is described by its arrival time and energy relative to the synchronous particle,

$$
\tau = t - t_s, \qquad w = W - W_s ,
$$

so that $\tau > 0$ means the particle arrives late. On each passage through an RF gap of peak voltage $V_g$ it gains

$$
\Delta W = qV_g\sin\varphi, \qquad \varphi = h\omega_s t ,
$$

where $h$ is the harmonic number and $\omega_s = 2\pi/T_s$ is the angular revolution frequency of the synchronous particle. Spreading the kick over one revolution period $T_s$ gives the smoothed rate

$$
\dot{w} = \frac{qV_g}{T_s}\left(\sin\varphi - \sin\varphi_s\right) ,
$$

which holds when one synchrotron oscillation spans many turns, $\Omega_s \ll \omega_s$.

The revolution period depends on momentum through the path length $C$ and the speed $\beta c$:

$$
\frac{dT}{T} = \frac{dC}{C} - \frac{d\beta}{\beta} .
$$

With the momentum compaction $\alpha_c = (dC/C)/(dp/p)$ and $d\beta/\beta = \gamma^{-2}\,dp/p$,

$$
\frac{dT}{T} = \eta\,\frac{dp}{p}, \qquad \eta = \alpha_c - \frac{1}{\gamma^2} ,
$$

where $\eta$ is the slip factor. Since $dp/p = \beta^{-2}\,dE/E$, a particle with energy offset $w$ arrives later by $\eta T_sw/(\beta_s^2E_s)$ on each turn. The equations of motion are

$$
\boxed{\dot{\tau} = \kappa w, \qquad \dot{w} = \frac{qV_g}{T_s}\,g(\phi)}
$$

with

$$
\begin{gathered}
\kappa = \frac{\eta}{\beta_s^2E_s}, \qquad \phi = \varphi - \varphi_s = h\omega_s\tau, \\
g(\phi) = \sin(\varphi_s + \phi) - \sin\varphi_s .
\end{gathered}
$$

Here $g(\phi)$ is the RF waveform; the space-charge geometry factor $g$ on the [space charge](/sylt/sc) page is a different quantity.

## Synchrotron frequency

For $|\phi| \ll 1$, $g(\phi) \approx \phi\cos\varphi_s = h\omega_s\tau\cos\varphi_s$. Differentiating $\dot{\tau}$, substituting $\dot{w}$ and using $T_s = 2\pi/\omega_s$ gives

$$
\begin{gathered}
\ddot{\tau} + \Omega_s^2\tau = 0, \\
\Omega_s^2 = -\frac{h\omega_s^2\eta\,qV_g\cos\varphi_s}{2\pi\beta_s^2E_s} .
\end{gathered}
$$

The motion is stable when $\Omega_s^2 > 0$, that is $\eta\cos\varphi_s < 0$: $0 \le \varphi_s < \pi/2$ below transition ($\eta < 0$) and $\pi/2 < \varphi_s \le \pi$ above it. A particle of amplitude $\hat{\tau}$ follows the upright ellipse

$$
\begin{gathered}
\tau = \hat{\tau}\cos\Omega_st, \qquad w = \hat{w}\sin\Omega_st, \\
\hat{w} = -\frac{\Omega_s\hat{\tau}}{\kappa} .
\end{gathered}
$$

## Hamiltonian

The equations of motion follow from $\dot{\tau} = \partial H/\partial w$ and $\dot{w} = -\partial H/\partial\tau$ with

$$
H(\tau, w) = \frac{1}{2}\kappa w^2 - \frac{q}{T_s}\int_0^\tau V(\tau')\,d\tau' ,
$$

where $V(\tau) = V_g\,g(\phi)$ is the voltage relative to that seen by the synchronous particle. Any other voltage, such as the space-charge voltage, adds to $V$. In the phase coordinate,

$$
H(\phi, w) = \frac{1}{2}\kappa w^2 - \frac{qV_g}{2\pi h}\,G(\phi) ,
$$

$$
\begin{aligned}
G(\phi) &= \int_0^\phi g\,d\phi' \\
&= \cos\varphi_s - \cos(\varphi_s + \phi) \\
&\quad - \phi\sin\varphi_s .
\end{aligned}
$$

## Synchrotron frequency spread

$H$ is conserved. At a turning point $\hat{\phi}$ of the phase oscillation $w = 0$, so $H = -(qV_g/2\pi h)\,G(\hat{\phi})$ and

$$
w^2 = \frac{qV_g}{\pi h\kappa}\left[G(\phi) - G(\hat{\phi})\right] .
$$

With $\dot{\phi} = h\omega_s\kappa w$ and the expression for $\Omega_s^2$,

$$
\begin{gathered}
\dot{\phi}^2 = 2\Omega_s^2\left[W(\hat{\phi}) - W(\phi)\right], \\
W(\phi) = \frac{G(\phi)}{\cos\varphi_s} .
\end{gathered}
$$

The oscillation period is $\oint d\phi/|\dot{\phi}|$, so the synchrotron frequency normalized to its small-amplitude value is

$$
\begin{aligned}
\mu = \frac{\Omega}{\Omega_s} &= \frac{2\pi}{\Omega_s}\left[\oint\frac{d\phi}{|\dot{\phi}|}\right]^{-1} \\
&= 2\pi\left[\oint\frac{d\phi}{\sqrt{2\,\Delta W}}\right]^{-1}, \\
\Delta W &= W(\hat{\phi}) - W(\phi) .
\end{aligned}
$$

In a stationary bucket, $\varphi_s = 0$, $W(\phi) = 1 - \cos\phi$ and the orbit is symmetric about $\phi = 0$. The substitution $\sin(\phi/2) = k\sin\theta$ reduces the integral to the complete elliptic integral of the first kind $K(k)$:

$$
\mu = \frac{\pi}{2K(k)}, \qquad k = \sin\frac{\hat{\phi}}{2} ,
$$

$$
\mu = 1 - \frac{\hat{\phi}^2}{16} + O(\hat{\phi}^4) .
$$

The frequency falls with amplitude and reaches zero at the separatrix, $\hat{\phi} = \pi$ (Fig. 1). The particles of a bunch therefore oscillate at a spread of frequencies set by their amplitude distribution. For $\varphi_s \ne 0$ the orbit is asymmetric and $\mu$ follows from numerical quadrature of the integral above.

<figure>
<img src="/assets/sylt/tune_spread.svg" alt="Normalized synchrotron frequency against phase amplitude in a stationary bucket, exact and quadratic approximation">
<figcaption>

**Fig. 1.** Normalized synchrotron frequency $\mu = \Omega/\Omega_s$ against phase amplitude $\hat{\phi}$ in a stationary bucket ($\varphi_s = 0$): exact result $\pi/2K(k)$ and the quadratic approximation. From [sylt_figures.py](https://github.com/alaut/alexlaut.com/blob/master/scripts/sylt_figures.py).

</figcaption>
</figure>
