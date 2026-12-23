---
title: 'Quasi-Elliptical Shapes'
kind: 'note'
date: 2021-03-10
description: 'Implicit and parametric equations of the ellipse, a cubic egg-shaped oval, and the superellipse.'
series: 'Geometry'
order: 2
updated: 2026-12-23
---

This note gives the ellipse and two closed curves that extend it by one shape parameter each. Each curve is given in implicit form, in parametric form, and as NumPy code. All curves are centred at the origin with semi-axes $a$ along $x$ and $b$ along $y$. The parameter $\theta \in [0, 2\pi)$ traverses each curve once counterclockwise; it equals the polar angle of the point only for a circle. The code assumes `import numpy as np` and an array `th` of parameter values.

## Ellipse

$$
\frac{x^2}{a^2}+\frac{y^2}{b^2}=1 \tag{1}
$$

The parametric form

$$
\begin{aligned}
x &= a\cos\theta\\
y &= b\sin\theta
\end{aligned} \tag{2}
$$

satisfies (1) identically; $\theta$ is the eccentric anomaly.

```python
x = a*np.cos(th)
y = b*np.sin(th)
```

## Oval

Scaling the half-height of the ellipse by $\sqrt{1+kx}$ gives a cubic, egg-shaped curve:

$$
y^2 = b^2(1+kx)\left(1-\frac{x^2}{a^2}\right) \tag{3}
$$

or, in parametric form,

$$
\begin{aligned}
x &= a\cos\theta\\
y &= b\sin\theta\sqrt{1+kx}
\end{aligned} \tag{4}
$$

The parameter $k$ has the dimension of inverse length, and $k = 0$ recovers the ellipse. The curve is real and closed for $|k|a \le 1$. It is convex over this whole range, smooth for $|k|a < 1$, and has a corner at $x = -a\operatorname{sgn}k$ for $|k|a = 1$ (Fig. 1). The extent along $x$ remains $[-a, a]$, and the half-height at $x = 0$ remains $b$. For $k > 0$ the blunt end lies on the $+x$ side, and the half-height reaches its maximum at

$$
x^* = \frac{\sqrt{1+3k^2a^2}-1}{3k}. \tag{5}
$$

```python
x = a*np.cos(th)
t = 1 + k*x
y = b*np.sin(th)*np.sqrt(t)
```

<figure>
<img src="/assets/geom_oval.svg" alt="Four ovals with a equal to 3 and b equal to 2 for k times a equal to 0, 1/3, 2/3 and 1, from an ellipse to an egg with a corner at x equals minus a">
<figcaption>

**Fig. 1.** Oval for $a = 3$, $b = 2$, and $ka = 0$ (ellipse), $1/3$, $2/3$, and $1$. Dots mark the maximum half-height at $x^*$. At $ka = 1$ the curve has a corner at $x = -a$.

</figcaption>
</figure>

## Superellipse

The superellipse (Lamé curve) [1], [2] with exponent $n > 0$ is

$$
\left|\frac{x}{a}\right|^n+\left|\frac{y}{b}\right|^n=1. \tag{6}
$$

The absolute values extend the curve to all four quadrants for any real $n$. In parametric form,

$$
\begin{aligned}
x &= a\,|\cos\theta|^{2/n}\operatorname{sgn}(\cos\theta)\\
y &= b\,|\sin\theta|^{2/n}\operatorname{sgn}(\sin\theta)
\end{aligned} \tag{7}
$$

Substituting (7) into (6) gives $|x/a|^n + |y/b|^n = \cos^2\theta + \sin^2\theta = 1$. The exponent $n = 2$ recovers the ellipse, $n = 1$ gives the rhombus with vertices $(\pm a, 0)$ and $(0, \pm b)$, and $n \to \infty$ approaches the rectangle $|x| \le a$, $|y| \le b$. The curve is convex for $n \ge 1$. For $0 < n < 1$ its sides are concave; with $a = b$, $n = 2/3$ gives the astroid (Fig. 2).

```python
x = np.abs(np.cos(th))**(2/n)*a*np.sign(np.cos(th))
y = np.abs(np.sin(th))**(2/n)*b*np.sign(np.sin(th))
```

<figure>
<img src="/assets/geom_superellipse.svg" alt="Five superellipses with a equal to 3 and b equal to 2 for n equal to 2/3, 1, 2, 4 and 16, from a concave astroid-like curve to a near rectangle">
<figcaption>

**Fig. 2.** Superellipse for $a = 3$, $b = 2$, and $n = 2/3$, $1$ (rhombus), $2$ (ellipse), $4$, and $16$.

</figcaption>
</figure>

## References

1. M. Gardner, "The superellipse: A curve that lies between the ellipse and the rectangle," *Sci. Amer.*, vol. 213, no. 3, pp. 222–236, Sep. 1965, doi: [10.1038/scientificamerican0965-222](https://doi.org/10.1038/scientificamerican0965-222).
2. N. T. Gridgeman, "Lamé ovals," *Math. Gaz.*, vol. 54, no. 387, pp. 31–37, 1970, doi: [10.2307/3613154](https://doi.org/10.2307/3613154).
