import numpy as np
import seaborn as sns
import matplotlib.pyplot as plt

planets = sns.load_dataset("planets").dropna(subset=["distance"])
planets["light_years"] = planets["distance"] * 3.2616          # parsecs -> ly
planets["jitter_year"] = planets["year"] + np.random.default_rng(7).uniform(-0.35, 0.35, len(planets))
methods = {"Radial Velocity": BLUE, "Transit": ORANGE, "Imaging": AQUA}

fig, ax = plt.subplots()
frame(fig, "Each new way of finding planets reached deeper into the galaxy",
      f"{len(planets)} exoplanets by discovery year and distance from Earth, 1989\u20132014. "
      "One dot per planet, coloured by detection method.",
      "Data: seaborn 'planets' (NASA Exoplanet Archive)")

planets["group"] = planets["method"].where(planets["method"].isin(methods), "Other methods")
for method, color in {**methods, "Other methods": MUTED}.items():
    rows = planets[planets["group"] == method]
    ax.scatter(rows["jitter_year"], rows["light_years"], s=22, color=color, alpha=0.8,
               edgecolor=BG, linewidth=0.5, label=method)

ax.axvline(2009, color=AXIS, linewidth=1, linestyle=(0, (4, 3)))
ax.text(2008.8, 22000, "Kepler launches, 2009", ha="right", va="top", fontsize=9)
ax.annotate("Kepler stares at one patch of sky\nhundreds of light-years out",
            xy=(2012.3, 2600), xytext=(2002.6, 5200), fontsize=9, va="center", ha="right",
            arrowprops=dict(arrowstyle="-", color=MUTED, linewidth=0.8))
ax.annotate("For 15 years, the wobble method\nonly worked on our neighbours",
            xy=(1998.5, 55), xytext=(1994.2, 600), fontsize=9, va="center", ha="center",
            arrowprops=dict(arrowstyle="-", color=MUTED, linewidth=0.8))

ax.set(yscale="log", ylim=(3, 40000), xlim=(1988, 2015.2), ylabel="Distance from Earth (light-years)")
ax.set_yticks([10, 100, 1000, 10000], ["10", "100", "1,000", "10,000"])
ax.minorticks_off()
ax.grid(axis="x", visible=False)
ax.legend(loc="upper left", fontsize=9, handletextpad=0.2, borderaxespad=0.2, markerscale=1.5)
plt.show()
