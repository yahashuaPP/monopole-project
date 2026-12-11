"""Common matplotlib style for all figures (thin marks, recessive grid, fixed series order)."""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

# Categorical colours, always used in this order (identity is also carried by
# marker / line style, so no figure relies on colour alone).
C = ["#257de0", "#f47230", "#00b894", "#d28e05", "#e24d8b", "#008a17"]
MARKERS = ["o", "s", "^", "D", "v", "P"]
INK = "#333333"
MUTED = "#8a8a8a"

plt.rcParams.update({
    "figure.dpi": 110,
    "savefig.dpi": 200,
    "savefig.bbox": "tight",
    "font.size": 10,
    "axes.titlesize": 10.5,
    "axes.labelsize": 10,
    "legend.fontsize": 8.5,
    "legend.frameon": False,
    "lines.linewidth": 1.6,
    "lines.markersize": 5,
    "axes.edgecolor": MUTED,
    "axes.labelcolor": INK,
    "xtick.color": INK,
    "ytick.color": INK,
    "axes.grid": True,
    "grid.color": "#e3e3e3",
    "grid.linewidth": 0.6,
    "axes.spines.top": False,
    "axes.spines.right": False,
    "mathtext.fontset": "cm",
})
