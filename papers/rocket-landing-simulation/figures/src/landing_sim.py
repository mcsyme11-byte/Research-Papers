"""Rocket Landing Simulation: a one-dimensional model of a rocket's descent, under parachutes and under thrust.

Run from the paper's folder:  python3 figures/src/landing_sim.py
It writes figures/src/results.json and draws figures/descent-profiles.png and figures/timing-error.png.
Standard library and matplotlib only.

The vehicle is the Alpha I design after burnout (MSP-003): 2.372 kg, an 18 in drogue (C_D 0.75) and a 50 in main
(C_D 1.5) opening at 243.84 m AGL, at a field 800 m above sea level and -5 degC. The powered case keeps the drogue
and replaces the main parachute with an idealized landing motor of constant thrust, which is an assumption of the
model, not a real product. Its specific impulse is taken as 218 s, that of the certified CTI I218 (MSP-004).
The motion is stepped with the semi-implicit Euler method used in MSP-003: v <- v + a dt, h <- h + v dt.

© 2026 Malcolm Syme · mcsyme11@gmail.com
"""
import json
import math
import os

HERE = os.path.dirname(os.path.abspath(__file__))
FIG = os.path.dirname(HERE)

G0, R_AIR, LAPSE = 9.80665, 287.05, 0.0065
SITE_ALT, SITE_T = 800.0, 268.15
M = 2.3724                                  # kg, descent mass (empty motor case aboard)
APOGEE = 1001.79                            # m AGL, the hand-calculated apogee of MSP-003
MAIN_ALT = 243.84                           # m AGL
DROGUE = dict(A=math.pi * (18 * 0.0254) ** 2 / 4, cd=0.75)
MAIN = dict(A=math.pi * (50 * 0.0254) ** 2 / 4, cd=1.5)
ISP = 218.0                                 # s
DT = 0.001                                  # s


def rho(h_agl):
    p_site = 101325.0 * (1 - LAPSE * SITE_ALT / 288.15) ** (G0 / (R_AIR * LAPSE))
    T = SITE_T - LAPSE * h_agl
    return p_site * (T / SITE_T) ** (G0 / (R_AIR * LAPSE)) / (R_AIR * T)


def drag(h, v, chutes):
    """Drag force (N), opposing the velocity v (positive up)."""
    cda = sum(c["cd"] * c["A"] for c in chutes)
    return -0.5 * rho(h) * v * abs(v) * cda


def parachute_descent(record=True):
    t, h, v = 0.0, APOGEE, 0.0
    hist, main_open = [], False
    while h > 0:
        chutes = [DROGUE] + ([MAIN] if main_open else [])
        a = drag(h, v, chutes) / M - G0
        v += a * DT
        h += v * DT
        t += DT
        if not main_open and h <= MAIN_ALT:
            main_open, t_main, v_main = True, t, v
        if record and int(round(t / DT)) % 100 == 0:
            hist.append((t, h, v))
    return dict(t_total=t, v_land=-v, t_main=t_main, v_main=-v_main), hist


def fall_time_to(h_target):
    """Time from apogee to reach h_target falling under the drogue alone."""
    t, h, v = 0.0, APOGEE, 0.0
    while h > h_target:
        a = drag(h, v, [DROGUE]) / M - G0
        v += a * DT
        h += v * DT
        t += DT
    return t


def powered_descent(tw, t_ign, thrust_scale=1.0, record=False):
    """Falls under the drogue; the landing motor lights at time t_ign after apogee and burns at constant thrust
    until the vehicle stops or touches down. If it stops above the ground the motor is cut and the vehicle falls the
    rest of the way under the drogue."""
    F = tw * M * G0 * thrust_scale
    mdot = F / (ISP * G0)
    t, h, v, m = 0.0, APOGEE, 0.0, M
    lit, done, t_lit, hist = False, False, None, []
    h_cut, burned, h_lit = None, 0.0, None
    while h > 0:
        if not lit and not done and t >= t_ign:
            lit, t_lit, h_lit = True, t, h
        thrust = F if lit else 0.0
        a = (thrust + drag(h, v, [DROGUE])) / m - G0
        v += a * DT
        h += v * DT
        if lit:
            m -= mdot * DT
            burned += mdot * DT
            if v >= 0:                       # stopped: cut the motor
                lit, done, h_cut = False, True, h
                v = 0.0
        t += DT
        if record and int(round(t / DT)) % 20 == 0:
            hist.append((t, h, v))
    return dict(v_land=-v, propellant=burned, h_cut=h_cut, h_lit=h_lit,
                t_burn=(t - t_lit) if (t_lit is not None and h_cut is None) else None, t_total=t), hist


def find_ignition(tw):
    """Bisection on the ignition time so that the vehicle reaches zero speed at zero height: lighting earlier
    stops it above the ground, lighting later lands it moving."""
    lo, hi = fall_time_to(200.0), fall_time_to(0.5)
    for _ in range(50):
        mid = (lo + hi) / 2
        res, _ = powered_descent(tw, mid)
        if res["h_cut"] is not None:
            lo = mid
        else:
            hi = mid
    return hi


def main():
    r = {}
    r["parachute"], hist_p = parachute_descent()
    v_d = math.sqrt(2 * M * G0 / (rho(MAIN_ALT) * DROGUE["cd"] * DROGUE["A"]))
    r["drogue_terminal_at_main_alt"] = v_d
    r["powered"] = {}
    for tw in (1.5, 2.0, 3.0):
        t_ign = find_ignition(tw)
        res, hist = powered_descent(tw, t_ign, record=(tw == 2.0))
        if tw == 2.0:
            hist_w = hist
        sens = {}
        for dt_err in (-0.1, -0.05, 0.05, 0.1):
            s_, _ = powered_descent(tw, t_ign + dt_err)
            sens[str(dt_err)] = dict(v_land=s_["v_land"], h_cut=s_["h_cut"])
        thr = {}
        for sc in (0.95, 1.05):
            s_, _ = powered_descent(tw, t_ign, thrust_scale=sc)
            thr[str(sc)] = dict(v_land=s_["v_land"], h_cut=s_["h_cut"])
        F = tw * M * G0
        r["powered"][str(tw)] = dict(thrust=F, t_ign=t_ign, h_ign=res["h_lit"], v_land=res["v_land"],
                                     propellant=res["propellant"], t_burn=res["t_burn"], t_total=res["t_total"],
                                     timing=sens, thrust_error=thr)
    # A rough check by hand for T/W = 2 (no drag during the burn): a = (T/W - 1) g, h = v^2 / (2 a)
    a = (2.0 - 1) * G0
    v0 = r["drogue_terminal_at_main_alt"]
    r["hand_check_tw2"] = dict(v0=v0, a=a, h=v0 ** 2 / (2 * a), t=v0 / a,
                               propellant=M * (1 - math.exp(-(v0 + G0 * v0 / a) / (ISP * G0))))
    # Timing-error curve for T/W = 2
    curve = []
    t2 = r["powered"]["2.0"]["t_ign"]
    for k in range(-30, 31):
        e = k / 100
        s_, _ = powered_descent(2.0, t2 + e)
        curve.append((e, s_["v_land"]))
    r["timing_curve_tw2"] = curve
    with open(os.path.join(HERE, "results.json"), "w") as f:
        json.dump(r, f, indent=1, sort_keys=True)
    return r, hist_p, hist_w


def draw(r, hist_p, hist_w):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    NAVY, BRASS = "#141B26", "#7E6A45"
    plt.rcParams.update({"font.family": "serif", "font.size": 9, "axes.spines.top": False,
                         "axes.spines.right": False})
    fig, (a1, a2) = plt.subplots(1, 2, figsize=(6.4, 2.8), dpi=220)
    tp = [x[0] for x in hist_p]
    a1.plot(tp, [x[1] for x in hist_p], color=NAVY, lw=1.2, label="Parachutes")
    tw = [x[0] for x in hist_w]
    a1.plot(tw, [x[1] for x in hist_w], color=BRASS, lw=1.2, ls="--", label="Drogue and landing motor")
    a1.set_xlabel("Time from apogee (s)"); a1.set_ylabel("Height AGL (m)"); a1.legend(frameon=False, fontsize=7.5)
    a2.plot([x[1] for x in hist_p], [-x[2] for x in hist_p], color=NAVY, lw=1.2)
    a2.plot([x[1] for x in hist_w], [-x[2] for x in hist_w], color=BRASS, lw=1.2, ls="--")
    a2.set_xlim(300, 0); a2.set_ylim(0, 20)
    a2.set_xlabel("Height AGL (m), falling to the right"); a2.set_ylabel("Descent speed (m/s)")
    fig.tight_layout(); fig.savefig(os.path.join(FIG, "descent-profiles.png"), transparent=True); plt.close(fig)

    fig, ax = plt.subplots(figsize=(6, 2.6), dpi=220)
    c = r["timing_curve_tw2"]
    ax.plot([x[0] for x in c], [x[1] for x in c], color=NAVY, lw=1.3)
    ax.axhline(6.0, color=BRASS, lw=.9, ls="--")
    ax.axhline(r["parachute"]["v_land"], color="#999", lw=.7, ls=":")
    ax.text(-0.29, 6.3, "6 m/s landing limit", color=BRASS, fontsize=8)
    ax.text(-0.29, r["parachute"]["v_land"] + 0.3, f"parachute landing, {r['parachute']['v_land']:.2f} m/s",
            color="#555", fontsize=8)
    ax.set_xlabel("Ignition timing error (s): negative = early, positive = late")
    ax.set_ylabel("Touchdown speed (m/s)"); ax.set_xlim(-0.3, 0.3); ax.set_ylim(0, 12)
    fig.tight_layout(); fig.savefig(os.path.join(FIG, "timing-error.png"), transparent=True); plt.close(fig)


if __name__ == "__main__":
    res, hp, hw = main()
    draw(res, hp, hw)
    out = {k: v for k, v in res.items() if k != "timing_curve_tw2"}
    print(json.dumps(out, indent=1, sort_keys=True))
