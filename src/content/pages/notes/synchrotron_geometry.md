---
title: 'Rounded Regular Polygon'
kind: 'note'
date: 2021-03-07
description: 'Closed-form polar equation of a synchrotron reference orbit composed of n identical bends and n identical drifts.'
series: 'Geometry'
order: 1
updated: 2026-12-23
---

This note derives the polar equation $r(\phi)$ of the closed reference orbit of a synchrotron with $n$ identical bending magnets separated by $n$ identical straight sections. The orbit is a regular polygon with rounded corners (Fig. 1).

## Assumptions and parameters

The derivation assumes the following.

- The reference orbit is planar and closed.
- Each bending magnet has a uniform field with hard edges, so the orbit inside it is a circular arc of radius $\rho$. All magnets deflect the beam by the same angle.
- Each straight section (drift) has length $L$ and does not deflect the reference orbit; quadrupoles, if present, are centred on it.
- The origin $O$ is the centre of symmetry of the ring, and $n \ge 3$. The case $n = 2$ is treated under limiting cases.

The total deflection is $2\pi$, so each bend deflects the beam by the sector angle

$$
\alpha = \frac{2\pi}{n}, \tag{1}
$$

which is also the angle that one period (one drift and one bend) subtends at $O$. The circumference $C$, composed of $n$ arcs and $n$ drifts, defines the mean radius $R$ through

$$
C = 2\pi R = 2\pi\rho + nL. \tag{2}
$$

From (1) and (2), the drift length for $0 \le \rho \le R$ is

$$
L = \frac{2\pi(R-\rho)}{n} = \alpha(R-\rho). \tag{3}
$$

The bends occupy the fraction $\rho/R$ of the circumference. The shape depends only on $n$ and $\rho/R$; $R$ sets the scale.

<figure>
<img src="/assets/geom_ring.svg" alt="Rounded pentagon orbit with shaded bends, its circumscribed pentagon, the mean-radius circle, and one sector divided into drift angle gamma and bend angle beta">
<figcaption>

**Fig. 1.** Reference orbit (copper) for $n = 5$ and $\rho/R = 0.5$, computed from (10) and (12). Shaded arcs mark the bending magnets. Dashed: circumscribed regular pentagon. Dotted: circle of mean radius $R$. One sector of angle $\alpha$ is divided into the drift angle $\gamma$ and the bend angle $\beta$.

</figcaption>
</figure>

## Corner construction

Extending two adjacent drifts until they intersect gives the circumscribed regular $n$-gon (dashed in Fig. 1), whose interior angle at the vertex $V$ is $\pi - \alpha$. The bend arc, with centre $Q$, is tangent to the two drifts at $T$ and $T'$ (Fig. 2). The quadrilateral $QTVT'$ is a right kite: $QT = QT' = \rho$, $VT = VT' = b$, and the angles at $T$ and $T'$ are right angles. Its angles sum to $2\pi$, so $\angle TQT' = \alpha$. The diagonal $QV$ bisects this angle, and the right triangle $QTV$ gives

$$
b = \rho\tan\frac{\alpha}{2}. \tag{4}
$$

The chord $s = TT'$ yields (4) as well: the law of cosines in triangle $QTT'$ gives $s^2 = 2\rho^2(1-\cos\alpha)$, and the law of sines in triangle $VTT'$ gives $b = s\sin(\alpha/2)/\sin\alpha$.

<figure>
<img src="/assets/geom_corner.svg" alt="Corner construction: drift from M to T, bend arc from T to T-prime about centre Q, right kite Q T V T-prime, and spokes h, g and k from the ring centre O">
<figcaption>

**Fig. 2.** Corner construction for the ring of Fig. 1. Copper: drift $MT$ and bend $TT'$. Blue: the right kite $QTVT'$ with sides $\rho$ and $b$, and the spokes from $O$ to the drift midpoint $M$ (length $h$), the drift end $T$ (length $g$), and the bend centre $Q$ (length $k$). $Q$ lies on the bisector $OV$.

</figcaption>
</figure>

Let $M$ be the midpoint of a drift. The minor spoke $h = OM$ is the apothem of the circumscribed $n$-gon, whose side length is $L + 2b$:

$$
\begin{aligned}
h &= \frac{b + L/2}{\tan(\alpha/2)}\\
&= \rho + \frac{L}{2\tan(\alpha/2)}.
\end{aligned} \tag{5}
$$

The major spoke $g = OT$ ends at the downstream end of the drift:

$$
g = \sqrt{h^2 + \left(\frac{L}{2}\right)^2}. \tag{6}
$$

The drift subtends the angle $\gamma$ at $O$, and the bend subtends the remainder $\beta$ of the sector:

$$
\begin{aligned}
\gamma &= 2\arctan\frac{L}{2h},\\
\beta &= \alpha - \gamma.
\end{aligned} \tag{7}
$$

The bend centre $Q$ lies on the bisector $OV$ at the distance $k = OQ$. In triangle $OTQ$ the angle at $O$ is $\beta/2$. The segment $TQ$ is perpendicular to the drift and hence parallel to $OM$, so the angle at $T$ equals $\angle MOT = \gamma/2$. The law of sines then gives

$$
k = \rho\,\frac{\sin(\gamma/2)}{\sin(\beta/2)} = \frac{L}{2\sin(\alpha/2)}. \tag{8}
$$

The second form of (8) follows from the Cartesian coordinates $Q = (h-\rho,\ L/2)$ in a frame with origin $O$ and $x$ axis along $OM$. It remains finite as $\rho \to 0$ and identifies $k$ as the circumradius of the regular $n$-gon of side $L$ formed by the $n$ bend centres.

## Polar equation

Let $\phi$ be the azimuth about $O$, increasing in the direction of beam motion and measured from the upstream end of a drift, and define the sector coordinate

$$
\psi = \phi \bmod \alpha, \qquad 0 \le \psi < \alpha. \tag{9}
$$

Within each sector the drift occupies $0 \le \psi < \gamma$ and the bend occupies $\gamma \le \psi < \alpha$ (Fig. 3).

In the drift, $0 \le \psi < \gamma$, the angle measured from the spoke $OM$ is $\theta = \psi - \gamma/2$, with $|\theta| \le \gamma/2$. The right triangle formed by $O$, $M$, and the orbit point $P$ gives

$$
r = \frac{h}{\cos\theta}. \tag{10}
$$

In the bend, $\gamma \le \psi < \alpha$, the angle measured from the spoke $OQ$ is $\chi = \psi - \gamma - \beta/2$, with $|\chi| \le \beta/2$. The law of cosines in triangle $OQP$, with $OQ = k$, $QP = \rho$, and $OP = r$, gives

$$
\rho^2 = r^2 + k^2 - 2kr\cos\chi, \tag{11}
$$

a quadratic in $r$ with roots $r = k\cos\chi \pm \sqrt{\rho^2 - k^2\sin^2\chi}$. The bend arc faces away from $O$, so the orbit is the far intersection of the ray with the circle of radius $\rho$ about $Q$, and the positive root applies:

$$
\begin{aligned}
r &= k\cos\chi\\
&\quad + \sqrt{\rho^2 - k^2\sin^2\chi}.
\end{aligned} \tag{12}
$$

The discriminant is non-negative on the bend because $|\chi| \le \beta/2$ and $k\sin(\beta/2) = \rho\sin(\gamma/2) \le \rho$. The negative root is the near intersection with the circle; it does not lie on the orbit and is negative when $k < \rho$.

<figure>
<img src="/assets/geom_polar.svg" alt="One sector of the orbit from psi equals 0 to alpha, with a drift point at angle theta from spoke OM and a bend point at angle chi from spoke OQ">
<figcaption>

**Fig. 3.** Polar radius $r$ within one sector, $0 \le \psi < \alpha$, of the ring of Fig. 1. In the drift, $r$ follows from the right triangle with leg $h$ and angle $\theta$, as in (10). In the bend, $r$ follows from the triangle with sides $k$, $\rho$, and $r$ and angle $\chi$, as in (12).

</figcaption>
</figure>

At the junction $\psi = \gamma$, (10) and (12) both give $r = g$. The arc is tangent to the drift at $T$, so the orbit is continuous with a continuous tangent. The radius ranges from $h$ at the drift midpoints to $k + \rho$ at the bend midpoints. A NumPy implementation of (10) and (12):

```python
import numpy as np

def ring_radius(phi, n, R, rho):
    """Orbit radius r(phi); phi = 0 at the upstream end of a drift, 0 <= rho <= R."""
    a = 2*np.pi/n
    L = a*(R - rho)
    h = rho + L/(2*np.tan(a/2))
    gam = 2*np.arctan(L/(2*h))
    beta = a - gam
    k = L/(2*np.sin(a/2))
    psi = np.mod(np.asarray(phi, float), a)
    r = np.empty_like(psi)
    drift = psi < gam
    r[drift] = h/np.cos(psi[drift] - gam/2)
    chi = psi[~drift] - gam - beta/2
    r[~drift] = k*np.cos(chi) + np.sqrt(rho**2 - (k*np.sin(chi))**2)
    return r
```

## Limiting cases

- $\rho = 0$: $b = 0$ and $\beta = 0$. The orbit is the regular $n$-gon with side $L = 2\pi R/n$, and (10) holds for all $\psi$.
- $\rho = R$: $L = 0$, $\gamma = 0$, and $k = 0$. Eq. (12) gives $r = R$, a circle.
- $n \to \infty$ at fixed $\rho/R$: $h \to R$ and $k + \rho \to R$, so the orbit converges to the circle $r = R$.
- $n = 2$: $\alpha = \pi$, $h = \rho$, and $k = L/2$; the orbit is a racetrack. The circumscribed polygon and the kite do not exist ($b \to \infty$), but (10) and (12) remain valid with $h = \rho + (L/2)\cot(\alpha/2)$.

Fig. 4 shows orbits of equal circumference between the first two limits.

<figure>
<img src="/assets/geom_family.svg" alt="Five closed orbits of equal circumference for n equals 5, from a sharp pentagon at rho over R equals 0 to a circle at rho over R equals 1">
<figcaption>

**Fig. 4.** Orbits of equal circumference $2\pi R$ for $n = 5$ and $\rho/R = 0$, $0.25$, $0.5$, $0.75$, and $1$, computed from (10) and (12). $\rho/R = 0$ gives the regular pentagon; $\rho/R = 1$ gives the circle of radius $R$.

</figcaption>
</figure>
