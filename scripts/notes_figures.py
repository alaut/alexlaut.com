"""Figures for the beam-dynamics notes, computed from the equations on each page.

    notes/lbd.md  notes_separatrix      RF bucket separatrix against synchronous phase
    notes/sc.md   notes_sc_voltage      space-charge voltage across Gaussian and parabolic bunches
    notes/tbd.md  notes_twiss_ellipse   phase-space ellipse, semi-axes and a position offset

Run from the repository root:

    python scripts/notes_figures.py
"""

import matplotlib.pyplot as plt
import numpy as np
from scipy.constants import degree, inch
from scipy.optimize import brentq

from figstyle import BLUE, COPPER, INK, INK2, SEQUENTIAL, WIDTH, figsize, save, schematic, use

FS = 13  # schematic label size, pt
THIN = 0.8  # construction line width, pt


# --------------------------------------------------------------------------
# notes/lbd.md: separatrix
# --------------------------------------------------------------------------


def G(phi, ps):
    """Integral of g(phi) = sin(phi + ps) - sin(ps) from 0 to phi."""
    return np.cos(ps) * (1 - np.cos(phi)) + np.sin(ps) * (np.sin(phi) - phi)


def separatrix():
    """w / w_b(0) on the separatrix, below transition: y^2 = [G(phi_u) - G(phi)] / 2."""
    fig, ax = plt.subplots(figsize=figsize(WIDTH, 3.3 * inch))
    phis = np.array((0, 15, 30, 45)) * degree
    colors = [SEQUENTIAL(x) for x in np.linspace(1.0, 0.45, len(phis))]
    for ps, col in zip(phis, colors):
        pu = np.pi - 2 * ps
        pmin = -np.pi if ps == 0 else brentq(lambda p: G(p, ps) - G(pu, ps), -np.pi, -1e-9)
        phi = np.linspace(pmin, pu, 1201)
        y = np.sqrt(np.clip(G(pu, ps) - G(phi, ps), 0, None) / 2)
        lab = (r"$\varphi_s = $" if ps == 0 else "") + f"{ps / degree:.0f}\N{DEGREE SIGN}"
        ax.plot(phi, y, color=col, label=lab)
        ax.plot(phi, -y, color=col)
        ax.plot(pu, 0, "o", ms=5.5, mfc="white", mec=col, mew=1.3, zorder=4)
        if ps:
            ax.plot(pmin, 0, "o", ms=3.2, color=col, zorder=4)
    ax.plot(0, 0, "o", ms=5.5, color=INK, zorder=5)
    ax.set_xlim(-np.pi - 0.15, np.pi + 0.15)
    ax.set_ylim(-1.12, 1.12)
    ax.set_xticks(np.pi * np.array([-1, -0.5, 0, 0.5, 1]))
    ax.set_xticklabels([r"$-\pi$", r"$-\pi/2$", r"$0$", r"$\pi/2$", r"$\pi$"])
    ax.set_yticks([-1, -0.5, 0, 0.5, 1])
    ax.set_xlabel(r"RF phase deviation $\phi$")
    ax.set_ylabel(r"$w\,/\,\hat{w}_b(0)$")
    ax.legend(loc="lower left", bbox_to_anchor=(0.0, 1.0), ncol=4, handlelength=1.2, columnspacing=1.1,
              handletextpad=0.4, borderaxespad=0.1)
    save(fig, "notes_separatrix.svg")


# --------------------------------------------------------------------------
# notes/sc.md: space-charge voltage across the bunch
# --------------------------------------------------------------------------


def sc_voltage():
    """sigma^2 rho(tau) and sigma^2 rho'(tau) for equal rms length; V_sc is proportional to rho'."""
    x = np.linspace(-4, 4, 641)  # tau / sigma
    gauss = np.exp(-x**2 / 2) / np.sqrt(2 * np.pi)
    dgauss = -x * gauss
    half = np.sqrt(5)  # parabolic half-length L/2 for unit rms
    inside = np.abs(x) <= half
    para = np.where(inside, 3 / (4 * half) * (1 - x**2 / half**2), 0)
    dpara = np.where(inside, -3 / (2 * half**3) * x, 0)

    fig, (a1, a2) = plt.subplots(2, 1, figsize=figsize(WIDTH, 4.0 * inch), sharex=True, height_ratios=(1, 1.5))
    a1.fill_between(x, gauss, color=COPPER, alpha=0.12, lw=0)
    a1.plot(x, gauss, color=COPPER, label="Gaussian")
    a1.plot(x, para, color=BLUE, label="parabolic")
    a1.set_ylabel(r"$\sigma_\tau\,\rho$")
    a1.set_ylim(0, 0.46)
    a1.set_yticks([0, 0.2, 0.4])
    a1.legend(loc="upper right", handlelength=1.4)

    xl = np.linspace(-2.45, 2.45, 2)
    xg = np.linspace(-1.2, 1.2, 2)
    a2.axhline(0, color=INK2, lw=0.6)
    a2.plot(xg, -xg / np.sqrt(2 * np.pi), color=COPPER, lw=1.0, ls=(0, (4, 3)))
    a2.plot(xl, -3 / (2 * half**3) * xl, color=BLUE, lw=1.0, ls=(0, (4, 3)))
    a2.plot(x, dgauss, color=COPPER)
    a2.plot(x, dpara, color=BLUE)
    a2.set_ylabel(r"$\sigma_\tau^2\,\rho'$")
    a2.set_xlabel(r"$\tau\,/\,\sigma_\tau$")
    a2.set_xlim(-4, 4)
    a2.set_ylim(-0.5, 0.5)
    a2.set_yticks([-0.4, -0.2, 0, 0.2, 0.4])
    a2.text(-3.9, 0.42, "head gains energy", color=INK2, fontsize=10, va="center")
    a2.text(3.9, -0.42, "tail loses energy", color=INK2, fontsize=10, va="center", ha="right")
    save(fig, "notes_sc_voltage.svg")


# --------------------------------------------------------------------------
# notes/tbd.md: phase-space ellipse
# --------------------------------------------------------------------------


def ellipse(eps, beta, alpha, n=721):
    """Points of gamma u^2 + 2 alpha u u' + beta u'^2 = eps, from the Courant-Snyder solution."""
    phi = np.linspace(0, 2 * np.pi, n)
    u = np.sqrt(eps * beta) * np.cos(phi)
    up = -np.sqrt(eps / beta) * (alpha * np.cos(phi) + np.sin(phi))
    return u, up


def twiss_ellipse():
    beta, alpha, eps = 2.0, -1.0, 1.0
    gamma = (1 + alpha**2) / beta
    psi = 0.5 * np.arctan2(2 * alpha, gamma - beta)  # root with cos(2 psi) of the sign of gamma - beta
    if np.cos(2 * psi) * (gamma - beta) < 0:
        psi += np.pi / 2
    psi = np.arctan(np.tan(psi))  # fold into (-pi/2, pi/2)
    t = np.tan(psi)
    a = np.sqrt(eps * (beta - alpha * t))
    b = np.sqrt(eps * (gamma + alpha * t))
    if a < b:  # draw a along the major axis
        psi += np.pi / 2 if psi < 0 else -np.pi / 2
        t = np.tan(psi)
        a, b = np.sqrt(eps * (beta - alpha * t)), np.sqrt(eps * (gamma + alpha * t))

    phi0, du = 0.0, 0.6
    u0 = np.sqrt(eps * beta) * np.cos(phi0)
    up0 = -np.sqrt(eps / beta) * (alpha * np.cos(phi0) + np.sin(phi0))
    eps2 = eps + 2 * du * np.sqrt(eps / beta) * (np.cos(phi0) - alpha * np.sin(phi0)) + gamma * du**2

    fig, ax = schematic(aspect=0.66)
    U, V = 2.45, 1.75
    ax.annotate("", (U, 0), (-U, 0), arrowprops=dict(arrowstyle="-|>", lw=THIN, color=INK2, mutation_scale=9))
    ax.annotate("", (0, V), (0, -V), arrowprops=dict(arrowstyle="-|>", lw=THIN, color=INK2, mutation_scale=9))
    ax.text(U, -0.13, r"$u$", fontsize=FS, color=INK, ha="right", va="top")
    ax.text(0.08, V, r"$u'$", fontsize=FS, color=INK, ha="left", va="top")

    ax.plot(*ellipse(eps2, beta, alpha), color=BLUE, lw=1.4, ls=(0, (5, 3)))
    ax.plot(*ellipse(eps, beta, alpha), color=COPPER, lw=2.0)

    # semi-axes and tilt
    ea = np.array([np.cos(psi), np.sin(psi)])
    eb = np.array([-np.sin(psi), np.cos(psi)])
    ax.plot([0, a * ea[0]], [0, a * ea[1]], color=INK, lw=1.0)
    ax.plot([0, b * eb[0]], [0, b * eb[1]], color=INK, lw=1.0)
    ax.text(*(0.55 * a * ea + 0.13 * eb), r"$a$", fontsize=FS, color=INK, ha="center", va="center")
    ax.text(*(0.55 * b * eb - 0.13 * ea), r"$b$", fontsize=FS, color=INK, ha="center", va="center")
    th = np.linspace(0, psi, 60)
    ax.plot(0.55 * np.cos(th), 0.55 * np.sin(th), color=INK2, lw=THIN)
    ax.text(0.68 * np.cos(psi / 2), 0.68 * np.sin(psi / 2), r"$\Theta$", fontsize=FS, color=INK, ha="left", va="center")

    # extents sqrt(eps beta) and sqrt(eps gamma) of the matched ellipse
    ue, upe = np.sqrt(eps * beta), np.sqrt(eps * gamma)
    tangent_u = (ue, -alpha * np.sqrt(eps / beta))  # point of maximum u
    tangent_up = (-alpha * np.sqrt(eps / gamma), upe)  # point of maximum u'
    ax.plot([ue, ue], [0, tangent_u[1]], color=INK2, lw=THIN, ls=(0, (1.5, 2)))
    ax.plot([0, tangent_up[0]], [upe, upe], color=INK2, lw=THIN, ls=(0, (1.5, 2)))
    ax.text(ue + 0.04, -0.1, r"$\sqrt{\epsilon\beta}$", fontsize=FS - 1, color=INK2, ha="left", va="top")
    ax.text(-0.08, upe, r"$\sqrt{\epsilon\gamma}$", fontsize=FS - 1, color=INK2, ha="right", va="center",
            bbox=dict(boxstyle="square,pad=0.08", fc="white", ec="none"))

    # particle offset
    p0 = np.array([u0, up0])
    p1 = p0 + [du, 0]
    ax.annotate("", p1, p0, arrowprops=dict(arrowstyle="-|>", lw=1.0, color=INK, mutation_scale=9, shrinkA=3, shrinkB=3))
    ax.plot(*p0, "o", ms=5, color=COPPER, mec="white", mew=0.8, zorder=5)
    ax.plot(*p1, "o", ms=5, color=BLUE, mec="white", mew=0.8, zorder=5)
    ax.text(*(0.5 * (p0 + p1) + [0, 0.1]), r"$\Delta u$", fontsize=FS, color=INK, ha="center", va="bottom")

    # ellipse labels
    ax.text(-1.0, -1.08, r"$\epsilon$", fontsize=FS + 1, color=COPPER, ha="center", va="center")
    ax.text(1.25, -0.8, r"$\tilde{\epsilon}$", fontsize=FS + 1, color=BLUE, ha="center", va="center")

    ax.set_xlim(-U, U)
    ax.set_ylim(-V, V)
    save(fig, "notes_twiss_ellipse.svg")
    return dict(psi=psi / degree, a=a, b=b, eps2=eps2)


if __name__ == "__main__":
    use()
    separatrix()
    sc_voltage()
    print(twiss_ellipse())
