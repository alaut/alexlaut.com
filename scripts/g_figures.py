"""Figures for the space-charge geometry factor note (src/content/pages/g.md).

    g_geometry.svg  half-plane section of the beam in a perfectly conducting pipe,
                    with the Gaussian surface S (for E_r) and the loop C (for E_z)
    g_profiles.svg  transverse density and geometry factor g(r) of uniform,
                    parabolic and Gaussian beams of equal rms size

Geometry factor (SI), E_z = -g(r) / (2 pi eps0 gamma_s^2) dlambda_z/dz:

    g(r) = int_r^b f(r')/r' dr',   f(r) = enclosed fraction of the line charge
"""

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.patches import Circle, Rectangle
from scipy.constants import milli
from scipy.special import exp1

from figstyle import CRIMSON, INK, INK2, PURPLE, TEAL, WIDTH, figsize, save, schematic, use

# Fig. 2 parameters: pipe radius and rms beam size per plane
B = 50.5 * milli
SIGMA = 5.85 * milli
A_UNI = 2 * SIGMA  # uniform beam of equal rms size
A_PAR = np.sqrt(6) * SIGMA  # parabolic beam of equal rms size


def g_uniform(r, a, b):
    r = np.asarray(r, float)
    return np.where(r < a, 0.5 - 0.5 * (r / a) ** 2 + np.log(b / a), np.log(b / np.maximum(r, a)))


def g_parabolic(r, a, b):
    r = np.asarray(r, float)
    x = r / a
    return np.where(r < a, np.log(b / a) + 0.75 - x**2 + 0.25 * x**4, np.log(b / np.maximum(r, a)))


def g_gaussian(r, s, b):
    r = np.maximum(np.asarray(r, float), 1e-9 * s)
    return np.log(b / r) - 0.5 * (exp1(r**2 / (2 * s**2)) - exp1(b**2 / (2 * s**2)))


def geometry():
    """Half-plane (r >= 0) section with Gaussian surface S and Faraday loop C."""
    b, a, r = 2.4, 1.3, 0.75
    z0, z1 = 0.0, 9.4
    zs, dzs = 0.8, 0.8  # Gaussian surface S
    zc, dzc = 4.4, 1.5  # loop C
    fs = 11

    fig, ax = schematic(aspect=0.42)

    # beam: teal, opacity follows lambda(z) (bunch centred at z = 2.9, head to the right)
    z = np.linspace(z0, z1, 600)
    lam = np.exp(-0.5 * ((z - 2.9) / 1.7) ** 2)
    rgba = np.zeros((1, z.size, 4))
    rgba[..., :3] = np.array([int(TEAL[i : i + 2], 16) / 255 for i in (1, 3, 5)])
    rgba[..., 3] = 0.06 + 0.42 * lam
    im = ax.imshow(rgba, extent=(z0, z1, 0, a), aspect="auto", interpolation="bilinear", zorder=1)
    im.set_rasterized(True)
    ax.plot([z0, z1], [a, a], color=TEAL, lw=1.0, zorder=2)

    # pipe wall with hatching
    ax.add_patch(Rectangle((z0, b), z1 - z0, 0.2, facecolor="none", edgecolor=INK2, hatch="////", lw=0, zorder=1))
    ax.plot([z0, z1], [b, b], color=INK, lw=1.4, zorder=3)

    # axis
    ax.annotate("", xy=(z1 + 0.55, 0), xytext=(z0, 0),
                arrowprops=dict(arrowstyle="-|>", color=INK2, lw=0.9, mutation_scale=11, linestyle=(0, (6, 2, 1, 2))))
    ax.text(z1 + 0.62, 0, "$z$", fontsize=fs, va="center", ha="left", color=INK)

    # radial levels at the left
    ax.plot([z0, zs], [r, r], color=INK2, lw=0.6, ls=(0, (1.5, 2.5)), zorder=2)
    ax.plot([zs + dzs, zc], [r, r], color=INK2, lw=0.6, ls=(0, (1.5, 2.5)), zorder=2)
    for y, s in [(0, "$0$"), (r, "$r$"), (a, "$a$"), (b, "$b$")]:
        ax.plot([z0 - 0.12, z0], [y, y], color=INK2, lw=0.8)
        ax.text(z0 - 0.2, y, s, fontsize=fs, ha="right", va="center", color=INK)

    # Gaussian surface S: cylinder of radius r, length dz (shown in section)
    ax.add_patch(Rectangle((zs, 0), dzs, r, facecolor="none", edgecolor=PURPLE, lw=1.4, ls=(0, (4, 2)), zorder=4))
    for zz in (zs + 0.17, zs + dzs - 0.17):
        ax.annotate("", xy=(zz, r + 0.45), xytext=(zz, r),
                    arrowprops=dict(arrowstyle="-|>", color=PURPLE, lw=1.1, mutation_scale=10), zorder=5)
    ax.text(zs + dzs + 0.06, r + 0.3, "$E_r$", fontsize=fs, ha="left", va="center", color=PURPLE)
    ax.text(zs + dzs / 2, r / 2, "$S$", fontsize=fs, ha="center", va="center", color=PURPLE)

    # Faraday loop C from r to b, traversed counterclockwise (normal along +theta, out of page)
    ax.add_patch(Rectangle((zc, r), dzc, b - r, facecolor="none", edgecolor=PURPLE, lw=1.6, zorder=4))
    arrow = dict(arrowstyle="-|>", color=PURPLE, lw=0, mutation_scale=13)
    m, h = 0.001, (b + r) / 2
    for xy, xyt in [((zc + dzc / 2 + m, r), (zc + dzc / 2 - m, r)),
                    ((zc + dzc, h + m), (zc + dzc, h - m)),
                    ((zc + dzc / 2 - m, b), (zc + dzc / 2 + m, b)),
                    ((zc, h - m), (zc, h + m))]:
        ax.annotate("", xy=xy, xytext=xyt, arrowprops=arrow, zorder=6)
    ax.add_patch(Circle((zc + dzc / 2 - 0.3, h), 0.11, facecolor="white", edgecolor=PURPLE, lw=1.1, zorder=5))
    ax.add_patch(Circle((zc + dzc / 2 - 0.3, h), 0.03, color=PURPLE, zorder=6))
    ax.text(zc + dzc / 2 - 0.1, h, r"$B_\theta$", fontsize=fs, ha="left", va="center", color=PURPLE)
    ax.text(zc + dzc / 2, r - 0.12, "$E_z(r,z)$", fontsize=fs, ha="center", va="top", color=INK)
    ax.text(zc + dzc / 2, b + 0.3, "$E_z(b,z)=0$", fontsize=fs, ha="center", va="bottom", color=INK)
    ax.text(zc - 0.15, h, "$E_r(r',z)$", fontsize=fs, ha="right", va="center", color=INK)
    ax.text(zc + dzc + 0.15, h, r"$E_r(r',z+\Delta z)$", fontsize=fs, ha="left", va="center", color=INK)
    ax.text(zc + dzc + 0.1, r + 0.18, "$C$", fontsize=fs, ha="left", va="center", color=PURPLE)

    # z positions of the loop
    for zz, s in [(zc, "$z$"), (zc + dzc, r"$z+\Delta z$")]:
        ax.plot([zz, zz], [-0.08, 0.08], color=INK2, lw=0.8)
        ax.text(zz, -0.16, s, fontsize=fs, ha="center", va="top", color=INK)

    # beam labels
    ax.text(2.7, r / 2, r"$\lambda_z(z)$", fontsize=fs, ha="center", va="center", color="#5e2f12")
    ax.annotate("", xy=(z1 - 0.15, a / 2), xytext=(z1 - 1.25, a / 2),
                arrowprops=dict(arrowstyle="-|>", color=INK, lw=1.2, mutation_scale=12))
    ax.text(z1 - 0.7, a / 2 + 0.12, r"$v=\beta_s c$", fontsize=fs, ha="center", va="bottom", color=INK)

    ax.set_xlim(z0 - 0.6, z1 + 0.9)
    ax.set_ylim(-0.75, b + 0.75)
    save(fig, "g_geometry.svg")


def profiles():
    """Transverse density and geometry factor for equal rms size SIGMA."""
    r = np.linspace(0, B, 1200)
    sig2 = SIGMA**2
    rho = {
        "uniform": np.where(r < A_UNI, 1 / (np.pi * A_UNI**2), 0.0),
        "parabolic": np.where(r < A_PAR, 2 / (np.pi * A_PAR**2) * (1 - (r / A_PAR) ** 2), 0.0),
        "Gaussian": np.exp(-(r**2) / (2 * sig2)) / (2 * np.pi * sig2),
    }
    g = {
        "uniform": g_uniform(r, A_UNI, B),
        "parabolic": g_parabolic(r, A_PAR, B),
        "Gaussian": g_gaussian(r, SIGMA, B),
    }
    colors = {"uniform": TEAL, "parabolic": PURPLE, "Gaussian": CRIMSON}

    fig, (ax1, ax2) = plt.subplots(2, 1, figsize=figsize(WIDTH, 0.9 * WIDTH), sharex=True, height_ratios=[1, 1.45])
    for k in rho:
        ax1.plot(r / milli, 2 * np.pi * sig2 * rho[k], color=colors[k], label=k)
        ax2.plot(r / milli, g[k], color=colors[k], label=k)
    rr = np.linspace(6 * milli, B, 400)
    r_text = 26 * milli
    ax2.plot(rr / milli, np.log(B / rr), color=INK2, lw=1.1, ls=(0, (4, 3)), zorder=1)
    ax2.text(r_text / milli, np.log(B / r_text) + 0.1, r"$\ln(b/r)$", fontsize=11, color=INK2, ha="left", va="bottom")

    ax1.set_ylabel(r"$2\pi\sigma_x^2\rho_\perp(r)$")
    ax1.set_ylim(0, 1.05)
    ax1.set_yticks([0, 0.5, 1])
    ax1.legend(loc="center right", bbox_to_anchor=(1.0, 0.45))
    ax2.set_ylabel("$g(r)$")
    ax2.set_xlabel("$r$ (mm)")
    ax2.set_ylim(0, 2.4)
    ax2.set_xlim(0, B / milli)
    for ax, s in [(ax1, "(a)"), (ax2, "(b)")]:
        ax.text(0.985, 0.97, s, transform=ax.transAxes, ha="right", va="top", fontsize=11, color=INK)
    save(fig, "g_profiles.svg")
    return {k: float(v[0]) for k, v in g.items()}


if __name__ == "__main__":
    use()
    plt.rcParams["hatch.linewidth"] = 0.6
    plt.rcParams["hatch.color"] = INK2
    geometry()
    print(profiles())
