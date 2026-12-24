import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch

tiles = [("TIME", "You sit through it", "#10 Timelapse of the Universe\n#1 Football Data Portraits"),
         ("SOUND", "You hear it", "#3 Train.Jazz"),
         ("PLAY", "You already know the controls", "#2 USA Civ"),
         ("BEHAVIOR", "You notice it sideways", "#6 Pixel Agents"),
         ("PARTICIPATION", "You are the data", "#5 Why Some People Mow a Lawn Better"),
         ("GENERATIVE AI", "A model paints it", "#7 Isometric NYC")]
fig, ax = plt.subplots(figsize=(12, 6.2))
frame(fig, "Six ways 2026 encoded data without touching an axis",
      "Position on an axis is still the most accurate channel there is (Cleveland & McGill, 1984). "
      "The year\u2019s most-shared work reached for these instead.",
      "Channels as described in this article")
fig.subplots_adjust(left=0.04, right=0.96, top=0.80, bottom=0.08)
for i, (name, verb, who) in enumerate(tiles):
    x, y = (i % 3) * 4.1, 2.3 - (i // 3) * 2.3
    ax.add_patch(FancyBboxPatch((x, y), 3.8, 2.0, boxstyle="round,pad=0,rounding_size=0.12",
                                facecolor="#222222", edgecolor=GRID, linewidth=1))
    ax.plot([x + 0.3, x + 0.3], [y + 1.45, y + 1.75], color=YELLOW, linewidth=3, solid_capstyle="round")
    ax.text(x + 0.45, y + 1.6, name, fontsize=9.5, color=MUTED, va="center", fontweight="bold")
    ax.text(x + 0.3, y + 1.05, verb, fontsize=15, fontweight="bold", va="center")
    ax.text(x + 0.3, y + 0.62, who, fontsize=9.5, color=MUTED, va="top", linespacing=1.4)
ax.set(xlim=(0, 12), ylim=(-0.05, 4.35))
ax.axis("off")
plt.show()
