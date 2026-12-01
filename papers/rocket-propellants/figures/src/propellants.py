"""Rocket Propellant Comparison: the numbers in the paper and its specific-impulse figure.

Run from the paper's folder:  python3 figures/src/propellants.py
It writes figures/src/results.json and draws figures/specific-impulse.png. Standard library and matplotlib only.

Every input below is copied from the source named beside it (read Dec 1, 2026). Specific impulse is worked out as
Isp = I / (m_p g0) for the certified hobby motors; the large engines' values are as their sources state them.

© 2026 Malcolm Syme · mcsyme11@gmail.com
"""
import json
import math
import os

HERE = os.path.dirname(os.path.abspath(__file__))
FIG = os.path.dirname(HERE)
G0 = 9.80665

# Certified hobby motors (ThrustCurve.org listings of the certification data)
MOTORS = {
    "C6": dict(label="Estes C6", kind="Solid: black powder", impulse=8.8, mprop=0.011, f_avg=4.7, burn=1.9,
               cert="NAR"),
    "I218": dict(label="CTI I218", kind="Solid: composite (APCP)", impulse=491.2, mprop=0.230, f_avg=218.3,
                 f_max=294.2, burn=2.3, mtot=0.580, cert="TRA, Apr 25, 2009"),
    "I165": dict(label="CTI I165", kind="Solid: composite (APCP)", impulse=512.2, mprop=0.230, f_avg=162.6,
                 f_max=190.5, burn=3.2, mtot=0.594, cert="CAR, Nov 5, 2011"),
    "J250": dict(label="Hypertek J250", kind="Hybrid", impulse=744.5, mprop=0.405, f_avg=250.0, f_max=357.1,
                 burn=3.0, mtot=1.292, cert="TRA"),
}
# Large engines: specific impulse as stated by the source (s)
ENGINES = {
    "SRB": dict(label="Shuttle SRB", kind="Solid: composite (APCP)", isp=268.6, cond="vacuum"),
    "F1": dict(label="F-1", kind="Liquid: LOX / kerosene", isp=265.0, cond="not stated"),
    "RS25": dict(label="RS-25", kind="Liquid: LOX / LH2", isp=452.3, cond="vacuum"),
}
# The Alpha I design (MSP-003) without a motor, for the I218 / I165 comparison
DRY = 2.0224          # kg
RAILS = (1.83, 2.44)  # m (6 ft and 8 ft)


def main():
    r = {"motors": {}, "engines": ENGINES, "alpha": {}}
    for k, m in MOTORS.items():
        r["motors"][k] = dict(m, isp=m["impulse"] / (m["mprop"] * G0), ve=m["impulse"] / m["mprop"])
    for k in ("I218", "I165"):
        m = MOTORS[k]
        m0 = DRY + m["mtot"]
        a = m["f_avg"] / m0 - G0
        r["alpha"][k] = dict(m0=m0, tw=m["f_avg"] / (m0 * G0), a=a,
                             rail_quick={str(L): math.sqrt(2 * a * L) for L in RAILS})
    with open(os.path.join(HERE, "results.json"), "w") as f:
        json.dump(r, f, indent=1, sort_keys=True)
    return r


def draw(r):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    NAVY, BRASS, SAND = "#141B26", "#7E6A45", "#E8DDC2"
    plt.rcParams.update({"font.family": "serif", "font.size": 9, "axes.spines.top": False,
                         "axes.spines.right": False})
    rows = [(r["motors"][k]["label"], r["motors"][k]["isp"], "hobby") for k in ("C6", "I218", "I165", "J250")]
    rows += [(v["label"] + ("" if v["cond"] == "not stated" else f" ({v['cond']})"), v["isp"], "large")
             for v in ENGINES.values()]
    fig, ax = plt.subplots(figsize=(6.2, 2.9), dpi=220)
    ys = list(range(len(rows)))[::-1]
    for y, (lab, isp, grp) in zip(ys, rows):
        ax.barh(y, isp, color=SAND if grp == "hobby" else NAVY, ec=NAVY, lw=.8, height=.62)
        ax.text(isp + 6, y, f"{isp:.0f} s", va="center", fontsize=8)
    ax.set_yticks(ys); ax.set_yticklabels([x[0] for x in rows])
    ax.set_xlabel("Specific impulse (s)"); ax.set_xlim(0, 500)
    ax.axhline(2.5, color="#999", lw=.6, ls=":")
    ax.text(495, 5.9, "certified hobby motors", ha="right", color=BRASS, fontsize=8)
    ax.text(495, 2.1, "launch-vehicle engines", ha="right", color=BRASS, fontsize=8)
    fig.tight_layout(); fig.savefig(os.path.join(FIG, "specific-impulse.png"), transparent=True); plt.close(fig)


if __name__ == "__main__":
    res = main()
    draw(res)
    print(json.dumps(res, indent=1, sort_keys=True))
