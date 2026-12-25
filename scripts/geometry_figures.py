"""Figures for the geometry notes, computed from the equations on each page.

    notes/synchrotron_geometry.md  geom_ring, geom_corner, geom_polar, geom_family
    shapes.md                      geom_oval, geom_superellipse
    distributions.md               dist_binomial

Every beam path and curve is drawn from the closed forms in the text, so the
figures stay consistent with the math. Run from the repository root:

    python scripts/geometry_figures.py
"""

import matplotlib.pyplot as plt
import numpy as np
from scipy.constants import inch
from scipy.special import gammaln

from figstyle import CRIMSON, INK, INK2, PURPLE, SEQUENTIAL, TEAL, figsize, save, schematic, use

FS = 13  # label size, pt
THIN = 0.8  # construction line width, pt
ORBIT = 2.0  # beam path width, pt


# --------------------------------------------------------------------------
# rounded regular polygon (notes/synchrotron_geometry.md)
# --------------------------------------------------------------------------


def ring(n, R, rho):
    """Derived lengths and angles of the rounded regular polygon."""
    a = 2 * np.pi / n
    L = a * (R - rho)
    b = rho * np.tan(a / 2)
    h = rho + L / (2 * np.tan(a / 2))
    g = np.hypot(h, L / 2)
    gam = 2 * np.arctan2(L, 2 * h)
    beta = a - gam
    k = L / (2 * np.sin(a / 2))
    return dict(n=n, R=R, rho=rho, a=a, L=L, b=b, h=h, g=g, gam=gam, beta=beta, k=k)


def radius(phi, p):
    """r(phi) from the two boxed expressions; phi = 0 at the upstream end of a drift."""
    psi = np.mod(phi, p["a"])
    r = np.empty_like(psi)
    drift = psi < p["gam"]
    theta = psi[drift] - p["gam"] / 2
    r[drift] = p["h"] / np.cos(theta)
    chi = psi[~drift] - p["gam"] - p["beta"] / 2
    r[~drift] = p["k"] * np.cos(chi) + np.sqrt(p["rho"] ** 2 - (p["k"] * np.sin(chi)) ** 2)
    return r


def polar(r, ang):
    return np.array([r * np.cos(ang), r * np.sin(ang)])


def label(ax, xy, s, dx=0.0, dy=0.0, color=INK, size=FS, **kw):
    kw.setdefault("ha", "center")
    kw.setdefault("va", "center")
    ax.text(xy[0] + dx, xy[1] + dy, s, color=color, fontsize=size, **kw)


def seg(ax, A, B, color=PURPLE, lw=THIN, ls="-", z=2):
    ax.plot([A[0], B[0]], [A[1], B[1]], color=color, lw=lw, ls=ls, zorder=z, solid_capstyle="butt")


def arc(ax, C, rr, a1, a2, color=INK2, lw=THIN, z=2, **kw):
    t = np.linspace(a1, a2, 100)
    ax.plot(C[0] + rr * np.cos(t), C[1] + rr * np.sin(t), color=color, lw=lw, zorder=z, **kw)


def angle(ax, C, rr, a1, a2, s, lr=None, la=None, color=INK2, size=FS, **kw):
    """Minor angle arc at C from direction a1 to a2 (rad); label at radius lr, direction la."""
    d = (a2 - a1 + np.pi) % (2 * np.pi) - np.pi
    arc(ax, C, rr, a1, a1 + d, color=color)
    lr = rr * 1.32 if lr is None else lr
    m = a1 + 0.5 * d if la is None else la
    label(ax, (C[0] + lr * np.cos(m), C[1] + lr * np.sin(m)), s, color=INK, size=size, **kw)


def direction(A, B):
    """Polar angle of the vector A->B."""
    return np.arctan2(B[1] - A[1], B[0] - A[0])


def right(ax, C, u, v, s=0.035, color=INK2):
    """Right-angle mark at C between unit directions u and v."""
    u, v = np.asarray(u, float), np.asarray(v, float)
    u, v = u / np.hypot(*u), v / np.hypot(*v)
    P = np.array([C + s * u, C + s * (u + v), C + s * v])
    ax.plot(P[:, 0], P[:, 1], color=color, lw=0.6, zorder=2)


def dot(ax, P, color=INK, ms=3.2, z=5):
    ax.plot(*P, "o", color=color, ms=ms, zorder=z, mec="none")


def dim(ax, A, B, s, off, frac=0.5, color=INK, size=FS, **kw):
    """Label for segment AB at fraction `frac`, offset by `off` along the left normal of A->B."""
    A, B = np.asarray(A, float), np.asarray(B, float)
    t = (B - A) / np.hypot(*(B - A))
    nrm = np.array([-t[1], t[0]])
    label(ax, A + frac * (B - A) + off * nrm, s, color=color, size=size, **kw)


RHO = 0.5  # rho/R of the example ring in Figs. 1-3
N = 5


def fig_ring():
    """Fig. 1: whole ring with the circumscribed polygon and one sector."""
    p = ring(N, 1.0, RHO)
    a, gam, beta, h, k, rho = p["a"], p["gam"], p["beta"], p["h"], p["k"], p["rho"]
    rot = -np.pi / 2 - gam / 2  # bottom drift horizontal
    fig, ax = schematic(4.3 * inch, 1.0)

    phi = np.linspace(0, 2 * np.pi, 3001)
    ax.plot(*polar(radius(phi, p), phi + rot), color=TEAL, lw=ORBIT, zorder=4)
    for j in range(N):  # bending magnets: shaded band under the arcs
        t = np.linspace(gam, a, 60) + j * a
        ax.plot(*polar(radius(t, p), t + rot), color=TEAL, lw=9, alpha=0.18, zorder=3,
                solid_capstyle="butt")

    rv = h / np.cos(a / 2)  # circumradius of the sharp n-gon
    tv = (a + gam) / 2 + np.arange(N + 1) * a + rot
    ax.plot(*polar(rv, tv), color=PURPLE, lw=THIN, ls=(0, (4, 3)), zorder=2)
    t = np.linspace(0, 2 * np.pi, 400)
    ax.plot(*polar(1.0, t), color=INK2, lw=THIN, ls=(0, (1, 2.5)), zorder=1)

    O = np.zeros(2)
    dot(ax, O)
    label(ax, O, "$O$", dx=-0.07, dy=0.05)

    # sector 0 <= psi < alpha, starting at the left end of the bottom drift
    for s in (0, gam, a):
        seg(ax, O, polar(radius(np.array([s]), p)[0], s + rot), lw=0.7)
    angle(ax, O, 0.24, rot, rot + gam, r"$\gamma$", lr=0.33)
    angle(ax, O, 0.24, rot + gam, rot + a, r"$\beta$", lr=0.33)
    angle(ax, O, 0.52, rot, rot + a, r"$\alpha$", lr=0.61, la=rot + 0.78 * a)

    # drift length on the bottom drift
    A = polar(p["g"], rot)
    B = polar(p["g"], rot + gam)
    dim(ax, A, B, "$L$", 0.07, frac=0.38)

    # bend radius and b at the right-hand corner
    j = 1
    cq = (a + gam) / 2 + j * a + rot
    Q = polar(k, cq)
    P = Q + rho * np.array([np.cos(cq + 0.5 * beta), np.sin(cq + 0.5 * beta)])
    dot(ax, Q, color=PURPLE, ms=2.6)
    seg(ax, Q, P, lw=0.9)
    dim(ax, Q, P, r"$\rho$", 0.06)
    V = polar(rv, cq)
    T = polar(p["g"], cq - beta / 2)
    seg(ax, T, V, color=PURPLE, lw=1.4)
    dim(ax, T, V, "$b$", -0.065)

    # mean radius
    tr = rot + 3.0 * a + 0.5 * gam
    seg(ax, O, polar(1.0, tr), color=INK2, lw=0.7, ls=(0, (1, 2)))
    dim(ax, O, polar(1.0, tr), "$R$", 0.06, frac=0.6)

    ax.set_xlim(-1.1, 1.1)
    ax.set_ylim(-1.06, 1.1)
    save(fig, "geom_ring.svg")
    return p


def fig_corner():
    """Fig. 2: corner construction, drift midpoint M to the start T' of the next drift."""
    p = ring(N, 1.0, RHO)
    a, gam, beta, h, k, rho, L, b, g = (p[x] for x in ("a", "gam", "beta", "h", "k", "rho", "L", "b", "g"))
    # frame: O at origin, OM along +x
    O = np.zeros(2)
    M = np.array([h, 0.0])
    T = np.array([h, L / 2])
    V = np.array([h, L / 2 + b])
    Q = np.array([h - rho, L / 2])
    ub = np.array([np.cos(a / 2), np.sin(a / 2)])  # bisector OV
    T2 = 2 * (T @ ub) * ub - T  # mirror image of T about OV
    fig, ax = schematic(4.5 * inch, 0.8)

    # beam path: drift M->T, bend T->T', start of the next drift
    seg(ax, M, T, color=TEAL, lw=ORBIT, z=4)
    t = np.linspace(0, a, 120)
    ax.plot(Q[0] + rho * np.cos(t), Q[1] + rho * np.sin(t), color=TEAL, lw=ORBIT, zorder=4)
    u = (T2 - V) / np.hypot(*(T2 - V))
    seg(ax, T2, T2 + 0.2 * u, color=TEAL, lw=ORBIT, z=4)

    # construction
    for A, B in ((O, M), (O, T), (O, V), (T, V), (T2, V), (Q, T), (Q, T2)):
        seg(ax, A, B)
    for P_ in (O, M, T, V, Q, T2):
        dot(ax, P_, ms=2.8)
    right(ax, M, [-1, 0], [0, 1])
    right(ax, T, [0, 1], [-1, 0])
    right(ax, T2, V - T2, Q - T2)

    # point labels
    label(ax, O, "$O$", dx=-0.05, dy=0.0)
    label(ax, M, "$M$", dx=0.055, dy=-0.02)
    label(ax, T, "$T$", dx=0.05, dy=-0.03)
    label(ax, V, "$V$", dx=0.05, dy=0.02)
    label(ax, Q, "$Q$", dx=-0.055, dy=0.03)
    label(ax, T2, r"$T'$", dx=-0.02, dy=0.06)

    # lengths
    dim(ax, O, M, "$h$", -0.045)
    dim(ax, M, T, "$L/2$", -0.075)
    dim(ax, T, V, "$b$", -0.04)
    dim(ax, O, T, "$g$", -0.04, frac=0.72)
    dim(ax, Q, T, r"$\rho$", 0.04)
    dim(ax, Q, T2, r"$\rho$", 0.045)
    dim(ax, O, Q, "$k$", 0.045, frac=0.55)

    # angles
    angle(ax, O, 0.26, 0, gam / 2, r"$\gamma/2$", lr=0.39)
    angle(ax, O, 0.34, gam / 2, a / 2, r"$\beta/2$", lr=0.48)
    angle(ax, T, 0.11, direction(T, O), np.pi, r"$\gamma/2$", lr=0.2)
    angle(ax, Q, 0.09, 0, direction(Q, T2), r"$\alpha$", lr=0.15, la=0.3)
    angle(ax, V, 0.07, direction(V, T), direction(V, T2), r"$\pi-\alpha$", lr=0.19,
          la=direction(V, T) - 0.65)

    ax.set_xlim(-0.08, 1.12)
    ax.set_ylim(-0.07, 0.88)
    save(fig, "geom_corner.svg")


def fig_polar():
    """Fig. 3: polar radius in the drift and bend parts of one sector, psi = 0 along +x."""
    p = ring(N, 1.0, RHO)
    a, gam, beta, h, k, rho, g = (p[x] for x in ("a", "gam", "beta", "h", "k", "rho", "g"))
    O = np.zeros(2)
    fig, ax = schematic(4.4 * inch, 0.95)

    psi = np.linspace(-0.1, a + 0.1, 800)
    ax.plot(*polar(radius(psi, p), psi), color=TEAL, lw=ORBIT, zorder=4)

    # sector boundaries
    for s, lab in ((0, r"$\psi=0$"), (gam, r"$\psi=\gamma$"), (a, r"$\psi=\alpha$")):
        rr = radius(np.array([s]), p)[0]
        seg(ax, O, polar(rr, s), color=INK2, lw=0.6, ls=(0, (3, 2.5)))
        label(ax, polar(rr + 0.14, s), lab, color=INK2, size=12)

    # drift: spoke to M, point P at angle theta
    M = polar(h, gam / 2)
    seg(ax, O, M)
    right(ax, M, -M, polar(1, gam) - M, s=0.03)
    th = 0.6 * gam / 2
    P1 = polar(h / np.cos(th), gam / 2 + th)
    seg(ax, O, P1, color=PURPLE, lw=1.0)
    dot(ax, P1, color=PURPLE, ms=3.4)
    dim(ax, O, P1, "$r$", 0.035, frac=0.8, color=PURPLE)
    dim(ax, O, M, "$h$", -0.04, frac=0.62)
    angle(ax, O, 0.5, gam / 2, gam / 2 + th, r"$\theta$", lr=0.58)

    # bend: centre Q, point P at angle chi
    cq = (a + gam) / 2
    Q = polar(k, cq)
    seg(ax, O, Q)
    chi = 0.55 * beta / 2
    rb = radius(np.array([cq + chi]), p)[0]
    P2 = polar(rb, cq + chi)
    seg(ax, O, P2, color=PURPLE, lw=1.0)
    seg(ax, Q, P2, color=PURPLE, lw=1.0)
    dot(ax, P2, color=PURPLE, ms=3.4)
    dot(ax, Q, ms=2.8)
    dim(ax, O, P2, "$r$", 0.035, frac=0.8, color=PURPLE)
    dim(ax, Q, P2, r"$\rho$", -0.04, color=PURPLE)
    dim(ax, O, Q, "$k$", -0.04, frac=0.6)
    angle(ax, O, 0.36, cq, cq + chi, r"$\chi$", lr=0.44)

    dot(ax, O, ms=2.8)
    label(ax, O, "$O$", dx=-0.05, dy=-0.02)
    label(ax, M, "$M$", dx=0.06, dy=-0.0)
    label(ax, Q, "$Q$", dx=0.055, dy=-0.02)

    ax.set_xlim(-0.08, 1.2)
    ax.set_ylim(-0.12, 1.12)
    save(fig, "geom_polar.svg")


def fig_family():
    """Fig. 4: rings of equal circumference, n = 5, rho/R from 0 to 1."""
    fig, ax = schematic(4.0 * inch, 1.0)
    phi = np.linspace(0, 2 * np.pi, 3001)
    fr = (0.0, 0.25, 0.5, 0.75, 1.0)
    cols = [SEQUENTIAL(x) for x in (0.95, 0.75, 0.55, 0.38)] + [PURPLE]
    for f, c in zip(fr, cols):
        p = ring(5, 1.0, f)
        rot = -np.pi / 2 - p["gam"] / 2 if f < 1 else 0
        ax.plot(*polar(radius(phi, p), phi + rot), color=c, lw=1.5, zorder=3,
                label=rf"$\rho/R={f:g}$")
    dot(ax, (0, 0), ms=2.6)
    label(ax, (0, 0), "$O$", dx=-0.07, dy=0.05)
    h, lab = ax.get_legend_handles_labels()
    order = [0, 3, 1, 4, 2]  # read row-wise in three columns
    ax.legend([h[i] for i in order], [lab[i] for i in order], loc="upper center",
              bbox_to_anchor=(0.5, 0.0), ncol=3, fontsize=12, handlelength=1.4, columnspacing=1.2)
    save(fig, "geom_family.svg")


# --------------------------------------------------------------------------
# shapes.md
# --------------------------------------------------------------------------


def curve_axes(ax, a, b):
    ax.axhline(0, color=INK2, lw=0.5, zorder=1)
    ax.axvline(0, color=INK2, lw=0.5, zorder=1)
    label(ax, (a, 0), "$a$", dx=0.12 * a, dy=-0.12 * b, size=12, color=INK2)
    label(ax, (-a, 0), "$-a$", dx=-0.14 * a, dy=-0.12 * b, size=12, color=INK2)
    label(ax, (0, b), "$b$", dx=-0.07 * a, dy=0.17 * b, size=12, color=INK2)


def fig_oval():
    a, b = 3.0, 2.0
    th = np.linspace(0, 2 * np.pi, 1201)
    fig, ax = schematic(4.4 * inch, 0.75)
    curve_axes(ax, a, b)
    kas = (0.0, 1 / 3, 2 / 3, 1.0)
    cols = [INK2, SEQUENTIAL(0.45), SEQUENTIAL(0.7), SEQUENTIAL(0.95)]
    for ka, c in zip(kas, cols):
        k = ka / a
        x = a * np.cos(th)
        y = b * np.sin(th) * np.sqrt(1 + k * x)
        lab = {0.0: "$ka=0$", 1 / 3: "$ka=1/3$", 2 / 3: "$ka=2/3$", 1.0: "$ka=1$"}[ka]
        ax.plot(x, y, color=c, lw=1.6, zorder=3, label=lab)
        if ka > 0:
            xs = (np.sqrt(1 + 3 * ka**2) - 1) / (3 * k)
            ys = b * np.sqrt((1 + k * xs) * (1 - xs**2 / a**2))
            dot(ax, (xs, ys), color=c, ms=3.2)
    ax.legend(loc="upper center", bbox_to_anchor=(0.5, 0.0), ncol=4, fontsize=12, handlelength=1.2,
              columnspacing=1.0)
    ax.set_ylim(-1.32 * b, 1.32 * b)
    save(fig, "geom_oval.svg")


def fig_superellipse():
    a, b = 3.0, 2.0
    th = np.linspace(0, 2 * np.pi, 4001)
    fig, ax = schematic(4.4 * inch, 0.75)
    curve_axes(ax, a, b)
    ns = (2 / 3, 1, 2, 4, 16)
    labs = ("$n=2/3$", "$n=1$", "$n=2$", "$n=4$", "$n=16$")
    cols = [PURPLE, CRIMSON, INK2, SEQUENTIAL(0.6), SEQUENTIAL(0.95)]
    for n, lab, c in zip(ns, labs, cols):
        cs, sn = np.cos(th), np.sin(th)
        x = a * np.abs(cs) ** (2 / n) * np.sign(cs)
        y = b * np.abs(sn) ** (2 / n) * np.sign(sn)
        ax.plot(x, y, color=c, lw=1.6, zorder=3, label=lab)
    ax.legend(loc="upper center", bbox_to_anchor=(0.5, 0.0), ncol=5, fontsize=12, handlelength=1.0,
              columnspacing=0.8, handletextpad=0.4)
    ax.set_ylim(-1.32 * b, 1.32 * b)
    save(fig, "geom_superellipse.svg")


# --------------------------------------------------------------------------
# distributions.md
# --------------------------------------------------------------------------


def binomial(x, m, sigma=1.0):
    """f(x; m) and f'(x; m) at fixed rms width sigma, mu = 0."""
    L = 2 * sigma * np.sqrt(3 + 2 * m)
    c = np.exp(np.log(2) + gammaln(1.5 + m) - np.log(L) - 0.5 * np.log(np.pi) - gammaln(1 + m))
    u = 1 - 4 * (x / L) ** 2
    inside = u > 0
    f = np.where(inside, c * np.clip(u, 1e-300, None) ** m, 0.0)
    fp = np.where(inside, -8 * m * x / L**2 * c * np.clip(u, 1e-300, None) ** (m - 1), 0.0)
    return f, fp, L


def fig_binomial():
    fig, (a1, a2) = plt.subplots(2, 1, figsize=figsize(4.4 * inch, 4.6 * inch), sharex=True)
    ms = (0, 1, 2, 5)
    cols = [PURPLE, CRIMSON, SEQUENTIAL(0.6), SEQUENTIAL(0.95)]
    for m, c in zip(ms, cols):
        _, _, L = binomial(0.0, m)
        x = np.linspace(-L / 2, L / 2, 1201)[1:-1]
        f, fp, _ = binomial(x, m)
        lab = f"$m={m}$"
        a1.plot(x, f, color=c, label=lab)
        a2.plot(x, fp, color=c, label=lab)
        if m < 1:  # vertical edges of the uniform density
            a1.plot([-L / 2, -L / 2], [0, f[0]], color=c, lw=1.0, ls=(0, (2, 2)))
            a1.plot([L / 2, L / 2], [0, f[0]], color=c, lw=1.0, ls=(0, (2, 2)))
    x = np.linspace(-4, 4, 801)
    gs = np.exp(-(x**2) / 2) / np.sqrt(2 * np.pi)
    a1.plot(x, gs, color=INK, lw=1.2, ls=(0, (4, 2)), label=r"$m\to\infty$")
    a2.plot(x, -x * gs, color=INK, lw=1.2, ls=(0, (4, 2)))
    a1.set_ylabel(r"$\sigma f$")
    a2.set_ylabel(r"$\sigma^2 f'$")
    a2.set_xlabel(r"$(x-\mu)/\sigma$")
    a1.set_ylim(0, 0.43)
    a2.set_ylim(-0.32, 0.32)
    a2.set_xlim(-4, 4)
    a2.set_xticks(np.arange(-4, 5))
    a1.legend(loc="lower center", bbox_to_anchor=(0.5, 1.0), ncol=5, fontsize=10.5, handlelength=1.2,
              columnspacing=0.9, handletextpad=0.4)
    for ax, s in ((a1, "(a)"), (a2, "(b)")):
        ax.text(0.01, 0.97, s, transform=ax.transAxes, va="top", fontsize=11, color=INK)
    save(fig, "dist_binomial.svg")


if __name__ == "__main__":
    use()
    p = fig_ring()
    print({k: round(float(v), 4) for k, v in p.items()})
    fig_corner()
    fig_polar()
    fig_family()
    fig_oval()
    fig_superellipse()
    fig_binomial()
