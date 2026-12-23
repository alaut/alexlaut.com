---
title: 'Longitudinal Space Charge Impedance'
kind: 'note'
description: 'Wake function and impedance, the longitudinal space-charge impedance of a round beam, the space-charge and amplitude shifts of the incoherent synchrotron frequency, and the gap voltage inferred from a measured synchrotron frequency.'
series: 'Beam dynamics'
order: 3
updated: 2026-12-23
---

This note defines the longitudinal wake function and impedance, derives the space-charge impedance of a round beam in a round pipe, and adds the linearized induced voltage to the synchrotron equation of motion. It then combines the space-charge shift of the synchrotron frequency with its amplitude dependence and applies the sum to infer the gap voltage from a measured synchrotron frequency. The bunch profile is stationary, and the space-charge field is evaluated in the long-wavelength limit. Notation follows [Notation and Conventions](/notes/notation). Prerequisites are [Longitudinal Beam Dynamics](/notes/lbd) for the unperturbed motion and [The Space Charge Geometry Factor](/notes/g) for $g$. Standard treatments are given in [1]; sign and Fourier-transform conventions differ among references.

## Wake function and impedance

A point charge $q_1$ travels around the ring at speed $v = \beta_sc$, and a test charge $q_2$ follows on the same path with delay $\tau$. The longitudinal wake function is the field of $q_1$ integrated along the path of $q_2$ over one turn:

$$
W(\tau) = -\frac{1}{q_1}\int_0^{C}E_z\!\left(s,\ \frac{s}{v} + \tau\right)ds \tag{1}
$$

Here $E_z(s, t)$ is the longitudinal field excited by $q_1$, which passes position $s$ at time $s/v$, and $C = vT_s$ is the circumference. The test charge changes energy by $\Delta E_2 = -q_1q_2W(\tau)$, so $W > 0$ means energy loss. $W$ has units of volts per coulomb.

A bunch of $N_b$ particles of charge $q$ has line density $\lambda(\tau)$, the beam current in amperes, with $\int\lambda\,d\tau = qN_b$ and normalized profile $\rho(\tau) = \lambda(\tau)/(qN_b)$. By superposition, a particle at delay $\tau$ gains energy $qV_{ind}(\tau)$ per turn, with

$$
\begin{aligned}
V_{ind}(\tau) &= -\int_{-\infty}^{\infty}\lambda(\tau')\,W(\tau - \tau')\,d\tau'\\
&= -(\lambda * W)(\tau) .
\end{aligned}
\tag{2}
$$

This assumes that the bunch profile does not change during one turn and that the wake decays within one turn. With $\omega = 2\pi f$, the bunch spectrum and the impedance are the Fourier transforms

$$
\begin{aligned}
S(f) &= \int_{-\infty}^{\infty}\rho(\tau)\,e^{-j\omega\tau}\,d\tau\\
Z(f) &= \int_{-\infty}^{\infty}W(\tau)\,e^{-j\omega\tau}\,d\tau
\end{aligned}
\tag{3}
$$

with $S(0) = 1$. By the convolution theorem,

$$
V_{ind}(\tau) = -qN_b\int_{-\infty}^{\infty}SZ\,e^{j\omega\tau}\,df \tag{4}
$$

with $S = S(f)$ and $Z = Z(f)$.

Because $\rho$ and $W$ are real, $S(-f) = S^*(f)$ and $Z(-f) = Z^*(f)$. With $Z = R + jX$ and $S = S_r + jS_i$, the resistance $R$ and $S_r$ are even in $f$; the reactance $X$ and $S_i$ are odd.

If the bunch returns unchanged every turn and the wake persists for several turns, the beam current is periodic in $T_s$ and its spectrum is discrete at the revolution harmonics $f_n = n/T_s$:

$$
V_{ind}(\tau) = -\frac{qN_b}{T_s}\sum_n S(f_n)Z(f_n)e^{jn\omega_s\tau} \tag{5}
$$

where the sum runs over all integers $n$.

The space-charge field moves with the bunch and does not persist from turn to turn, so the single-turn form (4) suffices for it.

## Space-charge impedance

The derivation assumes:

- a round beam of radius $a$ with uniform transverse density, centered in a round, perfectly conducting pipe of radius $b$, both constant around the ring;
- all particles moving at the same speed $v = \beta_sc$;
- the long-wavelength limit: $\lambda$ changes little over a distance $b/\gamma_s$, so that $\omega b/(\beta_s\gamma_sc) \ll 1$ at all frequencies in the bunch spectrum.

In this limit the transverse field at each longitudinal position $z$ is the electrostatic field of the local line charge density $\lambda_z(z)$. Gauss's law with $\Phi(b) = 0$ gives the scalar potential

$$
\Phi(r, z) = \frac{\lambda_z(z)}{2\pi\epsilon_0}\,g(r) \tag{6}
$$

with the geometry factor

$$
g(r) = \begin{cases}
\frac{1}{2} + \ln\frac{b}{a} - \frac{r^2}{2a^2}, & r \le a\\[1.5ex]
\ln\frac{b}{r}, & a \le r \le b .
\end{cases}
\tag{7}
$$

The beam current adds the vector potential $A_z = \beta_s\Phi/c$. Because the fields depend on $z - vt$ only, $\partial/\partial t = -v\,\partial/\partial z$, and

$$
\begin{aligned}
E_z &= -\frac{\partial\Phi}{\partial z} - \frac{\partial A_z}{\partial t} = -\left(1 - \beta_s^2\right)\frac{\partial\Phi}{\partial z}\\
&= -\frac{g(r)}{2\pi\epsilon_0\gamma_s^2}\,\frac{\partial\lambda_z}{\partial z} .
\end{aligned}
\tag{8}
$$

The electric and magnetic contributions cancel except for a fraction $1/\gamma_s^2$. [The Space Charge Geometry Factor](/notes/g) derives $E_z$ from Faraday's law and gives $g$ for parabolic and Gaussian transverse profiles. References that write $4\pi\epsilon_0$ in place of $2\pi\epsilon_0$ use $g_0 = 2g$, which on axis is $g_0 = 1 + 2\ln(b/a)$. The average of (7) over the uniform beam is $\langle g\rangle = 1/4 + \ln(b/a)$.

A particle a distance $z$ ahead of the synchronous particle arrives earlier by $z/v$, so $z = -v\tau$, $\lambda_z = \lambda/v$, and $\partial\lambda_z/\partial z = -v^{-2}\,d\lambda/d\tau$. Integrating $E_z$ over the circumference $C = 2\pi R = vT_s$, with the impedance of free space $Z_0 = 1/(\epsilon_0c) \approx 376.73\ \Omega$ and $\omega_s = v/R$,

$$
\begin{aligned}
V_{sc}(\tau) &= CE_z = \frac{2\pi R\,g}{2\pi\epsilon_0\gamma_s^2v^2}\,\frac{d\lambda}{d\tau}\\
&= \frac{gZ_0}{\beta_s\gamma_s^2\omega_s}\,\frac{d\lambda}{d\tau} .
\end{aligned}
\tag{9}
$$

The head of the bunch ($\tau < 0$, $d\lambda/d\tau > 0$) gains energy and the tail loses it. The voltage acts on a particle at radius $r$ through $g(r)$. A particle with betatron motion samples a range of radii and responds to the average $\bar{g}$ over that motion ([The Effective Space Charge Geometry Factor](/notes/g_bar), [2], [3]). A single impedance requires one representative value, usually $g(0)$ or $\langle g\rangle$. A round Gaussian beam of rms sizes $\sigma_x = \sigma_y$ is often modeled as a uniform beam with $a = 2\sigma_x$, which has the same second moments.

Substituting $\lambda = \Lambda e^{j\omega\tau}$ and comparing with $V_{ind} = -Z\Lambda e^{j\omega\tau}$ gives the space-charge impedance

$$
\boxed{\frac{Z_{sc}}{n} = -j\,\frac{gZ_0}{\beta_s\gamma_s^2}}, \qquad n = \frac{\omega}{\omega_s} . \tag{10}
$$

$Z_{sc}$ is purely reactive, with $X < 0$ for $f > 0$ (capacitive in sign), and $Z_{sc}/n$ is independent of frequency within the long-wavelength limit. The limit fails near $\omega \approx \beta_s\gamma_sc/b$, above which $|Z_{sc}/n|$ decreases.

## Linearized induced voltage

Particles near the bunch center see an induced voltage that is approximately linear in $\tau$. In the integrand of (4),

$$
e^{j\omega\tau} = 1 + j\omega\tau + O\!\left((\omega\tau)^2\right) \tag{11}
$$

which holds when $|\omega\tau| \ll 1$ at all frequencies where $|S(f)Z(f)|$ is significant. For a bunch of rms length $\sigma_\tau$, $|S(f)|$ falls off above $f \approx 1/(2\pi\sigma_\tau)$, so the expansion applies to particles with $|\tau| \ll \sigma_\tau$.

For a particle oscillating as $\tau = \hat{\tau}\cos\Omega_st$, the [Jacobi–Anger expansion](https://en.wikipedia.org/wiki/Jacobi%E2%80%93Anger_expansion)

$$
e^{j\omega\hat{\tau}\cos\Omega_st} = \sum_{m=-\infty}^{\infty}j^mJ_m(\omega\hat{\tau})\,e^{jm\Omega_st} \tag{12}
$$

shows what the linear term omits. For $0 < z \ll \sqrt{|m| + 1}$ the Bessel functions are $J_m(z) \approx (z/2)^m/m!$ for $m \ge 0$, and $J_{-m} = (-1)^mJ_m$. Hence $J_0 \approx 1 - (\omega\hat{\tau})^2/4$, the dipole terms $m = \pm 1$ sum to $2jJ_1\cos\Omega_st \approx j\omega\tau$, and the harmonics $|m| \ge 2$ are of order $(\omega\hat{\tau})^2$ or smaller.

Defining the spectral moments

$$
\begin{aligned}
\mathcal{Z}_0 &= \int_{-\infty}^{\infty}S(f)\,Z(f)\,df\\
\mathcal{Z}_1 &= \int_{-\infty}^{\infty}j\omega\,S(f)\,Z(f)\,df
\end{aligned}
\tag{13}
$$

in units of $\Omega/\mathrm{s}$ and $\Omega/\mathrm{s}^2$, the induced voltage near the center is

$$
\boxed{V_{ind}(\tau) \approx -qN_b\left(\mathcal{Z}_0 + \mathcal{Z}_1\tau\right)} \tag{14}
$$

so $-qN_b\mathcal{Z}_0$ is the voltage at the bunch center and $-qN_b\mathcal{Z}_1$ its slope. The parity of $R$, $X$, $S_r$ and $S_i$ removes the odd parts of the integrands and leaves real moments:

$$
\begin{aligned}
\mathcal{Z}_0 &= \int_{-\infty}^{\infty}\left(S_rR - S_iX\right)df\\
\mathcal{Z}_1 &= -2\pi\int_{-\infty}^{\infty}f\left(S_iR + S_rX\right)df
\end{aligned}
\tag{15}
$$

For a bunch symmetric about its center, $S$ is real; then $\mathcal{Z}_0 = \int SR\,df$ depends only on the resistance and $\mathcal{Z}_1 = -2\pi\int fSX\,df$ only on the reactance.

For the space-charge impedance, $R = 0$ and $X = -(\omega/\omega_s)\,gZ_0/(\beta_s\gamma_s^2)$. With $\int\omega^2S\,df = -\rho''(0)$,

$$
\mathcal{Z}_0 = 0, \qquad \mathcal{Z}_1 = -\frac{gZ_0}{\beta_s\gamma_s^2\omega_s}\,\rho''(0) \tag{16}
$$

which agrees with differentiating (9) directly. For a parabolic profile of full length $L$,

$$
\rho(\tau) = \frac{3}{2L}\left(1 - \frac{4\tau^2}{L^2}\right), \qquad |\tau| \le \frac{L}{2} \tag{17}
$$

the curvature $\rho'' = -12/L^3$ is the same everywhere inside the bunch, so $V_{sc} = -qN_b\mathcal{Z}_1\tau$ holds exactly for $|\tau| \le L/2$, with

$$
\mathcal{Z}_1 = \frac{12\,gZ_0}{\beta_s\gamma_s^2\omega_sL^3} . \tag{18}
$$

The parabolic bunch has rms length $\sigma_\tau = L/(2\sqrt{5})$ ([Binomial Distribution](/notes/binomial)). For a Gaussian profile the linear form holds only near the center (Fig. 1).

<figure>
<img src="/assets/notes_sc_voltage.svg" alt="Line density and space-charge voltage across Gaussian and parabolic bunches of equal rms length, with the linear approximations at the bunch center">
<figcaption>

**Fig. 1.** Normalized line density $\rho$ (top) and its derivative (bottom) for Gaussian and parabolic bunches of equal rms length $\sigma_\tau$; the parabolic full length is $L = 2\sqrt{5}\,\sigma_\tau$. The lower panel is $V_{sc}$ in units of $qN_bgZ_0/(\beta_s\gamma_s^2\omega_s\sigma_\tau^2)$. Dashed lines are the linear approximation $-qN_b\mathcal{Z}_1\tau$.

</figcaption>
</figure>

## Equation of motion

Adding $V_{ind}$ to the RF voltage in the smooth approximation, with the RF waveform $F(\phi) = \sin(\varphi_s + \phi) - \sin\varphi_s$,

$$
\begin{aligned}
\dot{\tau} &= \kappa w\\
\dot{w} &= \frac{q}{T_s}\left[V_g\,F(h\omega_s\tau) + V_{ind}(\tau)\right]
\end{aligned}
\tag{19}
$$

and eliminating $w$,

$$
\begin{aligned}
\ddot{\tau} = \frac{\eta q}{\beta_s^2E_sT_s}\,\big[&V_g\,F(h\omega_s\tau)\\
&+ V_{ind}(\tau)\big] .
\end{aligned}
\tag{20}
$$

In terms of $\phi = h\omega_s\tau$ the coefficient becomes $h\omega_s\kappa q/T_s$, which equals $-\Omega_s^2/(V_g\cos\varphi_s)$ with $\Omega_s^2 = -h\omega_s^2\eta qV_g\cos\varphi_s/(2\pi\beta_s^2E_s)$. Hence

$$
\ddot{\phi} + \frac{\Omega_s^2}{\cos\varphi_s}\left[F(\phi) + \frac{V_{ind}}{V_g}\right] = 0 . \tag{21}
$$

Substituting the linearized induced voltage (14),

$$
\boxed{
\begin{aligned}
&\ddot{\phi} + \frac{\Omega_s^2}{\cos\varphi_s}\,\Big[F(\phi)\\
&\qquad - \frac{qN_b}{V_g}\Big(\mathcal{Z}_0 + \frac{\mathcal{Z}_1\phi}{h\omega_s}\Big)\Big] = 0
\end{aligned}
}
\tag{22}
$$

With $F(\phi) \approx \phi\cos\varphi_s$ this becomes $\ddot{\phi} + \Omega^2(\phi - \phi_0) = 0$, with

$$
\begin{aligned}
\Omega^2 &= \Omega_s^2\left(1 - \frac{qN_b\mathcal{Z}_1}{h\omega_sV_g\cos\varphi_s}\right)\\
\phi_0 &= \frac{\Omega_s^2}{\Omega^2}\,\frac{qN_b\mathcal{Z}_0}{V_g\cos\varphi_s} .
\end{aligned}
\tag{23}
$$

$\phi_0$ is the shift of the stable phase that replaces the energy lost to the resistive impedance; to first order it satisfies $V_gF(\phi_0) = qN_b\mathcal{Z}_0$. $\Omega$ is the incoherent synchrotron frequency of a particle near the center of a bunch whose profile is stationary. The induced voltage is treated as a fixed function of $\tau$, which is self-consistent only if the profile is matched to the combined RF and induced potential. The coherent frequency of a dipole oscillation of the whole bunch differs, because the induced voltage then moves with the bunch; it is not treated here.

For space charge alone, $V_{sc}' = -qN_b\mathcal{Z}_1$ is the slope of $V_{sc}$ at the bunch center, and $V_{rf}' = h\omega_sV_g\cos\varphi_s$ is the slope of the RF voltage. The small-amplitude frequency ratio from (23) is then

$$
\mu_{sc}^2 = \frac{\Omega^2}{\Omega_s^2} = 1 + \frac{V_{sc}'}{V_{rf}'} . \tag{24}
$$

For a parabolic bunch, (18) gives

$$
\begin{aligned}
V_{sc}' &= -\frac{12\,qN_b\,gZ_0}{\beta_s\gamma_s^2\omega_sL^3}\\
&= \frac{12\,qN_b}{\omega_sL^3}\operatorname{Im}\frac{Z_{sc}}{n} .
\end{aligned}
\tag{25}
$$

$V_{sc}' < 0$ for any bunch peaked at its center. Below transition ($\cos\varphi_s > 0$, $V_{rf}' > 0$) space charge lowers the synchrotron frequency, $\mu_{sc} < 1$; above transition it raises it. Because $V_{sc}$ is linear across a parabolic bunch, every particle in the bunch receives the same shift of $\Omega^2$, while the nonlinearity of the RF wave still spreads the frequencies with amplitude. For a Gaussian bunch $V_{sc}'$ varies along the bunch, and (24) holds only near its center.

## Amplitude and intensity

At zero intensity in a stationary bucket ($\varphi_s = 0$), a particle of phase amplitude $\hat{\phi}$ oscillates at the frequency ratio ([Longitudinal Beam Dynamics](/notes/lbd))

$$
\begin{gathered}
\mu_A = \frac{\pi}{2K(k)}, \qquad k = \sin\frac{\hat{\phi}}{2},\\
\mu_A = 1 - \frac{\hat{\phi}^2}{16} + O(\hat{\phi}^4)
\end{gathered}
\tag{26}
$$

where $K$ is the complete elliptic integral of the first kind. Inside a parabolic bunch $V_{sc} = V_{sc}'\tau$, and (21) with $\varphi_s = 0$ becomes

$$
\ddot{\phi} + \Omega_s^2\left(\sin\phi + \frac{V_{sc}'}{V_{rf}'}\,\phi\right) = 0 . \tag{27}
$$

The Lindstedt–Poincaré expansion of (27) gives $\Omega^2 = \Omega_s^2(1 + V_{sc}'/V_{rf}' - \hat{\phi}^2/8) + O(\hat{\phi}^4)$, with no term in $\hat{\phi}^2V_{sc}'/V_{rf}'$. To first order in $\hat{\phi}^2$ the amplitude and intensity contributions therefore add in $\Omega^2$:

$$
\begin{gathered}
\mu^2 \approx \mu_A^2 + \frac{V_{sc}'}{V_{rf}'},\\
\mu_A^2 \approx 1 - \frac{\hat{\phi}^2}{8} .
\end{gathered}
\tag{28}
$$

For $\hat{\phi} \le 0.8$ and $-0.4 \le V_{sc}'/V_{rf}' \le 0$, (28) agrees with $\mu^2$ from numerical integration of (27) to within $3\times10^{-4}$ when $\mu_A$ is the exact value (26), and to within $2\times10^{-3}$ with the quadratic $\mu_A^2$.

The average over a matched bunch uses the amplitude distribution, not the line density. For small-amplitude motion $\phi = \hat{\phi}\cos\Omega t$, and the oscillation phases of a matched bunch are uniformly distributed, so $\sigma_\phi^2 = \langle\hat{\phi}^2\rangle/2$ with $\sigma_\phi = h\omega_s\sigma_\tau$. Then

$$
\begin{gathered}
\langle\hat{\phi}^2\rangle = 2\sigma_\phi^2,\\
\langle\mu_A\rangle \approx 1 - \frac{\sigma_\phi^2}{8},\\
\langle\mu_A^2\rangle \approx 1 - \frac{\sigma_\phi^2}{4} .
\end{gathered}
\tag{29}
$$

## Gap voltage from the synchrotron frequency

At fixed $\varphi_s$, $\Omega_s^2 \propto V_g$. A measured mean $\langle\Omega^2\rangle$ interpreted with the small-amplitude, zero-intensity formula for $\Omega_s$ therefore yields the apparent voltage $V_{app} = V_g\langle\mu^2\rangle$. With (28) and $V_gV_{sc}'/V_{rf}' = V_{sc}'/(h\omega_s\cos\varphi_s)$,

$$
\boxed{V_g = \frac{1}{\langle\mu_A^2\rangle}\left[V_{app} - \frac{V_{sc}'}{h\omega_s\cos\varphi_s}\right]} \tag{30}
$$

At zero intensity this reduces to $V_g = V_{app}/\langle\mu_A^2\rangle$, which to first order equals $V_{app}/\langle\mu_A\rangle^2$. Below transition space charge lowers the apparent voltage, and the correction raises the inferred $V_g$; above transition the signs reverse. The amplitude factor (29) uses the $\varphi_s = 0$ expansion; for an accelerating bucket $\langle\mu_A^2\rangle$ follows from the numerical $\mu(\hat{\phi})$ of [Longitudinal Beam Dynamics](/notes/lbd). [sylt: Space-Charge Voltage](/sylt/sc) compares (30) with the estimate implemented in sylt.

## References

1. A. W. Chao, *Physics of Collective Beam Instabilities in High Energy Accelerators*. New York, NY, USA: Wiley, 1993.
2. A. J. Laut and A. Lasheen, "Influence of transverse motion on longitudinal space charge in the CERN PS," in *Proc. 64th ICFA Adv. Beam Dyn. Workshop High-Intensity High-Brightness Hadron Beams (HB2021)*, Batavia, IL, USA, 2021, pp. 83–88, doi: [10.18429/JACoW-HB2021-MOP13](https://doi.org/10.18429/JACoW-HB2021-MOP13).
3. A. J. Laut, "Longitudinal space charge modeling in the CERN PS," M.S. thesis, Université Paris-Saclay, France, 2021, CERN-THESIS-2021-276. [Online]. Available: [repository.cern/records/msatz-yn239](https://repository.cern/records/msatz-yn239)
