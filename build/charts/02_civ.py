import numpy as np
import matplotlib.pyplot as plt
import matplotlib.patheffects as pe
from matplotlib.colors import LinearSegmentedColormap
from vega_datasets import data

def albers(lon, lat, lon0=-96, lat0=37.5, lat1=29.5, lat2=45.5):
    """Equal-area conic projection, so every hex covers the same amount of land."""
    lon, lat, lon0, lat0, lat1, lat2 = map(np.radians, (lon, lat, lon0, lat0, lat1, lat2))
    n = (np.sin(lat1) + np.sin(lat2)) / 2
    c = np.cos(lat1) ** 2 + 2 * n * np.sin(lat1)
    rho, rho0 = np.sqrt(c - 2 * n * np.sin(lat)) / n, np.sqrt(c - 2 * n * np.sin(lat0)) / n
    return rho * np.sin(n * (lon - lon0)), rho0 - rho * np.cos(n * (lon - lon0))

airports = data.airports()
airports = airports[airports["longitude"].between(-125, -66) & airports["latitude"].between(24, 50)].copy()
airports["x"], airports["y"] = albers(airports["longitude"], airports["latitude"])
flights = data.flights_airport().groupby("origin")["count"].sum()
capitals = airports.set_index("iata").join(flights, how="inner").nlargest(8, "count")

gold = LinearSegmentedColormap.from_list("gold", ["#3a2f12", "#d28e05", "#ffe9a8"])
fig, ax = plt.subplots(figsize=(12, 7.4))
frame(fig, "USA Civ at home: airports are the terrain, the busiest hubs are the capitals",
      f"{len(airports):,} airports in the lower 48, binned into equal-area hex tiles. Brighter gold means more "
      "airports; stars mark the eight hubs with the most departing flights.",
      "Data: vega_datasets 'airports' and 'flights_airport' (2008 US flights)")
fig.subplots_adjust(left=0.03, right=0.97, top=0.84, bottom=0.07)

tiles = ax.hexbin(airports["x"], airports["y"], gridsize=40, bins="log", mincnt=1,
                  cmap=gold, edgecolors=BG, linewidths=1)
ax.scatter(capitals["x"], capitals["y"], marker="*", s=260, color=INK, edgecolor=BG, linewidth=1, zorder=3)
for _, hub in capitals.iterrows():
    ax.text(hub["x"], hub["y"] + 0.012, hub["city"], ha="center", va="bottom", fontsize=10,
            fontweight="bold", path_effects=[pe.withStroke(linewidth=3, foreground=BG)])

bar = fig.colorbar(tiles, ax=ax, orientation="horizontal", fraction=0.03, pad=0.0,
                   anchor=(0.97, 2.6), shrink=0.22, ticks=[1, 3, 10])
bar.ax.set_xticklabels(["1", "3", "10"])
bar.ax.set_title("Airports per tile", fontsize=9, color=MUTED, loc="left")
bar.outline.set_visible(False)
ax.set_aspect("equal")
ax.axis("off")
plt.show()
