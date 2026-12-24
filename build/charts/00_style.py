import matplotlib.pyplot as plt

BG, INK, MUTED, GRID, AXIS = "#191919", "#efefef", "#9c9c9c", "#303030", "#474747"
BLUE, ORANGE, AQUA, YELLOW = "#338ced", "#e76624", "#00a888", "#d28e05"

plt.rcParams.update({
    "figure.facecolor": BG, "axes.facecolor": BG, "savefig.facecolor": BG,
    "figure.figsize": (12, 6.75), "figure.dpi": 160,
    "font.family": "sans-serif",
    "font.sans-serif": ["Segoe UI", "Helvetica Neue", "Arial", "DejaVu Sans"],
    "text.color": INK, "axes.labelcolor": MUTED, "axes.edgecolor": AXIS,
    "xtick.color": MUTED, "ytick.color": MUTED,
    "xtick.labelsize": 9, "ytick.labelsize": 9,
    "axes.spines.top": False, "axes.spines.right": False,
    "axes.grid": True, "grid.color": GRID, "grid.linewidth": 0.6,
    "axes.axisbelow": True, "legend.frameon": False,
})

def frame(fig, title, subtitle, source):
    """Takeaway as the title, encoding as the subtitle, source in the corner."""
    fig.text(0.04, 0.955, title, fontsize=17, fontweight="bold", va="top")
    fig.text(0.04, 0.895, subtitle, fontsize=10.5, color=MUTED, va="top")
    fig.text(0.04, 0.025, source, fontsize=8, color=MUTED)
    fig.subplots_adjust(left=0.06, right=0.96, top=0.80, bottom=0.12)
