#!/usr/bin/env python3
# 업데이트: 2026-12-28 13:25 KST
"""05_make_fig4_residues.py — Figure 4: residue-level pLDDT and nucleic-acid contact profiles.

Per-residue protein-A profiles (residues 1-125), averaged over the 5 models of each condition.
Reads data/verified_numbers.json; writes figures/fig4_residue_plddt_contacts.{png,pdf}.
"""
import os
import json

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.colors import LinearSegmentedColormap

HERE = os.path.dirname(os.path.abspath(__file__))
PKG = os.path.dirname(HERE)
DATA = os.path.join(PKG, "data", "verified_numbers.json")
FIG = os.path.join(PKG, "figures")
os.makedirs(FIG, exist_ok=True)

D = json.load(open(DATA))
ROWS = D["models"]
PROF = D["residue_profiles"]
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
    "trna73_native": "tRNA73 (RNA)",
    "pretrna536_native": "pre-tRNA536 (RNA)",
    "dsdna29_native": "dsDNA29 native",
    "dsdna29_shuffled": "dsDNA29 shuffled",
    "dsdna29_native_mg": "native + Mg²⁺",
    "dsdna29_shuffled_mg": "shuffled + Mg²⁺",
    "dsdna29_2ostref": "2OSTref dsDNA",
}
X = np.arange(1, 126)
CAT = {22: "D22", 35: "Q35", 37: "K37"}
ACID = {17: "D17", 26: "D26"}

fig, axes = plt.subplots(2, 2, figsize=(13.0, 8.4))

# ---------------- A: pLDDT profile ----------------
ax = axes[0, 0]
for cond in ORDER:
    m = np.array(PROF[cond]["plddt_mean"])
    lo = np.array(PROF[cond]["plddt_min"])
    hi = np.array(PROF[cond]["plddt_max"])
    ax.fill_between(X, lo, hi, color=COL[cond], alpha=0.14, lw=0)
    ax.plot(X, m, color=COL[cond], lw=1.5, label=LAB[cond])
for r, nm in {**CAT, **ACID}.items():
    ax.axvline(r, color="#555555", ls=":", lw=0.7, alpha=0.7)
    ax.text(r, 99.0, nm, rotation=90, ha="right", va="top", fontsize=5.6, color="#444444")
ax.set_xlim(1, 125)
ax.set_ylim(35, 100)
ax.set_xlabel("protein residue (YP_009788421.1, 125 aa)", fontsize=8.2)
ax.set_ylabel("per-residue pLDDT (mean, min–max band)", fontsize=8.2)
ax.set_title("A  Protein pLDDT profile — RNA jobs fold with low confidence",
             loc="left", fontweight="bold", fontsize=9.0)
ax.grid(alpha=0.16)
for s in ("top", "right"):
    ax.spines[s].set_visible(False)
ax.legend(fontsize=5.8, frameon=False, ncol=2, loc="lower left")

# ---------------- B: min distance profile ----------------
ax = axes[0, 1]
for cond in ORDER:
    y = np.clip(np.array(PROF[cond]["min_dist_na_mean"]), 0.5, 40)
    ax.plot(X, y, color=COL[cond], lw=1.5, label=LAB[cond])
ax.axhline(4.0, color="#555555", ls="--", lw=0.9)
ax.text(124, 4.35, "4 Å contact", fontsize=6.0, color="#444444", ha="right")
for r, nm in CAT.items():
    ax.axvline(r, color="#555555", ls=":", lw=0.7, alpha=0.7)
    ax.text(r, 36.0, nm, rotation=90, ha="right", va="top", fontsize=5.8, color="#444444")
ax.set_yscale("log")
ax.set_ylim(0.5, 45)
ax.set_xlim(1, 125)
ax.set_xlabel("protein residue", fontsize=8.2)
ax.set_ylabel("min distance to NA (Å, log; mean of 5 models)", fontsize=8.2)
ax.set_title("B  Contact footprint (min distance to NA per residue)",
             loc="left", fontweight="bold", fontsize=9.0)
ax.grid(alpha=0.16, which="both")
for s in ("top", "right"):
    ax.spines[s].set_visible(False)

# ---------------- C: contact frequency heatmap ----------------
ax = axes[1, 0]
M = np.array([PROF[c]["contact_freq_lt4"] for c in ORDER])
cmap = LinearSegmentedColormap.from_list("cf", ["#FFFFFF", "#DCE9F1", "#7FB2CE", "#1F5F8B", "#B03A2E"])
im = ax.imshow(M, aspect="auto", interpolation="nearest", cmap=cmap, vmin=0, vmax=1,
               extent=[1, 125, len(ORDER) - 0.5, -0.5])
for r in CAT:
    ax.axvline(r, color="#1B2A41", ls=":", lw=0.7, alpha=0.7)
ax.set_yticks(range(len(ORDER)))
ax.set_yticklabels([LAB[c] for c in ORDER], fontsize=7.0)
ax.set_xlabel("protein residue (dotted lines: D22, Q35, K37; color = fraction of 5 models in contact < 4 Å)", fontsize=8.0)
ax.set_title("C  Contact frequency per residue (7 conditions × 5 models)",
             loc="left", fontweight="bold", fontsize=9.0)
cb = fig.colorbar(im, ax=ax, fraction=0.03, pad=0.015)
cb.set_label("fraction of models in contact (<4 Å)", fontsize=6.8)
cb.ax.tick_params(labelsize=6.0)

# ---------------- D: catalytic / acidic residue distances ----------------
ax = axes[1, 1]
res_list = ["D22", "Q35", "K37", "D17", "D26"]
for gi, rname in enumerate(res_list):
    for ci, cond in enumerate(ORDER):
        v = np.array([r["catalytic"][rname]["min"] for r in ROWS if r["condition"] == cond], dtype=float)
        x = gi + (ci - 3.0) * 0.10
        ax.scatter([x] * len(v), v, s=20, color=COL[cond], edgecolors="white", linewidths=0.4, zorder=4)
        ax.plot([x - 0.045, x + 0.045], [v.mean()] * 2, color=COL[cond], lw=1.5, zorder=5)
ax.axhline(4.0, color="#555555", ls="--", lw=0.9)
ax.set_yscale("log")
ax.set_ylim(0.7, 110)
ax.set_xticks(range(len(res_list)))
ax.set_xticklabels(["D22\n(catalytic)", "Q35\n(catalytic)", "K37\n(general base)", "D17\n(secondary)", "D26\n(secondary)"],
                   fontsize=7.0)
ax.set_ylabel("min distance to NA (Å, log)", fontsize=8.2)
ax.set_title("D  Catalytic triad → NA distances by condition (log)",
             loc="left", fontweight="bold", fontsize=9.0)
ax.grid(alpha=0.16, which="both")
for s in ("top", "right"):
    ax.spines[s].set_visible(False)
handles = [plt.Line2D([0], [0], marker="o", color="w", markerfacecolor=COL[c], markersize=6, label=LAB[c])
           for c in ORDER]
ax.legend(handles=handles, fontsize=5.3, frameon=False, ncol=2, loc="upper left")

fig.suptitle("AF3 #202 — residue-level pLDDT and nucleic-acid contacts of YP_009788421.1 across 7 conditions (35 models)",
             fontsize=10.2, fontweight="bold", y=0.985)
fig.text(0.5, 0.032,
         "Profiles are averages over the 5 models of each condition (one seed per condition; pseudo-replicates). "
         "pLDDT from mmCIF B-factors; distances from mmCIF heavy-atom coordinates.\n"
         "Source: data/verified_numbers.json (residue_profiles, models).",
         ha="center", va="center", fontsize=5.9, color="#555555", linespacing=1.35)
fig.tight_layout(rect=[0, 0.06, 1, 0.955])
out = os.path.join(FIG, "fig4_residue_plddt_contacts")
fig.savefig(out + ".png", dpi=300)
fig.savefig(out + ".pdf")
print("wrote", out + ".png / .pdf")
