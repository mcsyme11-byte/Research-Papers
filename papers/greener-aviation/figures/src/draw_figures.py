"""Draws the three figures in Greener Aviation from published data.

  figures/co2-intensity-by-class.png  ICCT (Graver, Rutherford and Zheng, 2020), Table 7(c): g CO2 per RPK, 2019.
  figures/specific-energy.png         ICCT (Mukhopadhaya and Graver, 2022): Li-ion pack 250 Wh/kg, Jet A 43 MJ/kg;
                                      Viswanathan et al. (2022): packs approaching 600 Wh/kg possible in a decade;
                                      Schafer et al. (2019): 800 Wh/kg for an A320/737-sized aircraft up to 600 nmi.
  figures/electric-range.png          ICCT (Mukhopadhaya and Graver, 2022), Table 6: cruise range after reserves.
Run from the paper's folder:  python3 figures/src/draw_figures.py
(c) 2026 Malcolm Syme · mcsyme11@gmail.com
"""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

NAVY, BRASS, SAND = "#141B26", "#7E6A45", "#E8DDC2"
plt.rcParams.update({"font.family": "serif", "font.size": 9, "axes.edgecolor": NAVY, "axes.labelcolor": NAVY,
                     "xtick.color": NAVY, "ytick.color": NAVY, "text.color": NAVY})
DPI = 220


def tidy(ax):
    ax.spines[["top", "right"]].set_visible(False)


def co2_intensity():
    classes = ["Narrowbody", "Widebody", "Regional", "All passenger\naircraft"]
    g_per_rpk = [86, 89, 162, 90]
    fig, ax = plt.subplots(figsize=(6.5, 2.6), dpi=DPI)
    bars = ax.barh(classes[::-1], g_per_rpk[::-1], color=[BRASS, SAND, SAND, SAND], edgecolor=NAVY, lw=0.8)
    for b, v in zip(bars, g_per_rpk[::-1]):
        ax.text(v + 2, b.get_y() + b.get_height() / 2, f"{v} g", va="center")
    ax.set_xlabel("Grams of CO$_2$ per revenue passenger-kilometre (2019)")
    ax.set_xlim(0, 185)
    tidy(ax)
    fig.tight_layout()
    fig.savefig("figures/co2-intensity-by-class.png", transparent=True)


def specific_energy():
    labels = ["Li-ion battery pack today", "Pack target within a decade",
              "Pack needed: A320-sized aircraft, 600 nmi", "Jet fuel (43 MJ/kg)"]
    wh_per_kg = [250, 600, 800, 11900]
    fig, ax = plt.subplots(figsize=(6.5, 2.6), dpi=DPI)
    bars = ax.barh(labels[::-1], wh_per_kg[::-1], color=[BRASS, SAND, SAND, SAND], edgecolor=NAVY, lw=0.8)
    for b, v in zip(bars, wh_per_kg[::-1]):
        ax.text(v * 1.12, b.get_y() + b.get_height() / 2, f"{v:,} Wh/kg", va="center")
    ax.set_xscale("log")
    ax.set_xlim(100, 60000)
    ax.set_xlabel("Specific energy (Wh/kg, logarithmic scale)")
    tidy(ax)
    fig.tight_layout()
    fig.savefig("figures/specific-energy.png", transparent=True)


def electric_range():
    names = ["9 seats", "19 seats", "90 seats"]
    at250, at500 = [140, 48, 9], [495, 310, 281]
    x = range(len(names))
    w = 0.38
    fig, ax = plt.subplots(figsize=(6.5, 2.8), dpi=DPI)
    a = ax.bar([i - w / 2 for i in x], at250, w, color=SAND, edgecolor=NAVY, lw=0.8, label="250 Wh/kg (today)")
    b = ax.bar([i + w / 2 for i in x], at500, w, color=BRASS, edgecolor=NAVY, lw=0.8, label="500 Wh/kg")
    for bars in (a, b):
        for bar in bars:
            ax.text(bar.get_x() + bar.get_width() / 2, bar.get_height() + 8, f"{bar.get_height():.0f} km",
                    ha="center")
    ax.set_xticks(list(x), names)
    ax.set_ylabel("Cruise range after reserves (km)")
    ax.set_ylim(0, 580)
    ax.legend(frameon=False, loc="upper right")
    tidy(ax)
    fig.tight_layout()
    fig.savefig("figures/electric-range.png", transparent=True)


if __name__ == "__main__":
    co2_intensity()
    specific_energy()
    electric_range()
