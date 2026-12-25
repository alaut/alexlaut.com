"""Normalized synchrotron frequency against amplitude in a stationary bucket (phi_s = 0).

    mu = 2 pi / oint dphi / sqrt(2 (W(phi_hat) - W(phi))),  W = 1 - cos phi
       = pi / (2 K(k)),  k = sin(phi_hat / 2)

Writes public/assets/sylt/tune_spread.svg after checking the closed form
against direct quadrature of the orbit integral.
"""

import matplotlib.pyplot as plt
import numpy as np
from scipy.constants import inch
from scipy.integrate import quad
from scipy.special import ellipk

from figstyle import COPPER, INK2, WIDTH, figsize, save, use


def mu_exact(phi_hat):
    return np.pi / (2 * ellipk(np.sin(phi_hat / 2) ** 2))  # scipy takes the parameter m = k^2


def mu_quad(phi_hat):
    # substitute phi = phi_hat sin(theta) to remove the endpoint singularity
    f = lambda t: phi_hat * np.cos(t) / np.sqrt(2 * (np.cos(phi_hat * np.sin(t)) - np.cos(phi_hat)))
    period = 4 * quad(f, 0, np.pi / 2, limit=200)[0]
    return 2 * np.pi / period


def main():
    for p in (0.1, 1.0, 2.0, 3.0):
        assert abs(mu_exact(p) - mu_quad(p)) < 1e-8, p
    use()
    p = np.concatenate([np.linspace(0, 0.99 * np.pi, 500), np.pi * (1 - np.logspace(-2, -12, 200))])  # mu -> 0 only logarithmically
    fig, ax = plt.subplots(figsize=figsize(WIDTH, 3.0 * inch))
    ax.plot(p, mu_exact(p), color=COPPER, label=r"$\pi/2K(k)$, $k = \sin(\hat\phi/2)$")
    ax.plot(p, 1 - p**2 / 16, color=INK2, ls=(0, (4, 3)), lw=1.4, label=r"$1 - \hat\phi^2/16$")
    ax.set_xlim(0, np.pi)
    ax.set_ylim(0, 1.05)
    ax.set_xticks([0, np.pi / 4, np.pi / 2, 3 * np.pi / 4, np.pi], ["0", r"$\pi/4$", r"$\pi/2$", r"$3\pi/4$", r"$\pi$"])
    ax.set_xlabel(r"phase amplitude $\hat\phi$ (rad)")
    ax.set_ylabel(r"$\mu = \Omega/\Omega_s$")
    ax.legend(loc="lower left")
    save(fig, "sylt/tune_spread.svg")


if __name__ == "__main__":
    main()
