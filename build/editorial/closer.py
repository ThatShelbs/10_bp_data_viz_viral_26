import numpy as np
import matplotlib.pyplot as plt
from matplotlib.patches import Ellipse, Rectangle

PAPER, INKP, RED = "#f5f0e6", "#1d1a16", "#b3261e"
SERIF, MUSIC = ["Georgia", "Times New Roman", "DejaVu Serif"], ["Segoe UI Symbol", "DejaVu Sans"]
fig = plt.figure(figsize=(12, 6.75), facecolor=PAPER)
ax = fig.add_axes([0, 0, 1, 1], facecolor=PAPER)
ax.set(xlim=(0, 96), ylim=(-23, 31)); ax.set_aspect("equal"); ax.axis("off"); ax.grid(False)
T = dict(color=INKP, family=SERIF)

ax.text(48, 25.5, "Q4 Revenue Forecast", fontsize=30, fontweight="bold", ha="center", va="center", **T)
ax.text(48, 21.3, "arranged for solo trombone", fontsize=15, style="italic", ha="center", va="center", **T)
ax.text(10, 15.2, "Adagio, pending approval", fontsize=12.5, fontweight="bold", va="center", **T)
ax.text(86, 15.2, "arr. Finance Dept.", fontsize=11.5, ha="right", va="center", **T)

S = 1.7                                   # distance between staff lines
X0, X1 = 10, 86
def y(p): return p * S                    # staff position: 0 = bottom line, 4 = top line
for p in range(5):
    ax.plot([X0, X1], [y(p), y(p)], color=INKP, linewidth=1.1)
ax.plot([X0, X0], [y(0), y(4)], color=INKP, linewidth=1.3)
ax.text(X0 + 0.6, y(1.72), "\U0001D122", fontsize=50, family=MUSIC, color=INKP, va="center")
for digit, p in (("3", 3), ("4", 1)):
    ax.text(X0 + 9.3, y(p) - 0.12, digit, fontsize=27, fontweight="bold", ha="center", va="center", **T)

bars = [("Q1", [1, 1.5, 2], "mp  cautiously"), ("Q2", [2.5, 3, 3.5], "cresc. per the board"),
        ("Q3", [4, 4, 3.5], "ff  con hockey stick"), ("Q4", [2.5, 1, -1], "dim. al niente")]
start, width = X0 + 13, (X1 - X0 - 13) / 4
for b, (label, notes, mood) in enumerate(bars):
    left = start + b * width
    ax.add_patch(Rectangle((left + 0.9, y(4) + 2.6), 3.6, 2.5, fill=False, edgecolor=INKP, linewidth=1.2))
    ax.text(left + 2.7, y(4) + 3.8, label, fontsize=12, fontweight="bold", ha="center", va="center", **T)
    ax.text(left + 1.6, y(0) - 5.2, mood, fontsize=12, style="italic", fontweight="bold", va="center", **T)
    if b < 3:
        ax.plot([left + width] * 2, [y(0), y(4)], color=INKP, linewidth=1.1)
    for n, p in enumerate(notes):
        x = left + 3.2 + n * (width - 4) / 3
        last = b == 3 and n == 2
        ax.add_patch(Ellipse((x, y(p)), 2.15, 1.5, angle=22, facecolor=PAPER if last else INKP,
                             edgecolor=INKP, linewidth=2.0, zorder=3))
        if p <= -1:
            ax.plot([x - 1.8, x + 1.8], [y(-1), y(-1)], color=INKP, linewidth=1.1, zorder=2)
        up = p < 2
        sx = x + 0.98 if up else x - 0.98
        ax.plot([sx, sx], [y(p) + (0.25 if up else -0.25), y(p) + (5.6 if up else -5.6)], color=INKP, linewidth=1.3)
ax.plot([X1 - 0.9] * 2, [y(0), y(4)], color=INKP, linewidth=1.1)
ax.add_patch(Rectangle((X1 - 0.45, y(0)), 0.45, y(4), color=INKP))

# the glissando: December slides off the page
gx = np.linspace(0, 1, 200)
lastx = start + 3 * width + 3.2 + 2 * (width - 4) / 3
ax.plot(lastx + 1.6 + gx * 6.5, y(-1) - 0.4 - gx * 9 + 0.35 * np.sin(gx * 34), color=INKP, linewidth=1.4)
ax.text(lastx + 5.6, y(-1) - 3.2, "gliss.", fontsize=11, style="italic", **T)
ax.text(lastx - 13.5, y(-1) - 9.6, "wah     wah     waaaaah", fontsize=13, style="italic", color=RED, family=SERIF)

# it is still a chart: staff lines are gridlines
for p in range(5):
    ax.text(X1 + 1.2, y(p), f"${2 + 2 * p}M", fontsize=9, va="center", color="#6b645a", family=SERIF)
ax.text(X1 + 1.2, y(4) + 2.0, "monthly\nrevenue", fontsize=8.5, va="bottom", color="#6b645a", family=SERIF, linespacing=1.1)

ax.plot([10, 86], [-15.2, -15.2], color="#cfc6b4", linewidth=1)
ax.text(48, -18.6, "\u201cYou asked for a bar chart. I counted. This is four bars.\u201d", fontsize=17,
        fontweight="bold", style="italic", ha="center", va="center", **T)
plt.show()
