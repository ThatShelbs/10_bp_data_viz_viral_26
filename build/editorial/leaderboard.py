import matplotlib.pyplot as plt

rows = [
    (1, "Football Data Portraits", "Alexander Bogachev", "Matches as 3D fabric terrain", "9M", "social views", 10.0),
    (2, "USA Civ", "Andrej Karpathy", "A country as a strategy game", "3.4M", "post views", 10.0),
    (3, "Train.Jazz", "Joshua Wolk", "Live subway data as jazz", "398", "HN points, plus NPR", 9.9),
    (4, "God\u2019s Eye View", "Bilawal Sidhu", "A 4D event reconstruction", "32M+", "views and plays", 9.9),
    (5, "Why Some People Mow a Lawn Better", "The Pudding", "The audience is the dataset", "30,954", "players", 9.8),
    (6, "Pixel Agents", "pixel-agents.com", "AI agents as office workers", "199K", "installs", 9.7),
    (7, "Isometric NYC", "Andy Coenen", "A city redrawn by a model", "1,325", "HN points", 9.6),
    (8, "World Monitor", "Elie Habib", "The whole planet on one live map", "2M+", "visitors", 9.5),
    (9, "Artemis II Photo Timeline", "Hank Green", "Photos pinned in time and space", "370", "HN points", 9.4),
    (10, "Timelapse of the Universe", "melodysheep", "13.8 billion years in ten minutes", "1.9M", "views", 9.3),
]
fig, ax = plt.subplots(figsize=(12, 7.6))
frame(fig, "The 2026 leaderboard: ten projects, five ways of counting \u201cviral\u201d",
      "Ranked by my score for originality, visual execution, technical innovation and demonstrated popularity. "
      "Reach stays in each project\u2019s own unit.",
      "Scores are editorial judgement, not measurement. Reach figures as reported by each creator or publication.")
fig.subplots_adjust(left=0.04, right=0.96, top=0.80, bottom=0.08)
X = dict(rank=0.2, name=1.0, what=5.3, reach=9.05, unit=9.2, s0=11.0, s1=12.6)
for x, head, ha in [(X["rank"], "RANK", "center"), (X["name"], "PROJECT", "left"), (X["what"], "THE IDEA", "left"),
                    (X["reach"], "REACH", "right"), (X["s0"], "SCORE (OUT OF 10)", "left")]:
    ax.text(x, 0.35, head, fontsize=8.5, color=MUTED, ha=ha, va="center")
ax.plot([0, 13], [0.75, 0.75], color=AXIS, linewidth=1)
for i, (rank, name, who, what, reach, unit, score) in enumerate(rows):
    y = i + 1.4
    if i: ax.plot([0, 13], [y - 0.5, y - 0.5], color=GRID, linewidth=0.6)
    ax.text(X["rank"], y, rank, fontsize=13, fontweight="bold", ha="center", va="center", color=YELLOW if rank == 1 else INK)
    ax.text(X["name"], y - 0.14, name, fontsize=11.5, fontweight="bold", va="center")
    ax.text(X["name"], y + 0.2, who, fontsize=9, color=MUTED, va="center")
    ax.text(X["what"], y, what, fontsize=10.5, va="center")
    ax.text(X["reach"], y, reach, fontsize=11.5, fontweight="bold", ha="right", va="center")
    ax.text(X["unit"], y, unit, fontsize=9.5, color=MUTED, va="center")
    sx = X["s0"] + (score - 9) * (X["s1"] - X["s0"] - 0.45)
    ax.plot([X["s0"], X["s0"] + X["s1"] - X["s0"] - 0.45], [y, y], color=GRID, linewidth=3, solid_capstyle="round")
    ax.plot([X["s0"], sx], [y, y], color=BLUE, linewidth=3, solid_capstyle="round")
    ax.scatter(sx, y, s=70, color=BLUE, edgecolor=BG, linewidth=1.5, zorder=3)
    ax.text(13, y, f"{score:g}" if score < 10 else "10", fontsize=11.5, fontweight="bold", ha="right", va="center")
ax.text(X["s0"], 11.15, "9.0", fontsize=8, color=MUTED, ha="center")
ax.text(X["s1"] - 0.45, 11.15, "10", fontsize=8, color=MUTED, ha="center")
ax.set(xlim=(0, 13), ylim=(11.3, 0))
ax.axis("off")
plt.show()
