import seaborn as sns
import matplotlib.pyplot as plt
from matplotlib.colors import LinearSegmentedColormap
from matplotlib.patches import Polygon

grid = sns.load_dataset("flights").pivot(index="year", columns="month", values="passengers")
ramp = LinearSegmentedColormap.from_list("night", ["#0e3d7e", "#338ced", "#cce3fd"])
W, FLOOR = 0.7, 100                     # tower width; passengers (thousands) per floor

def iso(x, y, z=0):                      # grid position -> isometric screen position
    return (x - y) * 0.866, (x + y) * 0.5 + z / 120

fig, ax = plt.subplots(figsize=(12, 8))
frame(fig, "Flight City: every year, air travel built a taller skyline",
      "Monthly international airline passengers, 1949\u20131960. One tower per month; "
      "each floor is 100,000 passengers. Summer is the high-rise district.",
      "Data: seaborn 'flights' (Box & Jenkins airline series)")
fig.subplots_adjust(left=0.02, right=0.98, top=0.84, bottom=0.06)

towers = [(m, y, grid.iloc[y, m]) for y in range(12) for m in range(12)]
for m, y, p in sorted(towers, key=lambda t: -(t[0] + t[1])):          # back to front
    base = ramp((p - grid.values.min()) / (grid.values.max() - grid.values.min()))
    faces = {"left": ([(m, y + W), (m, y)], 0.55), "right": ([(m, y), (m + W, y)], 0.8)}
    for (a, b), shade in faces.values():
        wall = [iso(*a), iso(*b), iso(*b, p), iso(*a, p)]
        ax.add_patch(Polygon(wall, facecolor=[c * shade for c in base[:3]], edgecolor=BG, linewidth=0.4))
        for z in range(FLOOR, int(p), FLOOR):                         # floor lines
            ax.plot(*zip(iso(*a, z), iso(*b, z)), color=BG, linewidth=0.6)
    roof = [iso(m, y, p), iso(m + W, y, p), iso(m + W, y + W, p), iso(m, y + W, p)]
    ax.add_patch(Polygon(roof, facecolor=base, edgecolor=BG, linewidth=0.4))

for m, month in enumerate(grid.columns):
    ax.text(*iso(m + W / 2, -0.7), month, ha="center", va="top", fontsize=8.5, color=MUTED)
for y, year in enumerate(grid.index):
    ax.text(*iso(-0.7, y + W / 2), year, ha="center", va="top", fontsize=8.5, color=MUTED)
peak = grid.stack().idxmax()
ax.annotate(f"{peak[1]} {peak[0]}: {grid.values.max()},000 passengers",
            xy=iso(6 + W / 2, 11 + W / 2, grid.values.max()), xytext=(0, 26),
            textcoords="offset points", ha="center", fontsize=10,
            arrowprops=dict(arrowstyle="-", color=MUTED, linewidth=0.8))
ax.set_aspect("equal")
ax.autoscale_view()
ax.axis("off")
plt.show()
