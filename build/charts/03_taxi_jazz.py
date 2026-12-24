import numpy as np
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
from scipy.io import wavfile

taxis = sns.load_dataset("taxis")
taxis["hour"] = pd.to_datetime(taxis["pickup"]).dt.hour
counts = taxis.groupby(["hour", "color"]).size().unstack(fill_value=0)

PENTATONIC = np.array([0, 2, 4, 7, 9, 12, 14, 16, 19, 21])       # two octaves, in semitones
voices = {"yellow": ("Yellow cabs: melody", "#f2c230", 60),     # root note C4
          "green": ("Green cabs: bass line", "#0aac23", 36)}    # root note C2

def to_notes(series, root):               # busiest hour -> highest note of the scale
    step = np.round((series - series.min()) / (series.max() - series.min()) * 9).astype(int)
    return root + PENTATONIC[step]

def tone(midi, seconds=0.3, rate=22050):  # a plucked note with two soft overtones
    t = np.linspace(0, seconds, int(rate * seconds), endpoint=False)
    f = 440 * 2 ** ((midi - 69) / 12)
    wave = np.sin(2 * np.pi * f * t) + 0.4 * np.sin(4 * np.pi * f * t) + 0.2 * np.sin(6 * np.pi * f * t)
    return wave * np.exp(-7 * t)

fig, ax = plt.subplots()
frame(fig, "New York\u2019s taxi day, played as a duet: a hush at 5 AM, a crescendo at rush hour",
      f"Pickups per hour become pitch on a C-major pentatonic scale; the busier the hour, the higher the note. "
      f"{len(taxis):,} rides, March 2019.",
      "Data: seaborn 'taxis' (NYC TLC). Audio saved to taxi_jazz.wav")

mix = 0
for cab, (label, color, root) in voices.items():
    notes = to_notes(counts[cab], root)
    mix = mix + np.concatenate([tone(n) for n in notes])
    ax.barh(notes, 0.9, left=counts.index + 0.05, height=0.9, color=color)
    ax.text(24.3, notes[-1], label, va="center", fontsize=10)
    peak = counts[cab].idxmax()
    ax.text(peak + 0.5, notes[peak] + 1.1, f"{counts[cab].max()} pickups", ha="center", fontsize=9, color=MUTED)
wavfile.write("taxi_jazz.wav", 22050, (mix / np.abs(mix).max() * 0.8 * 32767).astype(np.int16))

c_notes = {36: "C2", 48: "C3", 60: "C4", 72: "C5"}
ax.set_yticks(list(c_notes), list(c_notes.values()))
ax.set_xticks(np.arange(0, 24, 3) + 0.5, ["12 AM", "3 AM", "6 AM", "9 AM", "12 PM", "3 PM", "6 PM", "9 PM"])
ax.set(xlim=(0, 24), ylim=(34, 84), ylabel="Pitch")
ax.tick_params(length=0)
ax.grid(axis="x", visible=False)
ax.spines[["left", "bottom"]].set_visible(False)
fig.subplots_adjust(right=0.85)
plt.show()
