import numpy as np
import plotly.express as px
import matplotlib.pyplot as plt

gap = px.data.gapminder()
picks = {"United States": BLUE, "Germany": "#9887ef", "Brazil": AQUA,
         "China": ORANGE, "India": YELLOW, "Nigeria": "#e24d8b"}

fig = plt.figure(figsize=(12, 7.8))
ax = fig.add_subplot(projection="3d", computed_zorder=False)
frame(fig, "Up is time: all six countries climbed, but China leaned furthest",
      "A space-time cube. The floor is wealth vs life expectancy, height is the year (1952\u20132007). "
      "Each faint line is a country\u2019s shadow on the floor.",
      "Data: Gapminder, via plotly.express.data")
fig.subplots_adjust(left=0, right=1, top=0.90, bottom=0.0)

for country, color in picks.items():
    d = gap[gap["country"] == country]
    x, y, z = np.log10(d["gdpPercap"]), d["lifeExp"], d["year"]
    ax.plot(x, y, 1952, color=color, linewidth=1.5, alpha=0.35)                # shadow
    ax.plot([x.iloc[-1]] * 2, [y.iloc[-1]] * 2, [1952, 2007], color=color,
            linewidth=0.8, alpha=0.5, linestyle=(0, (2, 3)))                   # plumb line
    ax.plot(x, y, z, color=color, linewidth=2.5)
    ax.scatter(x.iloc[-1], y.iloc[-1], 2007, color=color, s=40, edgecolor=BG, linewidth=1.2)
    side = {"Germany": "right", "United States": "left"}.get(country, "center")
    ax.text(x.iloc[-1], y.iloc[-1], 2011, country, fontsize=10, ha=side)

dollars = [300, 1000, 3000, 10000, 30000]
ax.set_xticks(np.log10(dollars), ["$300", "$1k", "$3k", "$10k", "$30k"])
ax.set(xlim=np.log10([250, 50000]), ylim=(30, 85), zlim=(1952, 2007), zticks=range(1952, 2008, 11))
ax.set_xlabel("GDP per person (log scale)", labelpad=8)
ax.set_ylabel("Life expectancy (years)", labelpad=8)
for axis in (ax.xaxis, ax.yaxis, ax.zaxis):
    axis.set_pane_color(BG)
    axis.line.set_color(AXIS)
    axis._axinfo["grid"].update(color=GRID, linewidth=0.6)
ax.view_init(elev=18, azim=-58)
ax.set_box_aspect((1.25, 1, 0.9), zoom=1.12)
plt.show()
