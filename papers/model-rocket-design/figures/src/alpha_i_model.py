"""Alpha I by hand: every number in the paper and every figure drawn for it.

Run from the paper's folder:  python3 figures/src/alpha_i_model.py
It writes figures/src/results.json and draws figures/thrust-curve.png, figures/flight-profile.png,
figures/layout.png and figures/landing-speed.png. Standard library and matplotlib only.

Inputs:
- The CTI 491I218-14A's certified thrust curve (Tripoli Rocketry Association certification, April 25, 2009), as the
  certification simulator file published on thrustcurve.org (read Dec 1, 2026).
- The launch conditions, mass table and geometry of the Alpha I design (masses are estimates until weighed).
Methods: U.S. Standard Atmosphere 1976 (troposphere), Barrowman centre of pressure (in the form of Niskanen 2013), a 0.5 ms time-stepped vertical
flight with a constant drag coefficient, parachute terminal velocity, and NACA TN 4197 eq. 18 for fin flutter.

© 2026 Malcolm Syme · mcsyme11@gmail.com
"""
import json
import math
import os

HERE = os.path.dirname(os.path.abspath(__file__))
FIG = os.path.dirname(HERE)

G0 = 9.80665              # m/s², standard gravity
R_AIR = 287.05            # J/(kg K), specific gas constant of dry air
GAMMA = 1.4               # ratio of specific heats of air
LAPSE = 0.0065            # K/m, temperature lapse rate of the standard troposphere
P_SL = 101325.0           # Pa, standard sea-level pressure
PSI = 6894.757            # Pa per psi

# CTI 491I218-14A (Pro54-1G case), certified thrust curve: time (s), thrust (N)
CURVE = [(0.000, 0.000), (0.010, 12.222), (0.022, 129.788), (0.047, 215.926), (0.072, 250.846), (0.079, 208.360),
         (0.110, 233.968), (0.188, 249.100), (0.436, 263.651), (0.783, 258.994), (1.195, 235.714),
         (1.614, 201.375), (1.834, 191.481), (1.964, 183.915), (2.074, 178.095), (2.143, 179.841),
         (2.172, 87.884), (2.188, 50.053), (2.217, 18.624), (2.252, 0.000)]
MOTOR = dict(m0=0.580, mprop=0.230, length=0.153, x_aft=1.4916)   # kg, kg, m, m from the nose tip

# Launch conditions: a representative club field
SITE_ALT = 800.0          # m ASL
SITE_T = 268.15           # K (−5 °C)
RAIL = 1.83               # m (6 ft)
MAIN_ALT = 243.84         # m AGL (800 ft), main parachute opens

# Geometry (m)
D = 0.0794                # body outside diameter (3.126 in)
L_NOSE = 0.3366           # ogive nose cone (13.25 in)
LENGTH = 1.4866           # tip to aft end
FIN = dict(n=3, cr=0.130, ct=0.065, s=0.070, sweep=0.0325, t=0.003175, x_root=1.3566)

# Mass table: item, mass (kg), centre of mass from the nose tip (m). Estimates until the parts are weighed.
MASSES = [
    ("Nose cone, bulkhead and eye bolt", 0.206, 0.2416),
    ("Forward airframe (main bay)", 0.172, 0.5515),
    ("Main parachute harness", 0.104, 0.3615),
    ("Main parachute, 1.27 m (50 in)", 0.198, 0.4365),
    ("Avionics bay structure", 0.534, 0.8665),
    ("Altimeter, battery and switch", 0.080, 0.8666),
    ("Drogue parachute, 0.46 m (18 in)", 0.057, 0.9666),
    ("Drogue harness", 0.104, 0.9916),
    ("Drogue anchor, bonded part", 0.012, 1.3610),
    ("Drogue anchor, free part", 0.013, 1.1400),
    ("Aft airframe, rings, retainer, rail buttons", 0.3556, 1.2265),
    ("Motor mount tube", 0.0677, 1.3666),
    ("Fins, 3 × 3.2 mm glass-epoxy", 0.1191, 1.4216),
]
MAIN = dict(d=50 * 0.0254, cd=1.5)        # main parachute, design drag coefficient
DROGUE = dict(d=18 * 0.0254, cd=0.75)     # drogue, assumed drag coefficient
CD_ROCKET = 0.50                          # constant drag coefficient of the rocket (hand method)
CD_OPENROCKET = 0.466                     # OpenRocket's mean drag coefficient for this airframe, for comparison
DT = 0.0005                               # s, time step

# OpenRocket 23.09 results for the same design and conditions (cold case, 6 ft rail, no wind)
OPENROCKET = dict(cp=1.0759, sm=1.41, rail_v=17.6, vmax=162.5, mach=0.50, apogee=1013.0, t_apogee=14.2,
                  drogue_v=18.0, landing_v=4.46, mass=2.602, cg=0.9640)


def atmosphere(h_asl):
    """Temperature (K), pressure (Pa) and density (kg/m³), the standard lapse rate starting from the site."""
    p_site = P_SL * (1 - LAPSE * SITE_ALT / 288.15) ** (G0 / (R_AIR * LAPSE))
    T = SITE_T - LAPSE * (h_asl - SITE_ALT)
    p = p_site * (T / SITE_T) ** (G0 / (R_AIR * LAPSE))
    return T, p, p / (R_AIR * T)


def thrust(t):
    if t <= 0 or t >= CURVE[-1][0]:
        return 0.0
    for (t0, f0), (t1, f1) in zip(CURVE, CURVE[1:]):
        if t0 <= t <= t1:
            return f0 + (f1 - f0) * (t - t0) / (t1 - t0)
    return 0.0


def main():
    r = {}
    burn = CURVE[-1][0]
    impulse = sum((t1 - t0) * (f0 + f1) / 2 for (t0, f0), (t1, f1) in zip(CURVE, CURVE[1:]))
    r["motor"] = dict(impulse=impulse, burn=burn, f_avg=impulse / burn, f_max_file=max(f for _, f in CURVE),
                      isp=impulse / (MOTOR["mprop"] * G0), ve=impulse / MOTOR["mprop"])

    T, p, rho = atmosphere(SITE_ALT)
    r["site"] = dict(T=T, p=p, rho=rho, a=math.sqrt(GAMMA * R_AIR * T))

    m_dry = sum(m for _, m, _ in MASSES)
    x_motor = MOTOR["x_aft"] - MOTOR["length"] / 2
    m0 = m_dry + MOTOR["m0"]
    mb = m0 - MOTOR["mprop"]
    mom = sum(m * x for _, m, x in MASSES)
    cg0 = (mom + MOTOR["m0"] * x_motor) / m0
    cgb = (mom + (MOTOR["m0"] - MOTOR["mprop"]) * x_motor) / mb
    r["mass"] = dict(dry=m_dry, liftoff=m0, burnout=mb, cg_liftoff=cg0, cg_burnout=cgb, x_motor=x_motor)

    # Barrowman
    n, cr, ct, s, sw = FIN["n"], FIN["cr"], FIN["ct"], FIN["s"], FIN["sweep"]
    rad = D / 2
    # Nose cone: C_Na = 2 (Niskanen 2013, eq. 3.19), acting at X = (L A_base - V) / A_base (eq. 3.28),
    # with V the volume of the tangent ogive, integrated numerically
    R_og = (rad ** 2 + L_NOSE ** 2) / (2 * rad)
    N = 20000
    vol = sum(math.pi * (math.sqrt(R_og ** 2 - (L_NOSE - (i + 0.5) * L_NOSE / N) ** 2) + rad - R_og) ** 2
              * L_NOSE / N for i in range(N))
    a_base = math.pi * rad ** 2
    cna_n, x_n = 2.0, (L_NOSE * a_base - vol) / a_base
    lf = math.sqrt(s ** 2 + (sw + ct / 2 - cr / 2) ** 2)
    k = 1 + rad / (s + rad)
    cna_f = k * 4 * n * (s / D) ** 2 / (1 + math.sqrt(1 + (2 * lf / (cr + ct)) ** 2))
    x_f = FIN["x_root"] + sw * (cr + 2 * ct) / (3 * (cr + ct)) + ((cr + ct) - cr * ct / (cr + ct)) / 6
    cna = cna_n + cna_f
    cp = (cna_n * x_n + cna_f * x_f) / cna
    r["stability"] = dict(nose_volume=vol, x_nose_over_L=x_n / L_NOSE, x_nose=x_n, lf=lf, k=k, cna_fins=cna_f, x_fins=x_f, cna=cna, cp=cp,
                          sm_liftoff=(cp - cg0) / D, sm_burnout=(cp - cgb) / D)

    A = math.pi * D ** 2 / 4
    f_avg = r["motor"]["f_avg"]
    r["liftoff"] = dict(A=A, weight=m0 * G0, tw_avg=f_avg / (m0 * G0), tw_peak=r["motor"]["f_max_file"] / (m0 * G0),
                        a_avg=f_avg / m0 - G0)
    r["liftoff"]["rail_quick"] = math.sqrt(2 * r["liftoff"]["a_avg"] * RAIL)

    def fly(cd, record=False):
        t = h = v = burned = 0.0
        out, hist, rail = {}, [], None
        vmax = qmax = (0.0,)
        while True:
            F = thrust(t)
            m = m0 - MOTOR["mprop"] * min(burned / impulse, 1.0)
            Tk, pk, rk = atmosphere(SITE_ALT + h)
            a = (F - 0.5 * rk * v * abs(v) * cd * A) / m - G0
            if h <= 0 and v <= 0 and a < 0:
                a = 0.0                                    # on the pad until thrust exceeds weight
            v += a * DT
            h += v * DT
            burned += F * DT
            t += DT
            if rail is None and h >= RAIL:
                rail = dict(t=t, v=v)
            if v > vmax[0]:
                vmax = (v, t, h, v / math.sqrt(GAMMA * R_AIR * Tk))
            q = 0.5 * rk * v * v
            if q > qmax[0]:
                qmax = (q, t, h, v)
            if "burnout" not in out and t >= burn:
                out["burnout"] = dict(t=t, h=h, v=v)
            if record and int(round(t / DT)) % 20 == 0:
                hist.append((t, h, v))
            if t > 1 and v <= 0:
                out["apogee"] = dict(t=t, h=h)
                break
        out["rail"] = rail
        out["vmax"] = dict(v=vmax[0], t=vmax[1], h=vmax[2], mach=vmax[3])
        out["qmax"] = dict(q=qmax[0], t=qmax[1], h=qmax[2], v=qmax[3])
        return out, hist

    r["flight"], hist = fly(CD_ROCKET, record=True)
    r["flight_cd_openrocket"], _ = fly(CD_OPENROCKET)
    dv = r["motor"]["ve"] * math.log(m0 / mb)
    r["rocket_eq"] = dict(dv=dv, burnout_v=r["flight"]["burnout"]["v"], loss=dv - r["flight"]["burnout"]["v"],
                          loss_frac=(dv - r["flight"]["burnout"]["v"]) / dv)

    # Recovery
    def v_term(chute, h_agl, cd=None):
        _, _, rk = atmosphere(SITE_ALT + h_agl)
        Ac = math.pi * chute["d"] ** 2 / 4
        return math.sqrt(2 * mb * G0 / (rk * (cd or chute["cd"]) * Ac)), Ac, rk
    apo = r["flight"]["apogee"]["h"]
    vd, Ad, rd = v_term(DROGUE, MAIN_ALT)
    vm, Am, rm = v_term(MAIN, 0.0)
    r["recovery"] = dict(mass=mb, drogue_v=vd, drogue_A=Ad, drogue_rho=rd, main_v=vm, main_A=Am, main_rho=rm,
                         t_drogue=(apo - MAIN_ALT) / vd, t_main=MAIN_ALT / vm, ke=0.5 * mb * vm ** 2,
                         cd_for_6=2 * mb * G0 / (rm * Am * 6.0 ** 2), main_v_cd075=v_term(MAIN, 0.0, 0.75)[0])
    r["recovery"]["t_total"] = r["recovery"]["t_drogue"] + r["recovery"]["t_main"]
    ke_limit = 75 * 1.355818                      # J, 75 ft·lbf
    r["recovery"]["ke_limit"] = ke_limit

    # Fin flutter, NACA TN 4197 eq. 18: (Vf/a)² = G_E / [39.3 A³/((t/c)³ (A+2)) · (λ+1)/2 · p/p0], G_E in psi
    hf = r["flight"]["vmax"]["h"]
    Tf, pf, _ = atmosphere(SITE_ALT + hf)
    af = math.sqrt(GAMMA * R_AIR * Tf)
    area = (cr + ct) / 2 * s
    AR = s ** 2 / area
    lam = ct / cr
    tc = FIN["t"] / cr
    denom_psi = 39.3 * AR ** 3 / (tc ** 3 * (AR + 2)) * (lam + 1) / 2 * pf / P_SL
    g_req_psi = denom_psi * (r["flight"]["vmax"]["v"] / af) ** 2
    r["flutter"] = dict(h=hf, p=pf, a=af, area=area, AR=AR, lam=lam, tc=tc, denom_psi=denom_psi,
                        g_req_psi=g_req_psi, g_req_gpa=g_req_psi * PSI / 1e9,
                        g_req_x2_gpa=g_req_psi * PSI / 1e9 * 4)   # for a speed margin of 2: G goes with V²

    # Hand against OpenRocket
    fl = r["flight"]
    pairs = [("cp", cp, OPENROCKET["cp"]), ("sm", r["stability"]["sm_liftoff"], OPENROCKET["sm"]),
             ("rail_v", fl["rail"]["v"], OPENROCKET["rail_v"]), ("vmax", fl["vmax"]["v"], OPENROCKET["vmax"]),
             ("apogee", fl["apogee"]["h"], OPENROCKET["apogee"]),
             ("t_apogee", fl["apogee"]["t"], OPENROCKET["t_apogee"]),
             ("drogue_v", vd, OPENROCKET["drogue_v"]), ("landing_v", vm, OPENROCKET["landing_v"])]
    r["compare"] = {k: dict(hand=a, openrocket=b, diff_pct=100 * (a - b) / b) for k, a, b in pairs}
    r["compare_max_abs_pct"] = max(abs(v["diff_pct"]) for v in r["compare"].values())

    with open(os.path.join(HERE, "results.json"), "w") as f:
        json.dump(r, f, indent=1, sort_keys=True)
    return r, hist


def draw(r, hist):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    NAVY, BRASS, SAND = "#141B26", "#7E6A45", "#E8DDC2"
    plt.rcParams.update({"font.family": "serif", "font.size": 9, "axes.spines.top": False,
                         "axes.spines.right": False})

    # 1. Thrust curve
    fig, ax = plt.subplots(figsize=(6, 2.6), dpi=220)
    t = [p[0] for p in CURVE]
    f = [p[1] for p in CURVE]
    ax.fill_between(t, f, color=SAND)
    ax.plot(t, f, color=NAVY, lw=1.2, marker="o", ms=2.5)
    ax.axhline(r["motor"]["f_avg"], color=BRASS, lw=.9, ls="--")
    ax.text(1.72, r["motor"]["f_avg"] + 8, f"average {r['motor']['f_avg']:.0f} N", color=BRASS, ha="left")
    ax.text(1.0, 90, f"area = total impulse\n{r['motor']['impulse']:.0f} N·s", color=NAVY, ha="center")
    ax.set_xlabel("Time (s)"); ax.set_ylabel("Thrust (N)"); ax.set_xlim(0, 2.4); ax.set_ylim(0, 290)
    fig.tight_layout(); fig.savefig(os.path.join(FIG, "thrust-curve.png"), transparent=True); plt.close(fig)

    # 2. Flight profile
    fig, ax = plt.subplots(figsize=(6, 2.8), dpi=220)
    th = [x[0] for x in hist]
    ax.plot(th, [x[1] for x in hist], color=NAVY, lw=1.3, label="Height AGL (m)")
    ax.set_xlabel("Time from ignition (s)"); ax.set_ylabel("Height above the pad (m)", color=NAVY)
    ax2 = ax.twinx()
    ax2.spines["right"].set_visible(True); ax2.spines["top"].set_visible(False)
    ax2.plot(th, [x[2] for x in hist], color=BRASS, lw=1.1, ls="--")
    ax2.set_ylabel("Speed (m/s)", color=BRASS)
    fl = r["flight"]
    ax.axvline(fl["burnout"]["t"], color="#999", lw=.6, ls=":")
    ax.text(fl["burnout"]["t"] + .2, 60, "burnout", color="#555")
    ax.plot([fl["apogee"]["t"]], [fl["apogee"]["h"]], "o", color=NAVY, ms=4)
    ax.text(fl["apogee"]["t"] - .2, fl["apogee"]["h"] - 90, f"apogee {fl['apogee']['h']:,.0f} m", ha="right",
            color=NAVY)
    ax.set_ylim(0, 1100); ax2.set_ylim(0, 180); ax.set_xlim(0, 15)
    fig.tight_layout(); fig.savefig(os.path.join(FIG, "flight-profile.png"), transparent=True); plt.close(fig)

    # 3. Layout with CG and CP
    fig, ax = plt.subplots(figsize=(6.4, 1.9), dpi=220)
    rad = D / 2
    xs = [i / 100 * L_NOSE for i in range(101)]
    R_og = (rad ** 2 + L_NOSE ** 2) / (2 * rad)                 # tangent ogive radius
    ys = [math.sqrt(R_og ** 2 - (L_NOSE - x) ** 2) + rad - R_og for x in xs]
    up = list(zip(xs, ys)) + [(LENGTH, rad)]
    lo = [(x, -y) for x, y in reversed(up)]
    ax.fill([p[0] for p in up + lo], [p[1] for p in up + lo], color=SAND, ec=NAVY, lw=1)
    xr, cr, ct, s, sw = FIN["x_root"], FIN["cr"], FIN["ct"], FIN["s"], FIN["sweep"]
    for sg in (1, -1):
        fx = [xr, xr + sw, xr + sw + ct, xr + cr]
        fy = [sg * rad, sg * (rad + s), sg * (rad + s), sg * rad]
        ax.fill(fx, fy, color=SAND, ec=NAVY, lw=1)
    for x, lab, col, dy in [(r["mass"]["cg_liftoff"], "CG", NAVY, 1), (r["stability"]["cp"], "CP", BRASS, 1)]:
        ax.plot([x], [0], marker="o", ms=7, mfc="white", mec=col, mew=1.6)
        ax.plot([x], [0], marker="+", ms=7, color=col, mew=1.2)
        ax.text(x, -0.072, lab, ha="center", color=col, fontsize=9)
    cg, cpx = r["mass"]["cg_liftoff"], r["stability"]["cp"]
    ax.annotate("", xy=(cpx, 0.060), xytext=(cg, 0.060), arrowprops=dict(arrowstyle="<->", color=NAVY, lw=.8))
    ax.text((cg + cpx) / 2, 0.072, f"{(cpx - cg) * 1000:.0f} mm = {r['stability']['sm_liftoff']:.2f} calibres",
            ha="center", fontsize=8)
    ax.set_aspect("equal"); ax.set_xlim(-0.02, 1.52); ax.set_ylim(-0.12, 0.12)
    ax.set_yticks([]); ax.spines[["left"]].set_visible(False)
    ax.set_xlabel("Distance from the nose tip (m)")
    fig.tight_layout(); fig.savefig(os.path.join(FIG, "layout.png"), transparent=True); plt.close(fig)

    # 4. Landing speed against the main parachute's drag coefficient
    fig, ax = plt.subplots(figsize=(6, 2.6), dpi=220)
    rec = r["recovery"]
    cds = [0.5 + i * 0.01 for i in range(151)]
    vs = [math.sqrt(2 * rec["mass"] * G0 / (rec["main_rho"] * c * rec["main_A"])) for c in cds]
    ax.plot(cds, vs, color=NAVY, lw=1.3)
    ax.axhline(6.0, color=BRASS, lw=.9, ls="--")
    ax.text(1.98, 6.12, "limit 6 m/s (20 ft/s)", color=BRASS, ha="right")
    ax.axvline(rec["cd_for_6"], color="#999", lw=.6, ls=":")
    ax.text(rec["cd_for_6"] + .02, 7.6, f"smallest C$_D$ = {rec['cd_for_6']:.2f}", color="#555")
    ax.plot([MAIN["cd"]], [rec["main_v"]], "o", color=NAVY, ms=4)
    ax.text(MAIN["cd"] + .03, rec["main_v"] + .15, f"design C$_D$ 1.5: {rec['main_v']:.2f} m/s", color=NAVY)
    ax.set_xlabel("Drag coefficient of the main parachute, C$_D$"); ax.set_ylabel("Landing speed (m/s)")
    ax.set_xlim(0.5, 2.0); ax.set_ylim(3.5, 8.5)
    fig.tight_layout(); fig.savefig(os.path.join(FIG, "landing-speed.png"), transparent=True); plt.close(fig)


if __name__ == "__main__":
    res, h = main()
    draw(res, h)
    print(json.dumps(res, indent=1, sort_keys=True))
