import math
import matplotlib.pyplot as plt

AGE, RUNTIME = 13.8e9, 600        # years of universe, seconds of video
events = [("Big Bang", 13.8e9), ("First stars", 13.6e9), ("Sun ignites", 4.6e9),
          ("Earth forms", 4.54e9), ("First life", 3.7e9), ("First dinosaurs", 2.3e8),
          ("Dinosaurs exit", 6.6e7), ("Homo sapiens", 3e5), ("Farming", 1.2e4)]

def seconds(years_ago):
    return RUNTIME * (1 - years_ago / AGE)

def stamp(years_ago):             # truncate, never round up to 10:00
    s = math.floor(seconds(years_ago) * 100) / 100
    return f"{int(s // 60)}:{s % 60:05.2f}"

fig, (video, log) = plt.subplots(2, 1, gridspec_kw={"hspace": 0.5})
frame(fig, "Squeeze 13.8 billion years into ten minutes and humans get 13 milliseconds",
      "Top: where each milestone lands in a ten-minute timelapse. "
      "Bottom: the same milestones on a log scale, the only way to see the ending.",
      "Dates: widely cited consensus estimates (Planck 2018, USGS, Smithsonian)")

panels = [(video, [seconds(y) for _, y in events], 5, "AS A 10-MINUTE VIDEO"),
          (log, [y for _, y in events], 9, "ON A LOG SCALE (YEARS AGO)")]
for ax, xs, n_labels, name in panels:
    ax.axhline(0, color=AXIS, linewidth=1.5, zorder=1)
    ax.scatter(xs, [0] * len(xs), s=60, color=YELLOW, edgecolor=BG, linewidth=1.5, zorder=3)
    for i, ((label, years), x) in enumerate(zip(events[:n_labels], xs)):
        h = [1, -1, 3.2, -3.2][i % 4]
        ax.plot([x, x], [0, h], color=AXIS, linewidth=0.8, zorder=2)
        ax.text(x, h * 1.12, f"{label}\n{stamp(years)}", ha="center", fontsize=9,
                va="bottom" if h > 0 else "top", linespacing=1.3)
    ax.set_title(name, loc="left", fontsize=8.5, color=MUTED, pad=14)
    ax.set(ylim=(-6, 6), yticks=[])
    ax.grid(False)
    ax.spines[["left", "bottom"]].set_visible(False)

video.set(xlim=(-25, 625), xticks=range(0, 601, 120),
          xticklabels=[f"{m}:00" for m in range(0, 11, 2)])
video.annotate("Dinosaurs, humans and farming\nall happen in the last 10 seconds",
               xy=(598, 0.4), xytext=(545, 3.8), ha="center", fontsize=9, color=INK,
               arrowprops=dict(arrowstyle="-", color=MUTED, linewidth=0.8))
log.set(xscale="log", xlim=(3e10, 4e3))
log.set_xticks([1e10, 1e9, 1e8, 1e7, 1e6, 1e5, 1e4],
               ["10B", "1B", "100M", "10M", "1M", "100K", "10K"])
log.minorticks_off()
plt.show()
