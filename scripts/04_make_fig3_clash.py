#!/usr/bin/env python3
# 업데이트: 2026-12-28 23:15 KST
"""04_make_fig3_clash.py — Figure 3: AF3 has_clash = 0.0 versus sub-2.0 A heavy-atom overlaps.

Recomputed over all 35 models (protein-heavy-atom x nucleic-acid-heavy-atom distances).
Reads data/verified_numbers.json; writes figures/fig3_clash_mismatch.{png,pdf}.
"""
import os
import json
from collections import Counter, defaultdict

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
CLASH = D["clash_analysis"]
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
LABX = {
    "trna73_native": "tRNA73\n(RNA)",
    "pretrna536_native": "pre-tRNA536\n(RNA)",
    "dsdna29_native": "dsDNA29\nnative",
    "dsdna29_shuffled": "dsDNA29\nshuffled",
    "dsdna29_native_mg": "native\n+ Mg²⁺",
    "dsdna29_shuffled_mg": "shuffled\n+ Mg²⁺",
    "dsdna29_2ostref": "2OSTref\ndsDNA",
}

fig, axes = plt.subplots(2, 2, figsize=(13.0, 8.4))

# ---------------- A: per-model minimum distance ----------------
ax = axes[0, 0]
xpos = {c: i for i, c in enumerate(ORDER)}
for i, cond in enumerate(ORDER):
    rr = [r for r in ROWS if r["condition"] == cond]
    xs = i + np.linspace(-0.28, 0.28, 5)
    for x, r in zip(xs, rr):
        ax.scatter(x, r["min_atom_dist"], s=54, color=COL[cond], edgecolors="white", linewidths=0.8, zorder=4)
        tag = "×" if r["min_atom_dist"] < 2.0 else "○"
        ax.text(x, r["min_atom_dist"] * 1.06, tag, ha="center", va="bottom", fontsize=7.0,
                color="#B03A2E" if r["min_atom_dist"] < 2.0 else "#666666")
    ax.plot([i - 0.34, i + 0.34], [min(r["min_atom_dist"] for r in rr)] * 2, color=COL[cond], lw=1.0, ls="--")
ax.axhline(2.0, color="#B03A2E", ls="--", lw=1.2)
ax.text(6.45, 1.84, "2.0 Å", fontsize=6.6, color="#B03A2E", ha="right")
ax.axhline(1.5, color="#8A6A2C", ls=":", lw=1.2)
ax.text(6.45, 1.38, "1.5 Å", fontsize=6.6, color="#8A6A2C", ha="right")
ax.set_xticks(range(len(ORDER)))
ax.set_xticklabels([LAB[c] for c in ORDER], fontsize=7.2)
ax.set_yscale("log")
ax.set_ylim(0.45, 90)
ax.set_ylabel("minimum protein–NA heavy-atom distance (Å, log)", fontsize=8.2)
ax.set_title("A  Per-model minimum protein–NA distance (Å, log) — has_clash = 0.0 in 35/35 models",
             loc="left", fontweight="bold", fontsize=9.0)
ax.grid(axis="y", alpha=0.16)
for s in ("top", "right"):
    ax.spines[s].set_visible(False)
ax.text(0.015, 0.965, "29/35 models < 2.0 Å  ·  19/35 < 1.5 Å\nR m3–m4 detached (40.4–52.6 Å)\n× model min < 2.0 Å   ·   ○ model min ≥ 2.0 Å   ·   dashed = per-condition minimum",
        transform=ax.transAxes, fontsize=5.8, color="#333333", va="top", linespacing=1.35)

# ---------------- B: sub-2 A atom-pair counts per model ----------------
ax = axes[0, 1]
idx = 0
xall = []
for cond in ORDER:
    rr = [r for r in ROWS if r["condition"] == cond]
    for r in rr:
        lt15 = r["contacts_lt15"]
        mid = r["contacts_lt2"] - lt15
        ax.bar(idx, lt15, width=0.72, color=COL[cond], edgecolor="white", linewidth=0.6)
        ax.bar(idx, mid, bottom=lt15, width=0.72, color=COL[cond], alpha=0.45, edgecolor="white", linewidth=0.6)
        xall.append(idx)
        idx += 1
    idx += 1
ticks = []
tlabels = []
idx = 0
short_b = {"trna73_native": "tRNA73", "pretrna536_native": "pre-tRNA536", "dsdna29_native": "native",
           "dsdna29_shuffled": "shuffled", "dsdna29_native_mg": "native+Mg", "dsdna29_shuffled_mg": "shuffled+Mg",
           "dsdna29_2ostref": "2OSTref"}
for cond in ORDER:
    ticks.append(idx + 2)
    totals = sum(r["contacts_lt2"] for r in ROWS if r["condition"] == cond)
    tlabels.append(f"{short_b[cond]}\n({int(totals)})")
    idx += 6
ax.set_xticks(ticks)
ax.set_xticklabels(tlabels, fontsize=5.9)
ax.set_ylabel("sub-2.0 Å heavy-atom atom pairs per model", fontsize=8.2)
ax.set_title("B  Sub-2.0 Å atom pairs per model (dark < 1.5 Å; light 1.5–2.0 Å) — total 117",
             loc="left", fontweight="bold", fontsize=9.0)
ax.grid(axis="y", alpha=0.16)
for s in ("top", "right"):
    ax.spines[s].set_visible(False)

# ---------------- C: local-overlap summary ----------------
ax = axes[1, 0]
x = np.arange(len(ORDER))
has0 = [sum(1 for r in ROWS if r["condition"] == c and r["has_clash"] == 0.0) for c in ORDER]
under2 = [sum(1 for r in ROWS if r["condition"] == c and r["min_atom_dist"] < 2.0) for c in ORDER]
tot = [sum(r["contacts_lt2"] for r in ROWS if r["condition"] == c) for c in ORDER]
ax.bar(x - 0.19, has0, width=0.36, color="#C8A45C", edgecolor="#6B531E", linewidth=0.6, label="models with has_clash = 0.0 (out of 5)")
ax.bar(x + 0.19, under2, width=0.36, color="#B03A2E", edgecolor="white", linewidth=0.6, label="models with min heavy-atom distance < 2.0 Å (out of 5)")
for i in range(len(ORDER)):
    ax.text(x[i] - 0.19, has0[i] + 0.10, f"{has0[i]}/5", ha="center", fontsize=7.0, color="#6B531E")
    ax.text(x[i] + 0.19, under2[i] + 0.10, f"{under2[i]}/5", ha="center", fontsize=7.0, color="#B03A2E")
ax2 = ax.twinx()
ax2.plot(x, tot, color="#1B2A41", marker="o", lw=1.6, ms=5, label="total sub-2 Å pairs")
for i, v in enumerate(tot):
    ax2.text(x[i], v + 2.5, f"{v}", ha="center", fontsize=6.8, color="#1B2A41")
ax2.set_ylim(0, 95)
ax2.set_ylabel("total sub-2.0 Å atom pairs (line)", fontsize=8.0, color="#1B2A41")
ax.set_xticks(x)
ax.set_xticklabels([LABX[c] for c in ORDER], fontsize=5.9)
ax.set_ylim(0, 7.6)
ax.set_yticks([0, 1, 2, 3, 4, 5])
ax.set_ylabel("number of models (of 5)", fontsize=8.2)
ax.set_title("C  has_clash flag vs recomputed heavy-atom overlap, per condition",
             loc="left", fontweight="bold", fontsize=9.2)
ax.grid(axis="y", alpha=0.16)
h1, l1 = ax.get_legend_handles_labels()
h2, l2 = ax2.get_legend_handles_labels()
ax.legend(h1 + h2, l1 + l2, fontsize=5.9, frameon=False, loc="upper center", ncol=1,
          bbox_to_anchor=(0.5, 1.005))

# ---------------- D: which protein residues overlap ----------------
ax = axes[1, 1]
res_count = defaultdict(Counter)
atom_kind = Counter()
for r in ROWS:
    for p in r["sub2_pairs"]:
        key = f"{p['protein_aa']}{p['protein_res']}"
        res_count[key][r["condition"]] += 1
        # v1.2.0 fix: thymine C7 methyl is a nucleobase atom (9 pairs), NOT a sugar atom.
        if p["na_atom"] in ("P", "OP1", "OP2", "OP3"):
            atom_kind["phosphate (P/OP1/OP2/OP3)"] += 1
        elif "'" in p["na_atom"]:
            atom_kind["sugar (primed atoms)"] += 1
        else:
            atom_kind["nucleobase (incl. thymine C7 methyl)"] += 1
top_res = sorted(res_count, key=lambda k: sum(res_count[k].values()), reverse=True)[:11]
y = np.arange(len(top_res))
left = np.zeros(len(top_res))
for cond in ORDER:
    widths = np.array([res_count[k][cond] for k in top_res])
    ax.barh(y, widths, left=left, color=COL[cond], edgecolor="white", linewidth=0.5, height=0.72,
            label=LAB[cond])
    left += widths
for i, k in enumerate(top_res):
    ax.text(left[i] + 0.12, i, f"{int(left[i])}", va="center", fontsize=6.8, color="#222222")
ax.set_yticks(y)
ax.set_yticklabels(top_res, fontsize=7.0)
ax.invert_yaxis()
ax.set_xlabel("sub-2.0 Å atom pairs across 35 models (sum)", fontsize=8.2)
ax.set_title("D  Overlap-heavy protein residues (top 11)",
             loc="left", fontweight="bold", fontsize=9.0)
ax.grid(axis="x", alpha=0.16)
for s in ("top", "right"):
    ax.spines[s].set_visible(False)
ax.legend(fontsize=5.4, frameon=False, loc="lower right", ncol=2)
assert sum(atom_kind.values()) == 117, atom_kind
assert atom_kind["phosphate (P/OP1/OP2/OP3)"] == 81 and atom_kind["sugar (primed atoms)"] == 15 \
    and atom_kind["nucleobase (incl. thymine C7 methyl)"] == 21, atom_kind
ATOM_KIND_STR = f"pair atom classes (all {sum(atom_kind.values())}):  " + " · ".join(f"{k} {v}" for k, v in atom_kind.items())

fig.suptitle("AF3 #202 — has_clash = 0.0 in all 35 models versus sub-2.0 Å heavy-atom overlaps (recomputed from mmCIF coordinates)",
             fontsize=10.2, fontweight="bold", y=0.985)
fig.text(0.5, 0.032,
         "Overlap definition: any protein heavy atom within 2.0 Å of any nucleic-acid heavy atom (no hydrogens in the AF3 mmCIF). "
         "AF3 summary_confidences has_clash is 0.0 for all 35 models, so the flag does not capture these overlaps.\n"
         + ATOM_KIND_STR + "   ·   Source: data/verified_numbers.json (models[*].sub2_pairs, clash_analysis).",
         ha="center", va="center", fontsize=5.9, color="#555555", linespacing=1.35)
fig.tight_layout(rect=[0, 0.06, 1, 0.955])
out = os.path.join(FIG, "fig3_clash_mismatch")
fig.savefig(out + ".png", dpi=300)
fig.savefig(out + ".pdf")
print("wrote", out + ".png / .pdf")
print("atom kinds:", atom_kind)
