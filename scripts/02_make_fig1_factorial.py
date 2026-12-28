#!/usr/bin/env python3
# 업데이트: 2026-12-28 23:15 KST
"""02_make_fig1_factorial.py — Figure 1: 7-condition (35-model) ipTM / PAE contrast with the 2x2 factorial dsDNA interaction.

  T    trna73_native          mature tRNA-Asn(GUU) 73 nt RNA           seed 202001
  P    pretrna536_native      pre-tRNA-Asn(GTT) 536 nt RNA (36+463+37) seed 202004
  N    dsdna29_native         native 29 bp dsDNA (tRNA gene 20-48)   seed 202006
  S    dsdna29_shuffled       composition-matched shuffled 29 bp DNA seed 202007
  N+Mg dsdna29_native_mg      native 29 bp dsDNA + Mg2+              seed 202010
  S+Mg dsdna29_shuffled_mg    shuffled 29 bp dsDNA + Mg2+            seed 202011
  R    dsdna29_2ostref        2OST reference 29 bp dsDNA (I-Ssp6803I)  seed 202008

Reads data/verified_numbers.json; writes figures/fig1_factorial_iptm_pae.{png,pdf}.
"""
import os
import json

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
PKG = os.path.dirname(HERE)
DATA = os.path.join(PKG, "data", "verified_numbers.json")
FIG = os.path.join(PKG, "figures")
os.makedirs(FIG, exist_ok=True)

D = json.load(open(DATA))
ROWS = D["models"]
ORDER = ["trna73_native", "pretrna536_native", "dsdna29_native", "dsdna29_shuffled", "dsdna29_native_mg", "dsdna29_shuffled_mg", "dsdna29_2ostref"]
COL = {
    "trna73_native": "#9AA0A6",
    "pretrna536_native": "#5F6B7A",
    "dsdna29_native": "#5B9EC0",
    "dsdna29_shuffled": "#E3A055",
    "dsdna29_native_mg": "#1F5F8B",
    "dsdna29_shuffled_mg": "#B04A32",
    "dsdna29_2ostref": "#7B4FA0",
}
LAB = {
    "trna73_native": "tRNA73\n(RNA)",
    "pretrna536_native": "pre-tRNA536\n(RNA)",
    "dsdna29_native": "dsDNA29\nnative",
    "dsdna29_shuffled": "dsDNA29\nshuffled",
    "dsdna29_native_mg": "native\n+ Mg²⁺",
    "dsdna29_shuffled_mg": "shuffled\n+ Mg²⁺",
    "dsdna29_2ostref": "2OSTref\ndsDNA",
}


def vals(cond, key):
    return np.array([r[key] for r in ROWS if r["condition"] == cond], dtype=float)


def jitter(n, seed):
    return np.random.default_rng(seed).uniform(-0.13, 0.13, n)


def strip_panel(ax, key, ylabel, title, ylim, fmt="{:.2f}", note_mean=True):
    for i, cond in enumerate(ORDER):
        v = vals(cond, key)
        x = i + jitter(len(v), 100 + i)
        ax.scatter(x, v, s=44, color=COL[cond], edgecolors="white", linewidths=0.8, zorder=4)
        ax.plot([i - 0.20, i + 0.20], [v.mean()] * 2, color=COL[cond], lw=2.6, zorder=5)
        ymax = v.max()
        ax.text(i, ymax + 0.022 * (ylim[1] - ylim[0]), f"{fmt.format(v.min())}–{fmt.format(v.max())}",
                ha="center", va="bottom", fontsize=6.9, color="#222222")
    ax.set_xticks(range(len(ORDER)))
    ax.set_xticklabels([LAB[c] for c in ORDER], fontsize=5.9)
    ax.set_ylabel(ylabel, fontsize=8.2)
    ax.set_title(title, loc="left", fontweight="bold", fontsize=9.3)
    ax.set_ylim(*ylim)
    ax.grid(axis="y", alpha=0.16)
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)


fig, axes = plt.subplots(2, 2, figsize=(13.0, 8.4))

# ---- A: global ipTM ----
ax = axes[0, 0]
strip_panel(ax, "iptm", "global ipTM (higher = higher interface prediction confidence)",
            "A  ipTM — 7 conditions × 5 models (bar = mean; range labelled)", (0.0, 0.96), "{:.2f}")
ax.axhline(0.6, color="#888888", ls=":", lw=1.0)
ax.text(0.02, 0.612, "ipTM 0.6 (guide)", fontsize=6.2, color="#666666")
# highlight the inversion brackets
for (i, j, y, txt) in [(2, 3, 0.81, "S > N  5/5"), (4, 5, 0.92, "S+Mg > N+Mg  5/5")]:
    ax.plot([i, i, j, j], [y - 0.02, y, y, y - 0.02], color="#555555", lw=0.9)
    ax.text((i + j) / 2, y + 0.008, txt, ha="center", va="bottom", fontsize=6.3, color="#333333")

# ---- B: PAE A -> NA ----
ax = axes[0, 1]
strip_panel(ax, "pae_min_A_to_NA", "PAE min A→NA (Å, lower = better)",
            "B  PAE minimum protein→nucleic acid", (0, 35.0), "{:.1f}")
ax.axhline(5.0, color="#888888", ls=":", lw=1.0)
ax.text(0.02, 5.35, "5 Å (guide)", fontsize=6.2, color="#666666")

# ---- C: PAE NA -> A ----
ax = axes[1, 0]
strip_panel(ax, "pae_min_NA_to_A", "PAE min NA→protein (Å, lower = better)",
            "C  PAE minimum nucleic acid→protein", (0, 35.0), "{:.1f}")
ax.axhline(5.0, color="#888888", ls=":", lw=1.0)

# ---- D: 2x2 interaction plot ----
ax = axes[1, 1]
cells = [("dsdna29_native", 0.0), ("dsdna29_native_mg", 0.0),
         ("dsdna29_shuffled", 1.0), ("dsdna29_shuffled_mg", 1.0)]
for cond, x0 in cells:
    v = vals(cond, "iptm")
    ax.scatter(x0 + jitter(len(v), 300 + ORDER.index(cond)), v, s=44, color=COL[cond],
               edgecolors="white", linewidths=0.8, zorder=4)
    ax.plot([x0 - 0.12, x0 + 0.12], [v.mean()] * 2, color=COL[cond], lw=2.6, zorder=5)
n_m = vals("dsdna29_native", "iptm").mean()
nm_m = vals("dsdna29_native_mg", "iptm").mean()
s_m = vals("dsdna29_shuffled", "iptm").mean()
sm_m = vals("dsdna29_shuffled_mg", "iptm").mean()
ax.plot([0.0, 1.0], [n_m, s_m], color="#5B9EC0", lw=1.8, ls="--", zorder=2, label="no Mg²⁺")
ax.plot([0.0, 1.0], [nm_m, sm_m], color="#1F5F8B", lw=1.8, ls="-", zorder=2, label="+ Mg²⁺")
ax.set_xticks([0, 1])
ax.set_xticklabels(["native 29 bp", "shuffled 29 bp"], fontsize=7.6)
ax.set_xlim(-0.35, 1.35)
ax.set_ylim(0.0, 0.92)
ax.set_ylabel("mean ipTM", fontsize=8.2)
ax.set_title("D  2×2 factorial (dsDNA29 only): sequence effect vs Mg²⁺ effect",
             loc="left", fontweight="bold", fontsize=9.3)
ax.grid(axis="y", alpha=0.16)
for s in ("top", "right"):
    ax.spines[s].set_visible(False)
ax.legend(fontsize=7.0, frameon=False, loc="upper left")
ax.text(0.03, 0.045,
        "2×2 means (5 models each):   N 0.340  |  N+Mg 0.540  |  S 0.660  |  S+Mg 0.762\n"
        "Mg effect: N +0.200, S +0.102   ·   sequence effect: no Mg −0.320, +Mg −0.222\n"
        "interaction: +0.098   ·   ipTM S > N in both Mg states (25/25 cross-pairs each)\n"
        "not in 2×2: R 2OSTref ipTM 0.13–0.26 (m3–m4 detached, min 40.4–52.6 Å); P 0.10–0.27; T 0.09–0.15",
        transform=ax.transAxes, fontsize=5.9, color="#222222",
        bbox=dict(boxstyle="round,pad=0.35", fc="#F4F7FA", ec="#CBD3DD", lw=0.6))

fig.suptitle("AF3 #202 — 7 conditions × 5 models (35 models): tRNA73 & pre-tRNA536 (RNA) vs dsDNA29 native / shuffled / ± Mg²⁺ / 2OSTref "
             "(useStructureTemplate: false)",
             fontsize=9.4, fontweight="bold", y=0.985)
fig.text(0.5, 0.029,
         "useStructureTemplate: false (7/7 job requests) = inference-time template blocking; the input MSA and the model's learned memory are retained.\n"
         "Chains verified per model from output mmCIF/full-data token counts: A = YP_009788421.1 (125 aa) · RNA jobs B = 73/536 nt · DNA jobs top/bottom 29 nt (N,S: B/C; N+Mg,S+Mg: C/D; R: B/C) · Mg²⁺ jobs B = MG, C/D = DNA (AF3 reordered chains).\n"
         "One seed per condition: the 5 models are pseudo-replicates, not independent biological replicates. Source: data/verified_numbers.json (ranges_means, factorial_2x2, models).",
         ha="center", va="center", fontsize=5.5, color="#555555", linespacing=1.3)
fig.tight_layout(rect=[0, 0.06, 1, 0.955])
out = os.path.join(FIG, "fig1_factorial_iptm_pae")
fig.savefig(out + ".png", dpi=300)
fig.savefig(out + ".pdf")
print("wrote", out + ".png / .pdf")
