#!/usr/bin/env python3
# 업데이트: 2026-12-28 23:15 KST
"""03_make_fig2_mg.py — Figure 2: Mg2+ coordination geometry in the two Mg2+ conditions.

  N+Mg dsdna29_native_mg    native 29 bp dsDNA + Mg2+    seed 202010 (5 models)
  S+Mg dsdna29_shuffled_mg  shuffled 29 bp dsDNA + Mg2+  seed 202011 (5 models)

Reference: 2OST (I-Ssp6803I, chain A) Ca2+ site — Ca-D36 OD2 2.27 A, Ca-Q49 OE1 2.26 A,
Ca-V50 O 2.27 A, Ca-Y18 OP1 2.40 A, D36 OD1-Y18 OP1 2.90 A, Q49 OE1-Y18 OP1 3.23 A,
K51 NZ-Y18 P 6.65 A (Zhao et al. 2007 EMBO J; recomputed in Phase 1).

Reads data/verified_numbers.json; writes figures/fig2_mg_coordination.{png,pdf}.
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
CONDS = ["dsdna29_native_mg", "dsdna29_shuffled_mg"]
COL = {"dsdna29_native_mg": "#1F5F8B", "dsdna29_shuffled_mg": "#B04A32"}
LAB = {"dsdna29_native_mg": "native + Mg²⁺", "dsdna29_shuffled_mg": "shuffled + Mg²⁺"}
TOP_SEQ = "TATCATGACTGGCTGTTAACCAGTTCTTG"   # top 1..29 = tRNA 20..48; anticodon 15-17 = GTT


def mg(cond, fn):
    return np.array([fn(r) for r in ROWS if r["condition"] == cond], dtype=float)


def jit(n, seed):
    return np.random.default_rng(seed).uniform(-0.12, 0.12, n)


fig, axes = plt.subplots(2, 2, figsize=(13.0, 8.4))

# ---------------- A: Mg-protein coordination distances ----------------
ax = axes[0, 0]
groups = [
    ("D22\n(2OST D36)", lambda r: r["mg"]["d_D22"]["min"], 2.27),
    ("Q35\n(2OST Q49)", lambda r: r["mg"]["d_Q35"]["min"], 2.26),
    ("V36 O\n(2OST V50 O)", lambda r: r["mg"]["d_V36_O"]["min"], 2.27),
    ("K37\n(2OST K51)", lambda r: r["mg"]["d_K37"]["min"], None),
]
for gi, (gname, fn, ref) in enumerate(groups):
    for ci, cond in enumerate(CONDS):
        v = mg(cond, fn)
        x = gi + (ci - 0.5) * 0.30 + jit(len(v), 500 + gi * 7 + ci)
        ax.scatter(x, v, s=42, color=COL[cond], edgecolors="white", linewidths=0.8, zorder=4)
        ax.plot([gi + (ci - 0.5) * 0.30 - 0.11, gi + (ci - 0.5) * 0.30 + 0.11], [v.mean()] * 2,
                color=COL[cond], lw=2.4, zorder=5)
    if ref is not None:
        ax.plot([gi - 0.36, gi + 0.36], [ref, ref], color="#7A7A7A", ls=":", lw=1.1)
ax.text(3.42, 2.06, "dotted = 2OST Ca²⁺–ligand\n(D36 2.27 · Q49 2.26 · V50 2.27 Å)",
        fontsize=5.8, color="#666666", ha="right", va="bottom")
ax.axhline(2.6, color="#999999", lw=0.6)
ax.text(3.42, 2.64, "2.6 Å", fontsize=5.8, color="#777777", ha="right")
ax.set_xticks(range(len(groups)))
ax.set_xticklabels([g[0] for g in groups], fontsize=7.2)
ax.set_ylim(1.9, 5.3)
ax.set_ylabel("Mg²⁺ → protein heavy-atom distance (Å)", fontsize=8.2)
ax.set_title("A  Mg²⁺ first shell: D22 / Q35 / V36 O direct; K37 stays 4.5–4.7 Å away",
             loc="left", fontweight="bold", fontsize=9.2)
ax.grid(axis="y", alpha=0.16)
for s in ("top", "right"):
    ax.spines[s].set_visible(False)
ax.text(0.02, 0.955, "native + Mg²⁺ (n=5, blue)   ·   shuffled + Mg²⁺ (n=5, red)   ·   bar = mean",
        transform=ax.transAxes, fontsize=6.4, color="#333333", va="top")

# ---------------- B: Mg -> DNA phosphate ----------------
ax = axes[0, 1]
for ci, cond in enumerate(CONDS):
    v = mg(cond, lambda r: r["mg"]["d_DNA_phosphate"])
    x = ci + jit(len(v), 700 + ci)
    ax.scatter(x, v, s=52, color=COL[cond], edgecolors="white", linewidths=0.8, zorder=4)
    ax.plot([ci - 0.16, ci + 0.16], [v.mean()] * 2, color=COL[cond], lw=2.6, zorder=5)
    ax.text(ci, v.max() + 0.07, f"{v.min():.2f}–{v.max():.2f} Å", ha="center", va="bottom",
            fontsize=7.2, color="#222222")
ax.axhline(2.40, color="#7A7A7A", ls=":", lw=1.1)
ax.axhline(2.90, color="#B08A3C", ls="--", lw=0.9)
ax.axhline(3.23, color="#B08A3C", ls=":", lw=0.9)
ax.text(-0.45, 3.92, "lines: 2OST Ca–Y18 OP1 2.40 (dotted grey) · D36 OD1–OP1 2.90 (dashed) · Q49 OE1–OP1 3.23 (dotted gold)",
        fontsize=5.9, color="#555555", ha="left", va="top")
ax.set_xticks([0, 1])
ax.set_xticklabels(["native + Mg²⁺\nnearest D16 P (top 14 · tRNA 33)",
                    "shuffled + Mg²⁺\nnearest D8 P (top 22 · tRNA 41)"], fontsize=7.0)
ax.set_xlim(-0.5, 1.5)
ax.set_ylim(2.2, 4.0)
ax.set_ylabel("Mg²⁺ → nearest DNA phosphate (Å)", fontsize=8.2)
ax.set_title("B  Mg²⁺–nearest DNA phosphate, 5/5 in both, at different registers",
             loc="left", fontweight="bold", fontsize=9.2)
ax.grid(axis="y", alpha=0.16)
for s in ("top", "right"):
    ax.spines[s].set_visible(False)

# ---------------- C: bridge scatter ----------------
ax = axes[1, 0]
ax.add_patch(plt.Rectangle((1.95, 2.20), 0.65, 1.6, fc="#E8F1F6", ec="#9DB9C9", lw=0.7, zorder=0))
for cond in CONDS:
    xv = mg(cond, lambda r: r["mg"]["d_min_protein"])
    yv = mg(cond, lambda r: r["mg"]["d_DNA_phosphate"])
    ax.scatter(xv, yv, s=56, color=COL[cond], edgecolors="white", linewidths=0.9, zorder=4, label=LAB[cond])
ax.scatter([2.26], [2.40], s=110, marker="*", color="#C8A45C", edgecolors="#6B531E", linewidths=0.8, zorder=6)
ax.annotate("2OST Ca²⁺ site\n(D36/Q49/V50 · Y18 OP1)", xy=(2.27, 2.42), xytext=(2.34, 3.25),
            fontsize=6.6, color="#6B531E",
            arrowprops=dict(arrowstyle="->", color="#8A6A2C", lw=0.9))
ax.text(2.02, 3.76, "bridge region\nMg–protein ≤ 2.6 Å\nMg–phosphate ≤ 3.8 Å\n10/10 models",
        fontsize=6.5, color="#2C4360", va="top")
ax.set_xlim(1.95, 2.60)
ax.set_ylim(2.20, 3.80)
ax.set_xlabel("Mg²⁺ → nearest protein heavy atom (Å)", fontsize=8.2)
ax.set_ylabel("Mg²⁺ → nearest DNA phosphate (Å)", fontsize=8.2)
ax.set_title("C  Bridge criterion (≤2.6 Å protein, ≤3.8 Å phosphate) met in 10/10 Mg²⁺ models",
             loc="left", fontweight="bold", fontsize=9.2)
ax.grid(alpha=0.16)
for s in ("top", "right"):
    ax.spines[s].set_visible(False)
ax.legend(fontsize=7.0, frameon=False, loc="lower right")

# ---------------- D: DNA register schematic ----------------
ax = axes[1, 1]
n = 29
ax.set_xlim(0.3, n + 0.7)
ax.set_ylim(-1.75, 1.62)
for i, b in enumerate(TOP_SEQ, start=1):
    fc = "#F6E7C1" if 15 <= i <= 17 else ("#FFFFFF" if i not in (14, 22) else "#DCE9F1")
    ax.add_patch(plt.Rectangle((i - 0.42, 0.35), 0.84, 0.45, fc=fc, ec="#B9C3CF", lw=0.6, zorder=2))
    ax.text(i, 0.575, b, ha="center", va="center", fontsize=6.0, color="#1B2A41", zorder=3)
    ax.text(i, 0.20, str(i + 19), ha="center", va="center", fontsize=4.9, color="#6B7A8C")
ax.text(0.0, 0.575, "top", ha="right", va="center", fontsize=6.4, color="#333333")
ax.text(0.0, 0.20, "tRNA", ha="right", va="center", fontsize=5.6, color="#6B7A8C")
ax.text(14.2, 0.88, "anticodon 15–17\n(GTT = tRNA 34–36)", ha="right", va="bottom", fontsize=6.2,
        color="#8A6A2C", fontweight="bold")
ax.plot([17.5, 17.5], [-0.75, 1.32], color="#B03A2E", ls="--", lw=1.4, zorder=4)
ax.text(18.0, 1.58, "cut junction 17|18 = tRNA 36|37\n2OST Ca²⁺ site: Y18 OP1 phosphate",
        fontsize=6.2, color="#B03A2E", va="top", ha="left")
# native marker at top 14 (paired bottom 16)
ax.annotate("", xy=(14.5, 0.33), xytext=(14.5, -0.20),
            arrowprops=dict(arrowstyle="-|>", color=COL["dsdna29_native_mg"], lw=1.6))
ax.text(0.6, -0.30, "native · N(+Mg)\nD16 / C16 phosphate\n(top 14–15 step · tRNA 33/34)\n"
                     "triad 3.0–3.3 Å · Mg 3.1–3.6 Å\njunction 12.7–13.8 Å (Mg 14.3–14.8)",
        ha="left", va="top", fontsize=6.0, color=COL["dsdna29_native_mg"])
# shuffled marker at top 22 (paired bottom 8)
ax.annotate("", xy=(22.5, 0.33), xytext=(22.5, -0.20),
            arrowprops=dict(arrowstyle="-|>", color=COL["dsdna29_shuffled_mg"], lw=1.6))
ax.text(29.4, -0.30, "shuffled · S(+Mg)\nD8 / C8 phosphate\n(top 22–23 step · tRNA 41/42)\n"
                     "triad 3.4–3.9 Å · Mg 3.0–3.3 Å\njunction 14.7–16.2 Å (Mg 19.4–19.8)",
        ha="right", va="top", fontsize=6.0, color=COL["dsdna29_shuffled_mg"])
ax.set_xticks([])
ax.set_yticks([])
for s in ax.spines.values():
    s.set_visible(False)
ax.set_title("D  29 bp duplex register: where the catalytic pocket sits (top 1–29 = tRNA 20–48)",
             loc="left", fontweight="bold", fontsize=9.0)

fig.suptitle("AF3 #202 — Mg²⁺ coordination geometry in 10 models (native vs shuffled 29 bp dsDNA, + Mg²⁺; part of the 7-condition, 35-model set)",
             fontsize=9.8, fontweight="bold", y=0.985)
fig.text(0.5, 0.025,
         "2OST reference (Ca²⁺, chain A, PDB 2OST): Ca–D36 OD2 2.27 Å, Ca–Q49 OE1 2.26 Å, Ca–V50 O 2.27 Å, "
         "Ca–Y18 OP1 2.40 Å, D36 OD1–OP1 2.90 Å, Q49 OE1–OP1 3.23 Å, K51 NZ–P 6.65 Å.\n"
         "In both Mg²⁺ conditions AF3 Mg²⁺ sits ≤2.2 Å from D22/Q35/V36 O and ≤3.56 Å from a DNA phosphate, not at the modelled 36|37 junction. "
         "Phosphate-side threshold sensitivity (protein ≤2.6 Å fixed): ≤3.8 Å 10/10 · ≤3.5 Å 9/10 · ≤3.2 Å 6/10 · ≤3.0 Å 1/10.\n"
         "Source: data/verified_numbers.json (mg_geometry, ranges_means).",
         ha="center", va="center", fontsize=5.5, color="#555555", linespacing=1.3)
fig.tight_layout(rect=[0, 0.06, 1, 0.955])
out = os.path.join(FIG, "fig2_mg_coordination")
fig.savefig(out + ".png", dpi=300)
fig.savefig(out + ".pdf")
print("wrote", out + ".png / .pdf")
