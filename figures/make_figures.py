#!/usr/bin/env python3
"""Figures of the paper and of the introduction.

The curves are ordinary floating-point illustrations. The certified numbers
(amplitudes and the nine located modes) are read from logs/certifier_output.txt.
The position of the mode d = 4, m = 6 is a nonrigorous value.
Usage: python3 -B figures/make_figures.py
"""
import glob
import os
import re

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from matplotlib import font_manager
from scipy.integrate import solve_ivp

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
INTRO = os.path.join(ROOT, "intro", "figures")
LOG = os.path.join(ROOT, "logs", "certifier_output.txt")
for name in ("regular", "bold", "italic"):
    for p in glob.glob("/usr/share/texmf/fonts/opentype/public/lm/lmroman10-%s.otf" % name):
        font_manager.fontManager.addfont(p)
plt.rcParams.update({"font.family": ["Latin Modern Roman", "serif"], "mathtext.fontset": "cm",
                     "font.size": 10, "axes.linewidth": 0.8, "savefig.dpi": 300,
                     "axes.unicode_minus": False})
BLUE, RED, GREY, GOLD = "#1f4e79", "#a02020", "#555555", "#b36b00"
COL = {2: BLUE, 3: RED, 4: GOLD}
WORD = {2: "two", 3: "three", 4: "four"}
R0, R1 = 0.05, 14.0


def read_log():
    amp, modes, d, cur = {}, [], None, None
    for line in open(LOG):
        t = re.match(r"-+ degree (\d)", line)
        if t:
            d = int(t.group(1))
        t = re.match(r"\s*A_lo\D*?(?:\(.*?\))\s+(\S+)", line)
        if t and d not in amp:
            amp[d] = float.fromhex(line.split()[-1])
        t = re.match(r"\s*DISC d=(\d) m=(\d)", line)
        if t:
            cur = [int(t.group(1)), int(t.group(2))]
        if "omega* re (centre)" in line:
            cur.append(float.fromhex(line.split()[-1]))
        if "omega* im (centre)" in line:
            cur.append(float.fromhex(line.split()[-1]))
            modes.append(tuple(cur))
    assert sorted(amp) == [2, 3, 4] and len(modes) == 9, (amp, modes)
    return amp, modes


def solve(d, A, m=None):
    """The profile, and with m also two regular solutions of L_m w = 0."""
    k = [d] if m is None else [d, d + m, abs(d - m), d + m, abs(d - m)]

    # Each function is r^k g(r); integrate g to keep the start well scaled.
    def rhs(r, y):
        out = np.empty_like(y)
        f = r**d * y[0]
        out[0] = y[1]
        out[1] = -(2 * d + 1) / r * y[1] - (1 - f * f) * y[0]
        if m is not None:
            a, b = k[1], k[2]
            for j in (2, 6):
                g, gp, h, hp = y[j:j + 4]
                out[j], out[j + 2] = gp, hp
                out[j + 1] = -(2 * a + 1) / r * gp + (2 * f * f - 1) * g + f * f * r**(b - a) * h
                out[j + 3] = -(2 * b + 1) / r * hp + (2 * f * f - 1) * h + f * f * r**(a - b) * g
        return out
    s = R0 * R0
    y0 = [A * (1 - s / (4 * (d + 1))), -A * R0 / (2 * (d + 1))]
    if m is not None:
        a, b = k[1], k[2]
        y0 += [1 - s / (4 * (a + 1)), -R0 / (2 * (a + 1)), 0, 0]
        y0 += [0, 0, 1 - s / (4 * (b + 1)), -R0 / (2 * (b + 1))]
    r = np.linspace(R0, R1, 2800)
    y = solve_ivp(rhs, (R0, R1), y0, method="DOP853", t_eval=r, rtol=1e-12, atol=1e-30).y
    if m is None:
        return r, r**d * y[0]
    return r, r**(k[1] + k[2] + 1) * (y[2] * y[8] - y[6] * y[4])


def fig_profile(amp):
    fig, ax = plt.subplots(figsize=(5.6, 2.9))
    for d in (2, 3, 4):
        r, f = solve(d, amp[d])
        # Shooting loses the separatrix far out; there the expansion at infinity is drawn.
        far = r > {2: 10, 3: 11, 4: 13}[d]
        f[far] = 1 - d**2 / (2 * r[far]**2) - d**2 * (8 + d**2) / (8 * r[far]**4)
        ax.plot(np.r_[0, r], np.r_[0, f], color=COL[d], lw=1.7, label="$d=%d$" % d)
    ax.axhline(1, color=GREY, lw=0.7, ls=":")
    ax.legend(frameon=False, loc="lower right")
    ax.set(xlim=(0, 14), ylim=(0, 1.05), xlabel="$r$", ylabel="$f(r)$")
    ax.spines[["top", "right"]].set_visible(False)
    fig.tight_layout(); fig.savefig(os.path.join(HERE, "profile.png")); plt.close(fig)


def fig_index(amp):
    fig, axs = plt.subplots(1, 3, figsize=(7.4, 3.0), sharey=True)
    shades = ["#1f4e79", "#a02020", "#b36b00", "#2e7d5b", "#6a4c93", "#555555"]
    styles = ["-", "--", "-.", ":", (0, (5, 1, 1, 1, 1, 1)), "-"]
    for ax, d in zip(axs, (2, 3, 4)):
        for i, m in enumerate(range(2, 2 * d)):
            r, p = solve(d, amp[d], m)
            p = p / np.max(np.abs(p))
            zeros = r[1:][p[1:] * p[:-1] < 0]
            print("d=%d m=%d zeros of det S:" % (d, m), " ".join("%.3f" % z for z in zeros))
            ax.plot(r, p, color=shades[i], ls=styles[i], lw=1.4, label="$m=%d$" % m)
            ax.plot(zeros, 0 * zeros, "o", ms=4, color=shades[i], zorder=5)
        ax.axhline(0, color="black", lw=0.7)
        ax.set_yscale("symlog", linthresh=1e-9, linscale=0.6)
        ax.set(xlim=(0, 14), ylim=(-3, 30), xlabel="$r$", title="$d=%d$" % d)
        ax.set_yticks([-1, -1e-4, -1e-8, 0, 1e-8, 1e-4, 1])
        ax.minorticks_off()
        ax.spines[["top", "right"]].set_visible(False)
        ax.legend(fontsize=7.5, frameon=False, loc="upper left", ncol=2,
                  handlelength=2.4, columnspacing=1.0, borderaxespad=0.1)
    axs[0].set_ylabel("$\\det S$, scaled")
    fig.tight_layout(); fig.savefig(os.path.join(HERE, "index.png")); plt.close(fig)


def spectrum(path, modes, words):
    fig, ax = plt.subplots(figsize=(5.8, 3.7))
    for d in (2, 3, 4):
        pts = [z for z in modes if z[0] == d]
        ax.plot([z[2] for z in pts], [z[3] for z in pts], "o", color=COL[d], ms=6,
                label=("degree " + WORD[d]) if words else "$d=%d$" % d)
        for z in pts:
            left = z[:2] == (4, 2)
            ax.annotate("$m=%d$" % z[1], z[2:], xytext=(-7 if left else 7, -3), color=COL[d],
                        textcoords="offset points", ha="right" if left else "left", fontsize=9)
    ax.plot([0.1518736754], [3.309e-12], "o", mfc="white", mec=GOLD, mew=1.4, ms=6)
    ax.annotate("$m=6$", (0.1518736754, 3.309e-12), xytext=(7, -3), textcoords="offset points",
                color=GOLD, fontsize=9)
    ax.set_yscale("log")
    ax.set(xlim=(0, 0.9), ylim=(5e-13, 2e-2))
    ax.set_xlabel("pitch" if words else "$\\mathrm{Re}\\,\\omega$")
    ax.set_ylabel("growth rate" if words else "$\\mathrm{Im}\\,\\omega$")
    ax.grid(axis="y", color="#dddddd", lw=0.6)
    ax.set_axisbelow(True)
    ax.spines[["top", "right"]].set_visible(False)
    ax.legend(frameon=False, loc="lower right")
    fig.tight_layout(); fig.savefig(path); plt.close(fig)


def fig_shapes():
    """Core outlines rho(theta) = 1 + 0.22 cos(m theta), an illustration."""
    fig, axs = plt.subplots(1, 3, figsize=(6.4, 2.3))
    t = np.linspace(0, 2 * np.pi, 600)
    for ax, m, name in zip(axs, (2, 3, 4), ("two-fold", "three-fold", "four-fold")):
        ax.set_facecolor("#c9d8e8")
        ax.plot(np.cos(t), np.sin(t), color=GREY, lw=1, ls="--", zorder=3)
        rho = 1 + 0.22 * np.cos(m * t)
        ax.fill(rho * np.cos(t), rho * np.sin(t), color="white", zorder=1)
        ax.plot(rho * np.cos(t), rho * np.sin(t), color=BLUE, lw=1.6, zorder=2)
        ax.set(xlim=(-1.6, 1.6), ylim=(-1.6, 1.6), aspect="equal", xticks=[], yticks=[])
        ax.set_title(name, fontsize=10)
    fig.tight_layout(); fig.savefig(os.path.join(INTRO, "shapes.png")); plt.close(fig)


if __name__ == "__main__":
    A, M = read_log()
    fig_profile(A)
    fig_index(A)
    spectrum(os.path.join(HERE, "spectrum.png"), M, False)
    spectrum(os.path.join(INTRO, "rates.png"), M, True)
    fig_shapes()
