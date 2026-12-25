"""House style for alexlaut.com figures.

Every figure is an SVG with text converted to paths, so it renders the same
in any browser without web fonts. The page CSS (max-width: 100%; height: auto)
scales it to the column, which is 46 rem wide on desktop and the screen width
on phones. Captions live in the Markdown, so figures carry no titles.

Usage:
    from figstyle import use, save, TEAL, PURPLE
    use()
    fig, ax = plt.subplots()
    ...
    save(fig, "name.svg")          # writes public/assets/name.svg
"""

from pathlib import Path

import matplotlib as mpl
import matplotlib.pyplot as plt
from matplotlib.colors import LinearSegmentedColormap
from scipy.constants import inch

# site palette (src/layouts/Base.astro); data colors pass the dataviz CVD checks on white
INK = "#131a1b"
INK2 = "#4a585a"
LINE = "#dbe2e2"
FRAME = "#c9d3d4"
TEAL = "#008c99"
PURPLE = "#6a3fb5"
CRIMSON = "#c2304f"
PAPER = "#f2f5f5"
CYCLE = [TEAL, PURPLE, INK2, CRIMSON]

# diverging map for signed quantities: purple < 0 < teal
DIVERGING = LinearSegmentedColormap.from_list("purple_teal", [PURPLE, PAPER, TEAL])
# sequential map for magnitudes
SEQUENTIAL = LinearSegmentedColormap.from_list("paper_teal", [PAPER, TEAL, "#04434a"])

ASSETS = Path(__file__).resolve().parents[1] / "public" / "assets"

WIDTH = 5 * inch  # shown at 335 px on a phone and at most 36 rem on desktop, so 11 pt text is ~10-18 px
# Lengths are SI; font sizes, line widths and marker sizes are in pt, the unit Matplotlib takes for them.


def inches(x):
    """Length x in m expressed in inches, rounded to 1e-9 in, the unit of Matplotlib figure sizes."""
    return round(x / inch, 9)


def figsize(w, h):
    """Matplotlib figure size from a width and height in m."""
    return (inches(w), inches(h))


def use():
    """Apply the house style to matplotlib."""
    mpl.rcParams.update(
        {
            "figure.figsize": figsize(WIDTH, 0.62 * WIDTH),
            "figure.facecolor": "white",
            "figure.constrained_layout.use": True,
            "savefig.format": "svg",
            "savefig.bbox": "tight",
            "savefig.pad_inches": 0.04,
            "svg.fonttype": "path",
            "svg.hashsalt": "alexlaut",
            "font.family": "sans-serif",
            "font.sans-serif": ["Arial", "DejaVu Sans"],
            "font.size": 11,
            "mathtext.fontset": "cm",
            "text.color": INK,
            "axes.edgecolor": INK2,
            "axes.labelcolor": INK,
            "axes.linewidth": 0.8,
            "axes.spines.top": False,
            "axes.spines.right": False,
            "axes.grid": True,
            "axes.axisbelow": True,
            "axes.prop_cycle": mpl.cycler(color=CYCLE),
            "axes.labelsize": 11,
            "axes.titlesize": 11,
            "axes.titleweight": "normal",
            "grid.color": LINE,
            "grid.linewidth": 0.8,
            "xtick.color": INK2,
            "ytick.color": INK2,
            "xtick.labelcolor": INK2,
            "ytick.labelcolor": INK2,
            "xtick.major.size": 3,
            "ytick.major.size": 3,
            "xtick.major.width": 0.8,
            "ytick.major.width": 0.8,
            "lines.linewidth": 1.8,
            "lines.markersize": 5,
            "patch.linewidth": 1.0,
            "legend.frameon": False,
            "legend.fontsize": 10,
            "image.cmap": "purple_teal",
        }
    )
    mpl.colormaps.register(DIVERGING, force=True)
    mpl.colormaps.register(SEQUENTIAL, force=True)


def schematic(width=WIDTH, aspect=0.5):
    """Blank axes for a geometric diagram: equal aspect, no axes or grid; width in m."""
    w = inches(width)
    fig, ax = plt.subplots(figsize=(w, aspect * w))
    ax.set_aspect("equal")
    ax.axis("off")
    return fig, ax


def save(fig, name):
    """Write public/assets/<name> without a timestamp, so reruns give identical files.

    Artists drawn with rasterized=True (dense fills, images) embed at 200 dpi;
    lines and text stay vector. Set FIGPREVIEW=<dir> to also write a PNG preview.
    """
    import os

    path = ASSETS / name
    fig.savefig(path, dpi=200, metadata={"Date": None, "Creator": "scripts/figstyle.py"})
    preview = os.environ.get("FIGPREVIEW")
    if preview:
        out = Path(preview) / (Path(name).stem + ".png")
        out.parent.mkdir(parents=True, exist_ok=True)
        fig.savefig(out, format="png", dpi=110)
    plt.close(fig)
    return path
