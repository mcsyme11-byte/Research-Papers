"""Draws figures/naca2412.png from the NACA four-digit equations (Abbott and von Doenhoff, 1959, section 6.4).
A figure drawn for a paper keeps the script that drew it here, so it can be checked and drawn again.
Run from the paper's folder:  python3 figures/src/airfoil.py
© 2026 Malcolm Syme · mcsyme11@gmail.com"""
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

m, p, t = 0.02, 0.4, 0.12                                   # NACA 2412
x = (1 - np.cos(np.linspace(0, np.pi, 200))) / 2
yt = 5 * t * (0.2969 * np.sqrt(x) - 0.1260 * x - 0.3516 * x**2 + 0.2843 * x**3 - 0.1015 * x**4)
yc = np.where(x < p, m / p**2 * (2 * p * x - x**2), m / (1 - p)**2 * ((1 - 2 * p) + 2 * p * x - x**2))
dyc = np.where(x < p, 2 * m / p**2 * (p - x), 2 * m / (1 - p)**2 * (p - x))
th = np.arctan(dyc)
xu, yu, xl, yl = x - yt * np.sin(th), yc + yt * np.cos(th), x + yt * np.sin(th), yc - yt * np.cos(th)

plt.rcParams.update({"font.family": "serif", "font.size": 9})
fig, ax = plt.subplots(figsize=(6, 1.9), dpi=200)
ax.fill(np.r_[xu, xl[::-1]], np.r_[yu, yl[::-1]], color="#E8DDC2", ec="#141B26", lw=1)
ax.plot(x, yc, color="#7E6A45", lw=.8, ls="--", label="Mean camber line")
ax.set_aspect("equal"); ax.set_xlabel("x / c"); ax.set_ylabel("y / c")
ax.set_ylim(-.08, .14); ax.legend(frameon=False, loc="upper right"); ax.spines[["top", "right"]].set_visible(False)
fig.tight_layout(); fig.savefig("figures/naca2412.png", transparent=True)
