"""Reusable Rockets: the figures and conversions in the paper.

Run from the paper's folder:  python3 figures/src/recovery.py
Draws figures/srb-descent.png (from the event table in NASA Facts FS-2004-07-012-KSC, Rev. 2006) and
figures/booster-return.png (a schematic of the Falcon 9 first stage's return, from the phases described by
Blackmore, 2017, and the Falcon User's Guide, 2025; not to scale). Writes figures/src/results.json.

© 2026 Malcolm Syme · mcsyme11@gmail.com
"""
import json
import os

HERE = os.path.dirname(os.path.abspath(__file__))
FIG = os.path.dirname(HERE)
FT, MPH = 0.3048, 0.44704

# Space Shuttle SRB events: time after lift-off (s), altitude (ft); impact altitude is the sea surface
SRB = [("Separation", 124, 156000), ("Apogee", 196, 238000), ("Pilot chute", 349, 16000),
       ("Drogue chute", 350, 15530), ("Main chutes", 371, 6450), ("Splashdown", 414, 0)]


def main():
    r = {"srb": [dict(event=e, t=t, ft=h, km=h * FT / 1000) for e, t, h in SRB],
         "srb_impact_ms": {"51 mph": 51 * MPH, "50 mph": 50 * MPH},
         "electron_capture_km": 6500 * FT / 1000,
         "merlin_throttle_fraction": 108300 / 190000,
         "main_chute_to_impact_s": 414 - 371,
         "mean_speed_on_mains_ms": 6450 * FT / (414 - 371)}
    with open(os.path.join(HERE, "results.json"), "w") as f:
        json.dump(r, f, indent=1)
    return r


def draw(r):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    NAVY, BRASS, SAND = "#141B26", "#7E6A45", "#E8DDC2"
    plt.rcParams.update({"font.family": "serif", "font.size": 9, "axes.spines.top": False,
                         "axes.spines.right": False})

    fig, (ax, az) = plt.subplots(1, 2, figsize=(6.4, 2.8), dpi=220, gridspec_kw=dict(width_ratios=[1.35, 1]))
    t = [x["t"] for x in r["srb"]]
    h = [x["km"] for x in r["srb"]]
    for a_ in (ax, az):
        a_.plot(t, h, color=NAVY, lw=1, ls="--")
        a_.plot(t, h, "o", color=NAVY, ms=4)
    for x in r["srb"][:2]:
        ax.text(x["t"] + 8, x["km"] + 2, f"{x['event']}\n{x['t']} s, {x['km']:.1f} km", fontsize=7.5)
    ax.add_patch(plt.Rectangle((340, 0), 80, 6, fill=False, ec=BRASS, lw=.8))
    ax.text(380, 9, "detail", color=BRASS, fontsize=7.5, ha="center")
    ax.set_xlabel("Time after lift-off (s)"); ax.set_ylabel("Altitude (km)")
    ax.set_xlim(100, 440); ax.set_ylim(0, 85)
    pos = {"Pilot chute": (3, 0.35, "left"), "Drogue chute": (3, -0.75, "left"),
           "Main chutes": (3, 0.25, "left"), "Splashdown": (-3, 0.35, "right")}
    for x in r["srb"][2:]:
        dx, dy, ha = pos[x["event"]]
        az.text(x["t"] + dx, x["km"] + dy, f"{x['event']}\n{x['t']} s, {x['km']:.2f} km", fontsize=7.5, ha=ha)
    az.set_xlim(340, 420); az.set_ylim(0, 6); az.set_xlabel("Time after lift-off (s)")
    az.spines[["left", "bottom"]].set_color(BRASS)
    fig.tight_layout(); fig.savefig(os.path.join(FIG, "srb-descent.png"), transparent=True); plt.close(fig)

    # Schematic of a Falcon 9 first stage's return (not to scale)
    import math
    fig, ax = plt.subplots(figsize=(6.4, 2.7), dpi=220)
    up_x = [i / 50 * 6 for i in range(51)]
    up_y = [6 * math.sin(min(x / 6, 1) * math.pi / 2) for x in up_x]
    ax.plot(up_x, up_y, color=BRASS, lw=1.3, label="Ascent")
    bx = [6 - i / 50 * 4 for i in range(51)]
    by = [6 + 1.2 * math.sin(i / 50 * math.pi) for i in range(51)]
    ax.plot(bx, by, color=NAVY, lw=1.3)
    dx = [2 - i / 50 * 1.8 for i in range(51)]
    dy = [6 * (1 - i / 50) ** 1.6 for i in range(51)]
    ax.plot(dx, dy, color=NAVY, lw=1.3, label="Return of the first stage")
    ax.add_patch(plt.Rectangle((-0.35, -0.25), 0.7, 0.25, color=SAND, ec=NAVY))
    notes = [(6.1, 5.4, "Stage separation", "left"), (4.0, 7.9, "1  Boostback burn:\nsends the stage back", "center"),
             (-2.9, 4.2, "2  Entry: grid fins\nsteer in the atmosphere", "left"),
             (-2.9, 1.6, "3  Landing burn:\nzero speed at zero height", "left"),
             (0.0, -0.75, "Landing zone or\ndrone ship", "center")]
    for x, y, s, ha in notes:
        ax.text(x, y, s, fontsize=7.5, ha=ha, va="center")
    ax.set_xlim(-3, 9); ax.set_ylim(-1.3, 8.6); ax.axis("off")
    ax.legend(frameon=False, loc="lower right", fontsize=7.5)
    fig.tight_layout(); fig.savefig(os.path.join(FIG, "booster-return.png"), transparent=True); plt.close(fig)


if __name__ == "__main__":
    res = main()
    draw(res)
    print(json.dumps(res, indent=1))
