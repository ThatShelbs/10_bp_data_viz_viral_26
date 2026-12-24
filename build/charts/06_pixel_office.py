import numpy as np
import seaborn as sns
import matplotlib.pyplot as plt
from matplotlib.colors import to_rgba

ex = sns.load_dataset("exercise")
final = ex[ex["time"] == "30 min"].sort_values("pulse")

# One 8x8 sprite per behaviour. h hair, s skin, b shirt, d desk, m monitor, z snore
sprites = {
    "rest":    ("Asleep at desk", MUTED,
                ["......z.", ".....z..", "....z...", ".hhh....", ".hss.mm.", "bbbbbmm.", "dddddddd", "d......d"]),
    "walking": ("Wandering to the coffee machine", AQUA,
                ["..hhh...", "..sss...", "..sss...", ".bbbbb..", "s.bbb.s.", "..bbb...", "..b.b...", ".bb..b.."]),
    "running": ("Typing furiously", ORANGE,
                ["..hhh...", "..sss.mm", "..sss.mm", ".bbbb.mm", ".bbbss..", "dddddddd", "d......d", "d......d"]),
}
ink = {"h": "#3b2a20", "s": "#e8b98f", "d": "#8a6a45", "m": "#6aabf1", "z": INK, ".": (0, 0, 0, 0)}

fig, ax = plt.subplots(figsize=(12, 6.6))
frame(fig, "The Pixel Office: you can spot who is flat out without reading a number",
      "30 people from an exercise study, recast as office workers. Pose shows the activity; "
      "the bar overhead is pulse after 30 minutes (80\u2013150 bpm).",
      "Data: seaborn 'exercise'")
fig.subplots_adjust(left=0.03, right=0.97, top=0.80, bottom=0.07)

for row, (kind, (label, shirt, art)) in enumerate(sprites.items()):
    pixels = np.array([[to_rgba(shirt if ch == "b" else ink[ch]) for ch in line] for line in art])
    y0 = -row * 17
    ax.text(0, y0 + 12, label, fontsize=11, fontweight="bold", va="bottom")
    for i, pulse in enumerate(final.loc[final["kind"] == kind, "pulse"]):
        x0 = i * 11
        ax.imshow(pixels, extent=(x0, x0 + 8, y0, y0 + 8), interpolation="nearest")
        ax.barh(y0 + 10, 8, left=x0, height=0.9, color=GRID)
        ax.barh(y0 + 10, 8 * (pulse - 80) / 70, left=x0, height=0.9, color="#eb6263")
        ax.text(x0 + 8.6, y0 + 10, pulse, fontsize=7.5, color=MUTED, va="center")

ax.set(xlim=(-1, 111), ylim=(-35, 15))
ax.set_aspect("equal")
ax.axis("off")
plt.show()
