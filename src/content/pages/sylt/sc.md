---
title: 'Space Charge'
kind: 'sub'
date: 2021-12-02
parent: 'sylt'
---

This page gives the space-charge voltage that sylt adds to the RF voltage, its effect on the synchrotron frequency, and the correction it requires when the gap voltage is inferred from a measured synchrotron frequency. [Longitudinal Space Charge Impedance](/notes/sc) derives the impedance and [The Space Charge Geometry Factor](/g) derives $g$. Notation follows [single-particle motion](/sylt/spm). Signals vary as $e^{j\omega\tau}$, with $j$ the imaginary unit.

## Space-charge voltage

For a beam in a perfectly conducting round pipe, in the long-wavelength limit where the line density changes little over a distance $b/\gamma_s$ ($b$ is the pipe radius), the space-charge impedance per revolution harmonic is

$$
\frac{Z_{sc}}{n} = -j\,\frac{gZ_0}{\beta_s\gamma_s^2}, \qquad n = \frac{\omega}{\omega_s} ,
$$

where $g$ is the geometry factor and $Z_0 \approx 376.7\ \Omega$ is the impedance of free space. A beam current $\lambda(\tau)$, the line density in time in amperes, induces the voltage

$$
V_{sc}(\tau) = \frac{j}{\omega_s}\,\frac{Z_{sc}}{n}\,\frac{d\lambda}{d\tau} = \frac{gZ_0}{\beta_s\gamma_s^2\omega_s}\,\frac{d\lambda}{d\tau} .
$$

This follows from $V(\omega) = -Z(\omega)\Lambda(\omega)$ for a current component $\Lambda e^{j\omega\tau}$, since $d/d\tau$ multiplies it by $j\omega = jn\omega_s$. The head of the bunch, where $d\lambda/d\tau > 0$, gains energy and the tail loses it. The gradient is

$$
V_{sc}'(\tau) = \frac{gZ_0}{\beta_s\gamma_s^2\omega_s}\,\frac{d^2\lambda}{d\tau^2} .
$$

## Synchrotron frequency shift

Linearizing the total voltage $V = V_{rf} + V_{sc}$ about the bunch center gives $\ddot{\tau} = \kappa(q/T_s)V'\tau$, so the small-amplitude synchrotron frequency is

$$
\begin{gathered}
\Omega^2 = -\frac{\eta}{\beta_s^2E_s}\,\frac{q}{T_s}\left(V_{rf}' + V_{sc}'\right), \\
V_{rf}' = h\omega_sV_g\cos\varphi_s .
\end{gathered}
$$

Relative to its zero-intensity value $\Omega_s$,

$$
\mu_{sc} = \frac{\Omega}{\Omega_s} = \sqrt{1 + \frac{V_{sc}'}{V_{rf}'}} .
$$

A parabolic bunch of charge $Q$ and full length $L$,

$$
\lambda(\tau) = \frac{3Q}{2L}\left(1 - \frac{4\tau^2}{L^2}\right), \qquad |\tau| \le \frac{L}{2} ,
$$

has $\lambda'' = -12Q/L^3$ everywhere inside the bunch, so

$$
V_{sc}' = -\frac{12\,QgZ_0}{\beta_s\gamma_s^2\omega_sL^3} .
$$

$V_{sc}$ is then linear across the whole bunch, and every particle sees the same shift. Below transition ($\cos\varphi_s > 0$, $V_{rf}' > 0$) space charge lowers the synchrotron frequency, $\mu_{sc} < 1$; above transition it raises it. The result applies to the incoherent motion of particles in a bunch whose profile stays fixed; it does not describe coherent oscillations of the bunch as a whole. For a Gaussian bunch $V_{sc}'$ varies along the bunch, and the linear result holds only near its center ([notes](/notes/sc)).

## Amplitude and intensity

The nonlinearity of the RF wave lowers the frequency with amplitude: in a stationary bucket ($\varphi_s = 0$), $\mu_A \approx 1 - \hat{\phi}^2/16$ ([single-particle motion](/sylt/spm)). For a parabolic bunch the space-charge gradient is constant, so to first order in $\hat{\phi}^2$ and in intensity the two contributions add in $\Omega^2$:

$$
\mu^2 \approx \mu_A^2 + \frac{V_{sc}'}{V_{rf}'}, \qquad \mu_A^2 \approx 1 - \frac{\hat{\phi}^2}{8} .
$$

Numerical integration of $\ddot{\phi} = -(\sin\phi + c\,\phi)\,\Omega_s^2$ confirms this sum to within $3\times10^{-3}$ for $\hat{\phi} \le 0.8$ and $c = V_{sc}'/V_{rf}'$ down to $-0.4$.

The average over a matched bunch uses the amplitude distribution, not the line density. For small-amplitude motion $\phi = \hat{\phi}\cos\Omega t$ with uniformly distributed phase, so $\langle\hat{\phi}^2\rangle = 2\sigma_\phi^2$, where $\sigma_\phi = h\omega_s\sigma_\tau$ is the rms bunch length in RF phase. Then

$$
\langle\mu_A\rangle \approx 1 - \frac{\sigma_\phi^2}{8}, \qquad \langle\mu_A^2\rangle \approx 1 - \frac{\sigma_\phi^2}{4} ,
$$

and a parabolic bunch has $\sigma_\tau = L/(2\sqrt{5})$.

## Gap voltage from the synchrotron frequency

Since $\Omega_s^2 \propto V_g$, a measured mean $\langle\Omega^2\rangle$ interpreted with the zero-amplitude, zero-intensity formula yields an apparent voltage $V_{app} = V_g\langle\mu^2\rangle$. With the sum above, and $V_gV_{sc}'/V_{rf}' = V_{sc}'/(h\omega_s\cos\varphi_s)$,

$$
\boxed{V_g = \frac{1}{\langle\mu_A^2\rangle}\left[V_{app} - \frac{V_{sc}'}{h\omega_s\cos\varphi_s}\right]}
$$

At zero intensity this reduces to $V_g = V_{app}/\langle\mu_A^2\rangle$, which to first order equals $V_{app}/\langle\mu_A\rangle^2$. Below transition $V_{sc}' < 0$, so space charge lowers the apparent voltage and the correction raises the inferred $V_g$. The amplitude factor uses the $\varphi_s = 0$ expansion; for an accelerating bucket $\langle\mu_A^2\rangle$ follows from the numerical $\mu(\hat{\phi})$.
