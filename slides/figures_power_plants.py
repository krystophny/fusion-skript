"""Deck figures for Chapter 11: operating space, D-T records, triple product, HTS coils.

Run:  python3 slides/figures_power_plants.py
      -> slides/build/fig/{hugill_1..3,hugill,dt_records,triple_year,hts_coil}.{svg,png}

Hugill diagram: x = n R / B, y = 1/q* with the shaped-cylinder safety factor
q* = (2 pi a^2 B / (mu0 R I_p)) (1 + kappa^2)/2. Greenwald n_G = I_p/(pi a^2) becomes the
straight line x = (1 + kappa^2)/2 * 15.9 * (1/q*) in units of 10^19 m^-2 T^-1 (I_p in MA).
Machine points: notebooks/presets.json (JET 42976, ITER Q = 10, SPARC design).
The low-density boundary is drawn schematically (runaway electrons, locked modes).
D-T records: sources in the DT list below. Triple product: Wurzel and Hsu,
Phys. Plasmas 29, 062103 (2022), CC BY 4.0. HTS coil: NCSX modular coil filament
(data/ch05/ncsx.json), tape frame with its wide face normal to the coil's own
plane-like surface (normal = component of x - centroid perpendicular to the tangent).
"""
import csv
import json
import sys
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.ticker import FuncFormatter

sys.path.insert(0, str(Path(__file__).resolve().parent))
from figures import BLUE, GREEN, GREY, GRID, INK, MM, MUTED, ORANGE, ROOT, save, style  # noqa: E402

PRESETS = json.loads((ROOT / "notebooks/presets.json").read_text())


def q_star(p):
    a, R, B, I, k = p["a"], p["R"], p["B"], p["I"], p["kappa"]
    return 2 * np.pi * a**2 * B / (4e-7 * np.pi * R * I * 1e6) * (1 + k**2) / 2


def hugill(step):
    """Operating space in normalised current and density, built up in four steps."""
    kappa = 1.7
    slope = (1 + kappa**2) / 2 * 10 / np.pi / 0.2     # x_G per unit 1/q*, 10^19 units
    fig, ax = plt.subplots(figsize=(170 * MM, 125 * MM))
    xmax, ymax = 22, 0.62
    ax.set_xlim(0, xmax)
    ax.set_ylim(0, ymax)
    ax.set_xlabel(r"$\bar n R / B$  [$10^{19}$ m$^{-2}$ T$^{-1}$]")
    ax.set_ylabel(r"$1/q_*\ \propto\ I_p$")
    y = np.linspace(0, ymax, 200)
    # current limit
    ax.axhspan(0.5, ymax, color=GREY, alpha=0.45, lw=0)
    ax.axhline(0.5, color=INK, lw=2)
    ax.text(0.4, 0.535, r"$q_* < 2$: kink, disruption", fontsize=17, color=INK, va="center")
    if step >= 2:
        x_g = slope * y
        ax.fill_betweenx(y, x_g, xmax, where=y <= 0.5, color=GREY, alpha=0.45, lw=0)
        ax.plot(x_g[y <= 0.5], y[y <= 0.5], color=INK, lw=2)
        ax.text(slope * 0.27 + 0.6, 0.27, r"$\bar n > n_G = I_p/\pi a^2$", fontsize=17,
                color=INK, rotation=0, va="center")
    if step >= 3:
        yl = np.linspace(0, 0.5, 100)
        x_low = 0.6 + 2.2 * yl
        ax.fill_betweenx(yl, 0, x_low, color=ORANGE, alpha=0.18, lw=0)
        ax.plot(x_low, yl, color=ORANGE, lw=1.6, ls=(0, (4, 3)))
        ax.annotate("runaways, locked modes", xy=(1.0, 0.18), xytext=(3.2, 0.06), fontsize=15, color=ORANGE,
                    arrowprops=dict(arrowstyle="-", color=ORANGE, lw=1))
    if step >= 4:
        for key, dx, dy in (("JET", 0.4, -0.035), ("ITER", 0.4, 0.0), ("SPARC", 0.4, 0.02)):
            p = PRESETS[key]
            x = p["n19"] * p["R"] / p["B"]
            yy = 1 / q_star(p)
            ax.plot(x, yy, "o", ms=10, color=BLUE, mec="white", mew=1)
            ax.text(x + dx, yy + dy, key, fontsize=17, color=BLUE, va="center")
    ax.grid(True, color=GRID, lw=0.6)
    fig.tight_layout()
    save(fig, "hugill" if step == 4 else f"hugill_{step}")


# D-T plasmas: fusion power against the time over which it was produced.
# label, duration [s], P_fus [MW], design?, label offset factor in P.
# JET 1997: 16.1 MW peak for 0.85 s (EUROfusion DTE2 release, 2021).
# JET DTE2 pulse 99971 (2021): 59 MJ in 5 s. JET DTE3 pulse 104522 (2023): 69.26 MJ in 5.2 s
# (IPP press release 01/2024). Designs: SPARC 140 MW for about 10 s (Creely et al., JPP 86,
# 865860502, 2020); ITER Q = 10: 500 MW for 400 s; EU-DEMO-type plant: 2 GW in 2 h pulses.
DT = [
    ("JET 1997", 0.85, 16.1, False, -1.0),
    ("JET 2021", 5.0, 59.0 / 5.0, False, 0.62),
    ("JET 2023", 5.2, 69.26 / 5.2, False, 1.45),
    ("SPARC", 10.0, 140.0, True, 1.0),
    ("ITER", 400.0, 500.0, True, 1.0),
    ("power plant", 7200.0, 2000.0, True, 1.0),
]


def dt_records(entries=DT):
    """Fusion power against duration with lines of equal pulse energy."""
    fig, ax = plt.subplots(figsize=(230 * MM, 128 * MM))
    ax.set_xscale("log")
    ax.set_yscale("log")
    ax.set_xlim(0.1, 6e7)
    ax.set_ylim(1, 1e4)
    t = np.logspace(-1, 7.5, 50)
    for E, lab in ((1e1, "10 MJ"), (1e2, "100 MJ"), (1e3, "1 GJ"), (1e4, "10 GJ"), (1e5, "100 GJ"),
                   (1e6, "1 TJ"), (1e7, "10 TJ")):
        ax.plot(t, E / t, color=GRID, lw=1.2, zorder=0)
        x = E / 2.2
        if 0.15 < x < 2e7:
            ax.text(x, 2.2 * 1.1, lab, color=MUTED, fontsize=14, rotation=-33, ha="center", va="bottom")
    for e in entries:
        lab, dur, P, design, dy = e
        ax.plot(dur, P, "o", ms=11, color="white" if design else ORANGE, mec=INK if design else "white",
                mew=1.8 if design else 1, zorder=3)
        left = dy < 0
        ax.text(dur / 1.35 if left else dur * 1.35, P * abs(dy), lab, fontsize=16, color=INK, va="center",
                ha="right" if left else "left", zorder=3)
    ax.set_xlabel("duration  [s]")
    ax.set_ylabel(r"$P_{\rm fus}$  [MW]")
    ax.xaxis.set_major_formatter(FuncFormatter(lambda v, _: {0.1: "0.1", 1: "1", 10: "10"}.get(v, f"$10^{{{int(round(np.log10(v)))}}}$")))
    ax.yaxis.set_major_formatter(FuncFormatter(lambda v, _: {1: "1", 10: "10", 100: "100"}.get(v, f"$10^{{{int(round(np.log10(v)))}}}$")))
    ax.text(3.15e7 * 0.9, 1.25, "1 year", color=MUTED, fontsize=14, ha="right")
    ax.axvline(3.15e7, color=GREY, lw=0.8, ls=":")
    fig.tight_layout()
    save(fig, "dt_records")


def triple_year():
    """Peak n T tau_E of magnetic confinement experiments against year."""
    rows = []
    with open(ROOT / "data/ch04/wurzel_hsu_2022.csv") as f:
        lines = [l for l in f if not l.startswith("#")]
    for r in csv.DictReader(lines):
        if r["table"] == "8" or not r["nTtau_keVsm3"]:
            continue
        rows.append(r)
    fig, ax = plt.subplots(figsize=(230 * MM, 128 * MM))
    ax.set_yscale("log")
    ax.set_xlim(1955, 2040)
    ax.set_ylim(1e12, 3e22)
    groups = (("Tokamak", BLUE, "tokamak"), ("Stellarator", ORANGE, "stellarator"))
    for r in rows:
        x, v = int(r["year"]), float(r["nTtau_keVsm3"])
        proj = r["shot"] == "Projected"
        c = BLUE if r["concept"] in ("Tokamak", "Spherical Tokamak") else ORANGE if r["concept"] == "Stellarator" else GREY
        if proj:
            ax.plot(x, v, "o", ms=11, mfc="white", mec=INK, mew=1.8, zorder=3)
            ax.text(x - 1.2, v, r["project"], fontsize=16, ha="right", va="center")
        else:
            ax.plot(x, v, "o", ms=8 if c != GREY else 6, color=c, mec="white", mew=0.6,
                    alpha=1 if c != GREY else 0.7, zorder=2)
    ign = 4.4e5 / 1.602176634e-16             # 4.4 bar s (Chapter 4) in keV s m^-3
    ax.axhline(ign, color=ORANGE, lw=1.4, ls=(0, (5, 3)))
    ax.text(1957, ign * 1.5, r"ignition: $n k_B T \tau_E = 4.4$ bar s", color=ORANGE, fontsize=15)
    for lab, c in (("tokamak", BLUE), ("stellarator", ORANGE), ("other magnetic", GREY)):
        ax.plot([], [], "o", color=c, ms=8, label=lab)
    ax.plot([], [], "o", mfc="white", mec=INK, ms=10, label="design")
    ax.legend(loc="lower right", frameon=False, fontsize=15)
    ax.set_xlabel("year")
    ax.set_ylabel(r"$n\, k_B T\, \tau_E$  [keV s m$^{-3}$]")
    ax.yaxis.set_major_formatter(FuncFormatter(lambda v, _: f"$10^{{{int(round(np.log10(v)))}}}$"))
    ax.grid(True, axis="y", color=GRID, lw=0.6)
    fig.tight_layout()
    save(fig, "triple_year")


def coil_frame(xyz, modes=16, M=1200):
    """Smooth closed filament, tangent t, tape normal n (wide-face normal), width direction b."""
    c = np.asarray(xyz)
    if np.allclose(c[0], c[-1]):
        c = c[:-1]
    F = np.fft.rfft(c, axis=0)
    G = np.zeros((M // 2 + 1, 3), complex)
    G[:modes] = F[:modes] * M / len(c)
    p = np.fft.irfft(G, n=M, axis=0)
    dp = (np.roll(p, -1, 0) - np.roll(p, 1, 0)) / 2
    ds = np.linalg.norm(dp, axis=1)
    t = dp / ds[:, None]
    dt = (np.roll(t, -1, 0) - np.roll(t, 1, 0)) / (2 * ds[:, None])
    r = p - p.mean(0)
    n = r - (r * t).sum(1)[:, None] * t
    n /= np.linalg.norm(n, axis=1)[:, None]
    b = np.cross(t, n)
    return p, t, n, b, np.abs((dt * b).sum(1))


def hts_coil():
    """Planar coil against an NCSX modular coil, tape drawn as a ribbon, colour = hard-way curvature."""
    from mpl_toolkits.mplot3d.art3d import Poly3DCollection
    from matplotlib import cm, colors
    coils = json.loads((ROOT / "data/ch05/ncsx.json").read_text())["modular_coils"]
    p, t, n, b, kh = coil_frame(coils[0]["xyz_m"])
    p = p - p.mean(0)
    s = np.linspace(0, 2 * np.pi, len(p), endpoint=False)
    rad = np.sqrt(np.mean(np.sum(p**2, 1)))
    circ = np.stack([np.zeros_like(s), rad * np.cos(s), rad * np.sin(s)], 1)
    _, _, nc, bc, khc = coil_frame(circ)
    norm = colors.Normalize(0, 8)
    cmap = colors.LinearSegmentedColormap.from_list("hard", ["#D6E6F2", BLUE, ORANGE])
    fig = plt.figure(figsize=(257 * MM, 128 * MM))
    w = 0.07
    for i, (pts, bb, kk, title) in enumerate(((circ, bc, khc, "planar coil"), (p, b, kh, "NCSX modular coil"))):
        ax = fig.add_axes([-0.04 + 0.44 * i, 0.06, 0.5, 0.94], projection="3d")
        quads = []
        for j in range(len(pts)):
            k2 = (j + 1) % len(pts)
            quads.append([pts[j] - w * bb[j], pts[j] + w * bb[j], pts[k2] + w * bb[k2], pts[k2] - w * bb[k2]])
        pc = Poly3DCollection(quads, facecolors=cmap(norm(kk)), edgecolors="none")
        ax.add_collection3d(pc)
        L = 0.7 * np.abs(p).max()
        ax.set_xlim(-L, L)
        ax.set_ylim(-L, L)
        ax.set_zlim(-L, L)
        ax.set_box_aspect((1, 1, 1))
        ax.view_init(elev=18, azim=-60)
        ax.set_axis_off()
        ax.text2D(0.5, 0.0, title, transform=ax.transAxes, ha="center", fontsize=18, color=INK)
    cax = fig.add_axes([0.88, 0.2, 0.018, 0.6])
    cb = fig.colorbar(cm.ScalarMappable(norm=norm, cmap=cmap), cax=cax)
    cb.set_label(r"hard-way curvature  [m$^{-1}$]")
    save(fig, "hts_coil")


def main():
    style()
    for k in (1, 2, 3, 4):
        hugill(k)
    triple_year()
    dt_records()
    hts_coil()


if __name__ == "__main__":
    main()
