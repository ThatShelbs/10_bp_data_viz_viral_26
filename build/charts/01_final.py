import json
from urllib.request import urlopen
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

base = "https://raw.githubusercontent.com/statsbomb/open-data/master/data"
matches = pd.json_normalize(json.load(urlopen(f"{base}/matches/43/106.json")))       # 2022 World Cup
final = matches[matches["competition_stage.name"] == "Final"].iloc[0]
events = pd.json_normalize(json.load(urlopen(f"{base}/events/{final['match_id']}.json")))
shots = events[(events["type.name"] == "Shot") & (events["period"] < 5)].copy()     # no shootout
shots["t"] = shots["minute"] + shots["second"] / 60
home, away = final["home_team.home_team_name"], final["away_team.away_team_name"]
lane = {home: 0.72, away: 0.28}          # each team's strip across the fabric, back to front
colors = {home: "#6aabf1", away: ORANGE}

minutes, depth = np.linspace(-3, 128, 600), np.linspace(1, 0, 64)
M, D = np.meshgrid(minutes, depth)
Z = sum(s["shot.statsbomb_xg"] * np.exp(-((M - s["t"]) / 1.6) ** 2 - ((D - lane[s["team.name"]]) / 0.11) ** 2)
        for _, s in shots.iterrows())

fig, ax = plt.subplots(figsize=(12, 6.75))
quiet = int(shots.loc[shots["team.name"] == away, "t"].min())
frame(fig, f"The 2022 World Cup final as terrain: {away} goes {quiet} minutes without a shot, then erupts",
      f"Every shot is a hill as tall as its xG, the chance it becomes a goal. {home} is the far ridge, {away} "
      "the near one. Labels mark the six goals; the shootout is left out.",
      "Data: StatsBomb Open Data")
fig.subplots_adjust(left=0.03, right=0.97, top=0.83, bottom=0.09)

LIFT, SLANT = 2.4, 10                    # ridge height and sideways shear, for the 3D look
for row, d in enumerate(depth):          # paint far threads first so near ones overlap them
    x, y = minutes + SLANT * d, d + Z[row] * LIFT / 4
    team = home if d > 0.5 else away
    ax.fill_between(x, d - 0.05, y, color=BG, zorder=row)
    ax.plot(x, y, color=colors[team], linewidth=0.9, alpha=0.35 + 0.65 * min(1, Z[row].max() * 4), zorder=row)

goals = shots[shots["shot.outcome.name"] == "Goal"].copy()
goals["burst"] = (goals["t"].diff() > 3).cumsum()                # goals minutes apart share a label
for _, burst in goals.groupby("burst"):
    g, d = burst.iloc[0], lane[burst.iloc[0]["team.name"]]
    who = next(n for n in ("Messi", "Di María", "Mbappé") if n in g["player.name"])
    when = " + ".join(f"{m + 1}\u2032{' (pen)' if kind == 'Penalty' else ''}"
                      for m, kind in zip(burst["minute"], burst["shot.type.name"]))
    peak = Z[np.abs(depth - d).argmin(), np.abs(minutes - g["t"]).argmin()]
    ax.text(g["t"] + SLANT * d, d + peak * LIFT / 4 + 0.03, f"{who} {when}", ha="center", va="bottom",
            fontsize=9.5, zorder=99, bbox=dict(facecolor=BG, edgecolor="none", pad=1.5))

for minute, label in [(0, "Kick-off"), (45, "Half-time"), (90, "Full time"), (120, "End of extra time")]:
    ax.text(minute, -0.06, label, ha="center", va="top", fontsize=9, color=MUTED)
ax.text(-4 + SLANT * lane[home], lane[home], home, ha="right", va="center", fontsize=11, fontweight="bold")
ax.text(-4 + SLANT * lane[away], lane[away], away, ha="right", va="center", fontsize=11, fontweight="bold")
ax.set(xlim=(-16, 142), ylim=(-0.14, 1.5))
ax.axis("off")
plt.show()
