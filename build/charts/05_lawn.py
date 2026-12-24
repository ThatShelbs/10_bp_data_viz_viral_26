import numpy as np
import matplotlib.pyplot as plt
from matplotlib.colors import ListedColormap
from sklearn.datasets import load_digits

digits = load_digits()
lawn = digits.images[np.where(digits.target == 8)[0][0]] >= 8      # bright pixels are grass
grass = [(int(r), int(c)) for r, c in zip(*np.nonzero(lawn))]

def snake(cells, by):                    # sweep back and forth along rows (0) or columns (1)
    path = []
    for i in range(8):
        line = sorted((c for c in cells if c[by] == i), key=lambda c: c[1 - by], reverse=i % 2 == 1)
        path += line
    return path

def nearest(cells):                      # always walk to the closest unmowed square
    path, todo = [cells[0]], set(cells[1:])
    while todo:
        r, c = path[-1]
        path.append(min(todo, key=lambda t: (abs(t[0] - r) + abs(t[1] - c), t)))
        todo.remove(path[-1])
    return path

plans = {"Snake the rows": snake(grass, 0), "Snake the columns": snake(grass, 1),
         "Always mow the nearest square": nearest(grass)}
walked = {name: sum(abs(a[0] - b[0]) + abs(a[1] - b[1]) for a, b in zip(p, p[1:]))
          for name, p in plans.items()}
best = min(walked, key=walked.get)

fig, axes = plt.subplots(1, 3, figsize=(12, 5.9))
frame(fig, f"Same lawn, three plans: \u201c{best.lower()}\u201d wastes the fewest steps",
      f"A handwritten 8 turned into a {len(grass)}-square lawn. A perfect mow walks {len(grass) - 1} squares; "
      "orange dashes are wasted trips across dirt or cut grass.",
      "Data: scikit-learn 'digits' (UCI handwritten digits)")
fig.subplots_adjust(left=0.04, right=0.96, top=0.74, bottom=0.11, wspace=0.08)

for ax, (name, path) in zip(axes, plans.items()):
    ax.imshow(lawn, cmap=ListedColormap(["#262626", "#1f6b33"]))
    for (r0, c0), (r1, c1) in zip(path, path[1:]):
        hop = abs(r0 - r1) + abs(c0 - c1) > 1
        ax.plot([c0, c1], [r0, r1], color=ORANGE if hop else INK, linewidth=2,
                linestyle=(0, (2, 2)) if hop else "-", solid_capstyle="round")
    ax.scatter(path[0][1], path[0][0], s=90, color=INK, zorder=3)
    ax.scatter(path[-1][1], path[-1][0], s=90, color=INK, marker="s", zorder=3)
    ax.set_xticks(np.arange(-0.5, 8), minor=True)
    ax.set_yticks(np.arange(-0.5, 8), minor=True)
    ax.grid(which="minor", color=BG, linewidth=2)
    ax.grid(which="major", visible=False)
    ax.tick_params(which="both", length=0, labelbottom=False, labelleft=False)
    ax.spines[:].set_visible(False)
    extra = walked[name] - (len(grass) - 1)
    ax.set_title(f"{name}\n", loc="left", fontsize=12, fontweight="bold" if name == best else "normal")
    ax.text(0, 1.03, f"{walked[name]} squares walked, {extra} wasted", transform=ax.transAxes,
            fontsize=10, color=MUTED)
axes[0].text(0, -0.06, "\u25cf start   \u25a0 finish", transform=axes[0].transAxes, fontsize=9, color=MUTED)
plt.show()
