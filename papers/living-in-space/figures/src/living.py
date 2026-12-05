"""Living in Space: the paper's own numbers and figures.

Run from the paper's folder:  python3 figures/src/living.py
Writes figures/src/results.json (every number the paper works out itself) and draws four figures:

  figures/weightless-time.png   how long each way of making weightlessness lasts (NASA Glenn, ESA, NASA HRP data)
  figures/bone-loss.png         bone density change over a six-month mission at the reported average rates
  figures/clinostat.png         schematic of a one-axis clinostat (principle from Herranz et al., 2013)
  figures/suit-pressures.png    cabin, airlock and spacesuit pressures (NASA OCHMO-TB-037, NASA EMU fact sheet,
                                Gernhardt et al.)

Every input below is copied from a cited source; the comments say which one.

© 2026 Malcolm Syme · mcsyme11@gmail.com
"""
import json
import math
import os

HERE = os.path.dirname(os.path.abspath(__file__))
FIG = os.path.dirname(HERE)

G0 = 9.80665            # m/s², standard gravity (NASA Earth Fact Sheet, CODATA 2018)
R_EARTH = 6371.0        # km, volumetric mean radius (NASA Earth Fact Sheet)
GM = 398600.0           # km³/s², 0.39860 × 10^6 (NASA Earth Fact Sheet)
MILE = 1.609344         # km per statute mile (exact)
FOOT = 0.3048           # m per foot (exact)
PSI = 6.894757          # kPa per psi
LBF = 4.448222          # N per pound-force
DAY = 86400.0           # s

# Weightless time by platform, in seconds
PLATFORMS = [
    # label, seconds, source key
    ("NASA Glenn 2.2 Second Drop Tower", 2.2, "glenn_22"),
    ("NASA Glenn Zero Gravity Research Facility", 5.18, "glenn_zgrf"),
    ("One parabola, Airbus A310 Zero-G", 20.0, "esa_a310"),
    ("Texus sounding rocket", 6 * 60.0, "esa_texus"),
    ("One parabolic flight (31 parabolas, added up)", 31 * 20.0, "esa_a310"),
    ("Longest ESA sounding-rocket flights", 13 * 60.0, "esa_sounding"),
    ("Typical ISS mission (about six months)", 182.6 * DAY, "nasa_healthfaq"),
    ("Mars mission, total time away (about three years)", 3 * 365.25 * DAY, "nasa_distance"),
]


def human(s):
    if s < 120:
        return f"{s:g} s"
    if s < 3600:
        return f"{s / 60:.0f} min"
    if s < 2 * 365 * DAY:
        return f"{s / (30.44 * DAY):.0f} months"
    return f"{s / (365.25 * DAY):.0f} years"


def main():
    r = {}
    # Free fall in a drop tower: h = ½ g t²  →  t = √(2h/g)
    r["drop_time_132m_s"] = math.sqrt(2 * 132 / G0)          # Zero Gravity Research Facility, 132 m
    r["drop_time_24m_s"] = math.sqrt(2 * 24 / G0)            # 2.2 Second Drop Tower, 24 m
    # Speed at the end of the 132 m fall: v = g t
    r["drop_speed_132m_ms"] = G0 * r["drop_time_132m_s"]
    r["drop_speed_132m_kmh"] = r["drop_speed_132m_ms"] * 3.6
    # Gravity at the ISS's altitude, inverse-square law, about 250 miles
    h = 250 * MILE
    r["iss_altitude_km"] = h
    r["gravity_ratio_at_iss"] = (R_EARTH / (R_EARTH + h)) ** 2
    # Circular orbit at that altitude: v = √(GM/r), T = 2πr/v
    rr = R_EARTH + h
    r["orbit_speed_kms"] = math.sqrt(GM / rr)
    r["orbit_period_min"] = 2 * math.pi * rr / r["orbit_speed_kms"] / 60
    r["five_miles_per_s_kms"] = 5 * MILE
    # One parabolic flight: 31 parabolas of about 20 s
    r["parabolic_flight_total_s"] = 31 * 20.0
    r["parabolic_flight_total_min"] = 31 * 20.0 / 60
    # Bone: six months at 1 to 1.5 % per month; an elderly person at 1 % per year
    r["bone_6mo_low_pct"] = 6 * 1.0
    r["bone_6mo_high_pct"] = 6 * 1.5
    r["bone_elderly_6mo_pct"] = 1.0 * 6 / 12
    r["bone_ratio_month_to_year"] = 12
    # Exercise device and suit conversions
    r["ared_600lbf_kN"] = 600 * LBF / 1000
    r["lcvg_300ft_m"] = 300 * FOOT
    r["suit_temp_minus250F_C"] = (-250 - 32) * 5 / 9
    r["suit_temp_250F_C"] = (250 - 32) * 5 / 9
    r["psi_14_7_kPa"] = 14.7 * PSI
    r["psi_10_2_kPa"] = 10.2 * PSI
    r["psi_4_3_kPa"] = 4.3 * PSI
    r["psi_3_75_kPa"] = 3.75 * PSI
    r["suit_to_cabin_ratio"] = 4.3 / 14.7
    r["orion_vs_iss_exercise_mass_ratio"] = 1800 / 14
    # Distance and delay to Mars
    r["mars_140e6_miles_km"] = 140e6 * MILE
    r["light_time_20min_distance_km"] = 299792.458 * 20 * 60
    # Plant pillows: VEG-01A and VEG-01B harvested at day 33
    r["platform_seconds"] = {k: v for k, v, _ in PLATFORMS}
    r["iss_six_months_s"] = 182.6 * DAY
    r["mars_three_years_s"] = 3 * 365.25 * DAY
    r["iss_to_tower_ratio"] = r["iss_six_months_s"] / 5.18
    with open(os.path.join(HERE, "results.json"), "w") as f:
        json.dump(r, f, indent=1, ensure_ascii=False)
    return r


def style():
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    plt.rcParams.update({"font.family": "serif", "font.size": 9, "axes.spines.top": False,
                         "axes.spines.right": False, "axes.edgecolor": "#141B26", "axes.labelcolor": "#141B26",
                         "xtick.color": "#141B26", "ytick.color": "#141B26", "text.color": "#141B26"})
    return plt


NAVY, BRASS, SAND, GREY = "#141B26", "#7E6A45", "#E8DDC2", "#8A8F99"


def fig_weightless(plt):
    fig, ax = plt.subplots(figsize=(6.4, 3.4), dpi=220)
    labels = [p[0] for p in PLATFORMS][::-1]
    secs = [p[1] for p in PLATFORMS][::-1]
    colours = [NAVY if "Mars" not in l and "ISS" not in l else BRASS for l in labels]
    ax.barh(labels, secs, color=colours, height=0.6)
    ax.set_xscale("log")
    ax.set_xlim(1, 3e9)
    for y, s in enumerate(secs):
        ax.text(s * 1.35, y, human(s), va="center", fontsize=8)
    ax.set_xlabel("Time in weightlessness (s, logarithmic scale)")
    ticks = [1, 60, 3600, DAY, 365.25 * DAY]
    sec = ax.secondary_xaxis("top")
    sec.set_xticks(ticks)
    sec.set_xticklabels(["1 s", "1 min", "1 h", "1 day", "1 year"], fontsize=7.5)
    sec.tick_params(colors=BRASS)
    sec.spines["top"].set_color(BRASS)
    ax.tick_params(axis="y", length=0)
    fig.tight_layout()
    fig.savefig(os.path.join(FIG, "weightless-time.png"))
    plt.close(fig)


def fig_bone(plt):
    fig, ax = plt.subplots(figsize=(6.4, 3.0), dpi=220)
    m = [0, 6]
    ax.fill_between(m, [0, -6], [0, -9], color=SAND, label="Astronaut, 1 to 1.5 % per month (average)")
    ax.plot(m, [0, -6], color=NAVY, lw=1)
    ax.plot(m, [0, -9], color=NAVY, lw=1)
    ax.plot(m, [0, -0.5], color=BRASS, lw=1.6, ls="--", label="Elderly person on Earth, about 1 % per year")
    ax.text(6.08, -6, "−6 %", va="center", fontsize=8)
    ax.text(6.08, -9, "−9 %", va="center", fontsize=8)
    ax.text(6.08, -0.5, "−0.5 %", va="center", fontsize=8, color=BRASS)
    ax.set_xlim(0, 6.9)
    ax.set_ylim(-10, 0.5)
    ax.set_xlabel("Months in microgravity")
    ax.set_ylabel("Change in bone density (%)")
    ax.legend(frameon=False, loc="lower left", fontsize=8)
    fig.tight_layout()
    fig.savefig(os.path.join(FIG, "bone-loss.png"))
    plt.close(fig)


def fig_clinostat(plt):
    from matplotlib.patches import Circle, FancyArrowPatch, Rectangle
    fig, (a, b) = plt.subplots(1, 2, figsize=(6.4, 3.0), dpi=220, gridspec_kw=dict(width_ratios=[1, 1.6]))
    for ax in (a, b):
        ax.set_aspect("equal")
        ax.axis("off")

    def seedling(ax, x, y, ang, scale=1.0):
        """A seed with a root along angle ang (degrees, measured from the seedling's own 'down')."""
        c, s = math.cos(math.radians(ang)), math.sin(math.radians(ang))
        ax.add_patch(Circle((x, y), 0.09 * scale, color=BRASS, zorder=3))
        ax.plot([x, x + 0.45 * scale * s], [y, y - 0.45 * scale * c], color=NAVY, lw=1.4, zorder=2)

    # Left: a normal pot; gravity always points the same way relative to the seedling
    a.add_patch(Rectangle((-0.6, -1.0), 1.2, 0.9, fill=False, ec=NAVY, lw=1))
    seedling(a, 0, -0.25, 0, 1.2)
    a.add_patch(FancyArrowPatch((0.85, 0.3), (0.85, -0.6), arrowstyle="-|>", mutation_scale=10, color=BRASS))
    a.text(0.95, -0.15, "g", color=BRASS, fontsize=10, style="italic")
    a.text(0, 0.65, "Normal pot", ha="center", fontsize=9)
    a.text(0, -1.3, "Gravity keeps one direction:\nthe root grows down", ha="center", fontsize=7.5)
    a.set_xlim(-1.2, 1.4)
    a.set_ylim(-1.7, 0.9)

    # Right: a one-axis clinostat seen end-on; the holder turns about a horizontal axis
    b.add_patch(Circle((0, 0), 1.0, fill=False, ec=NAVY, lw=1))
    b.add_patch(Circle((0, 0), 0.05, color=NAVY))
    b.add_patch(FancyArrowPatch((0.75, 0.95), (1.05, 0.55), connectionstyle="arc3,rad=-0.35", arrowstyle="-|>",
                                mutation_scale=9, color=NAVY))
    b.text(1.15, 0.85, "slow turn\n(1–10 rpm)", fontsize=7.5)
    # Four positions of the same seedling around one turn: its root points outward; gravity stays down,
    # so relative to the seedling it points a different way at each position
    for k, ang in enumerate((0, 90, 180, 270)):
        x = 0.62 * math.sin(math.radians(ang))
        y = -0.62 * math.cos(math.radians(ang))
        seedling(b, x, y, ang, 0.55)
        b.add_patch(FancyArrowPatch((x + 0.28, y + 0.12), (x + 0.28, y - 0.2), arrowstyle="-|>",
                                    mutation_scale=7, color=BRASS))
    b.text(0, 1.25, "One-axis clinostat, seen along its axis", ha="center", fontsize=9)
    b.text(0, -1.45, "Relative to the seedling, gravity points a different way through each turn,\n"
           "so on average it has no direction; its 1 g is not removed", ha="center", fontsize=7.5)
    b.set_xlim(-1.8, 1.9)
    b.set_ylim(-1.8, 1.5)
    fig.tight_layout()
    fig.savefig(os.path.join(FIG, "clinostat.png"))
    plt.close(fig)


def fig_pressures(plt):
    fig, ax = plt.subplots(figsize=(6.4, 2.6), dpi=220)
    # label, psi, kPa as written in the source where it gives one (else converted here)
    rows = [("ISS cabin (historical)", 14.7, "101"), ("Airlock 'campout' before a spacewalk", 10.2, "70.3"),
            ("ISS spacesuit (EMU)", 4.3, "29.6"), ("Apollo lunar suit", 3.75, "25.8")]
    labels = [x[0] for x in rows][::-1]
    kpa = [x[1] * PSI for x in rows][::-1]
    text = [f"{x[2]} kPa ({x[1]:g} psi)" for x in rows][::-1]
    ax.barh(labels, kpa, color=[BRASS, NAVY, NAVY, NAVY][::-1], height=0.55)
    for y, (k, t) in enumerate(zip(kpa, text)):
        ax.text(k + 1.5, y, t, va="center", fontsize=8)
    ax.set_xlim(0, 150)
    ax.set_xlabel("Absolute pressure (kPa)")
    ax.tick_params(axis="y", length=0)
    fig.tight_layout()
    fig.savefig(os.path.join(FIG, "suit-pressures.png"))
    plt.close(fig)


if __name__ == "__main__":
    res = main()
    plt = style()
    fig_weightless(plt)
    fig_bone(plt)
    fig_clinostat(plt)
    fig_pressures(plt)
    for k, v in res.items():
        if not isinstance(v, dict):
            print(f"{k:36s} {v}")
