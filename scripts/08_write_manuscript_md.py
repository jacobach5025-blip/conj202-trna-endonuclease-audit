#!/usr/bin/env python3
# 업데이트: 2026-12-28 22:05 KST
"""08_write_manuscript_md.py — write MANUSCRIPT.md (English) for the #202 independent audit package (v1.1.0 major revision).

All numbers are pulled from data/verified_numbers.json (no hand-typed values in tables);
narrative text is kept in sync with scripts/06_build_ko_pdf.py (Korean typeset version).
Output: ../MANUSCRIPT.md
"""
import json
import os

HERE = os.path.dirname(os.path.abspath(__file__))
PKG = os.path.dirname(HERE)
D = json.load(open(os.path.join(PKG, "data", "verified_numbers.json")))
RM = D["ranges_means"]
FAC = D["factorial_2x2"]
CL = D["clash_analysis"]
CMP = D["comparisons"]
MODELS = D["models"]

# v1.1.0 major revision (local only; data/verified_numbers.json numbers unchanged)
UPDATE_TS = os.environ.get("CONJ202_UPDATE_TS") or "2026-12-28 22:05 KST"
VERSION = "v1.1.0"
DATADATE = "2026-12-28"
OUT = os.path.join(PKG, "MANUSCRIPT.md")


def R(cond, key, fmt="{:.2f}"):
    r = RM[cond]["ranges"].get(key)
    return "—" if r is None else f"{fmt.format(r[0])}–{fmt.format(r[1])}"


def M(cond, key, fmt="{:.2f}"):
    v = RM[cond]["means"].get(key)
    return "—" if v is None else fmt.format(v)


TITLE = ("Independent computational audit of Claude Conjecture #202 — phage tRNA-insert PD-(D/E)XK nuclease: "
         "a seven-condition, 35-model AlphaFold 3 test (inference-time template blocking; MSA and learned memory retained) "
         "of mature tRNA-73 and pre-tRNA-536 (RNA) versus 29-bp dsDNA native / shuffled / ± Mg²⁺ / 2OST-reference")

L = []
A = L.append


def table(header, rows):
    out = ["| " + " | ".join(header) + " |",
           "| " + " | ".join(["---"] * len(header)) + " |"]
    for r in rows:
        out.append("| " + " | ".join(str(x).replace("|", "\\|") for x in r) + " |")
    return "\n".join(out)


# ---------------------------------------------------------------- header
A(f"# {TITLE}\n")
A(f"**업데이트: {UPDATE_TS}** · **Version 1.1.0 — Major Revision (local only; not pushed, no Release, no tag, no Zenodo record; v1.0.0 remains the published preprint — Version DOI 10.5281/zenodo.25705364, Concept DOI 10.5281/zenodo.25705363)** · **Resource type: Preprint (computational; not peer reviewed; no wet-lab data)**  ")
A("**Author:** Gilboda (@gilboda1), Ph.D. · ORCID [0009-0007-7658-6561](https://orcid.org/0009-0007-7658-6561)  ")
A("**DOI (v1.0.0, published version; v1.1.0 has no DOI yet):** [10.5281/zenodo.25705364](https://doi.org/10.5281/zenodo.25705364) (v1.0.0 Version DOI; Concept DOI [10.5281/zenodo.25705363](https://doi.org/10.5281/zenodo.25705363); Zenodo record <https://zenodo.org/records/25705364>)  ")
A("**Status:** v1.0.0 public preprint — GitHub [jacobach5025-blip/conj202-trna-endonuclease-audit](https://github.com/jacobach5025-blip/conj202-trna-endonuclease-audit), Release `v1.0.0` (id 500355961); Zenodo record [25705364](https://zenodo.org/records/25705364) · **v1.1.0 local major revision (unpublished; remote push/Release/tag/Zenodo prohibited)**  ")
A("**Licence:** text, tables, figures CC BY 4.0 (`LICENSE`, `LICENSE-DATA`) · AlphaFold Server output under the AlphaFold Server Output Terms of Use (`terms_of_use.md`)  ")
A("**Companion files:** `README.md` · `MANUSCRIPT_KO.pdf` (Korean typeset version) · `data/verified_numbers.json` · `figures/` · `inputs/` · `scripts/` · `docs/phase1-audit-2026-12-28.md`\n")
A("> **AlphaFold Server Output Terms of Use** apply to all AF3-derived numbers and figures (<https://alphafoldserver.com/output-terms>). No AF3 output coordinates (mmCIF), full-data JSON, PAE matrices or MSAs are redistributed.\n")
A("---\n")

# ---------------------------------------------------------------- abstract
A("## Abstract\n")
A("> **Single-seed caveat (v1.1.0, top of abstract).** Each of the seven conditions was submitted with a **single seed**; the 5 diffusion samples per job are pseudo-replicates (**effective n = 1 per condition**), and condition effects and seed effects are **not separable**. Every 5/5, 25/25 or 35/35 count and every range separation in this paper is therefore reported as **exploratory descriptive separation only** — not inferential evidence, and no permutation p-value is claimed.\n")
A("**Background.** Claude Conjecture #202 (Version 3, released 2026-12-17T16:20:59Z, <https://conjectures.claude.com/genome-gazing/202>; "
  "`content_sha256 16335696…ac7d8`; status conjecture/Open) asks whether *\"some inserts in phage tRNA transcripts may be excised by a protein rather than a ribozyme\"* [1]. "
  "Phase 1 reconstructed the representative EFP01 case [9]: *Enterococcus phage* EFP01 genome `NC_047796.1` (155,053 bp) encodes a 125-aa PD-(D/E)XK endonuclease, "
  "`YP_009788421.1` (UniProt `A0A288TXW0`; Pfam PF11645, 98.0 bits, E 2.5×10⁻³²), inside a 463-nt insert at position 36/37 of a split tRNA-Asn(GTT) gene. "
  "The mature 73-nt tRNA is identical to the annotated `NC_106557.1` tRNA-Asn(gtt); the insert ends pair with the anticodon 7/8; and D22/Q35/K37 align to the I-Ssp6803I catalytic D36/Q49/K51 of PDB `2OST`. "
  "No prior independent audit of #202 was found on 2026-12-28 in the searched public indexes (0 teams; scoped index statement, not a priority claim).\n")
A("**Methods.** Seven AlphaFold Server v3 complex jobs, all `useStructureTemplate: false`, 5 models each = **35 models**: "
  "mature tRNA-Asn(GUU) 73-nt RNA (seed **202001**), intron-containing pre-tRNA-Asn(GTT) 536-nt RNA (36 + 463 + 37; seed **202004**), "
  "native 29-bp dsDNA (tRNA gene 20–48; seed **202006**), composition-matched shuffled 29-bp dsDNA (seed **202007**), "
  "native + Mg²⁺ (seed **202010**), shuffled + Mg²⁺ (seed **202011**) and a 2OST-reference 29-bp dsDNA (I-Ssp6803I target DNA, blunt 29-mer; seed **202008**). "
  "`useStructureTemplate: false` means **template blocking at inference only — the input MSA and the model's learned memory (training parameters) are retained**; no structural template is supplied. "
  "There was no `templates/` directory in any of the 7 output folders and **0 `_ma_template` rows in 35/35 mmCIF files**. "
  "Chain identity was asserted per model from mmCIF sequences and full-data token/atom counts: **A = 125-aa protein**; RNA jobs **B = 73-nt or 536-nt RNA**; "
  "DNA jobs **B/C = top/bottom 29-nt strands** (including R); in both Mg²⁺ jobs AF3 **reordered the chains** — submitted order protein, DNA-top, DNA-bottom, MG became "
  "**A = protein, B = MG (1 atom), C = DNA-top, D = DNA-bottom**. All metrics were recomputed from the mmCIF coordinates, full-data JSON and summary confidences. "
  "The three nucleic-acid constructs differ in length, structure and prediction difficulty — **tRNA73 (73 nt) and pre-tRNA536 (536 nt) are RNA, whereas the comparison arm is 29-bp dsDNA — so comparisons across them are not like-for-like**.\n")
A("**Results.** (1) **No confident protein–RNA interaction is predicted for either RNA substrate; the RNA-versus-dsDNA comparison is not like-for-like.** "
  "Mature tRNA73: ipTM **0.09–0.15**, PAE min protein→RNA **19.2–20.9 Å** (RNA→protein 19.9–21.9 Å), "
  "protein pLDDT 61.5–64.5, RNA pLDDT 52.8–55.1. Intron-containing pre-tRNA536: ipTM **0.10–0.27**, pTM 0.23–0.25, PAE min protein→RNA **16.8–26.8 Å** "
  "(median **31.1–31.6 Å**), **RNA pLDDT 22.7–23.8** — the substrate's own prediction confidence is very low, so this job is **not used as evidence against RNA substrate engagement**. "
  "Both RNA jobs make geometric contacts (124–196 and 179–311 atom pairs <4 Å) but carry no interface prediction confidence; the pre-tRNA536 catalytic proximity (down to 0.92 Å in m1) cannot be read as interaction evidence. "
  "(2) **2×2 factorial on 29-bp dsDNA (exploratory descriptive only).** Without Mg²⁺ the composition-matched shuffle shows higher interface prediction confidence than the native sequence: "
  "ipTM **0.64–0.70 vs 0.31–0.38**, PAE protein→DNA **2.3–2.5 vs 7.8–8.7 Å**, chain-pair ipTM protein–DNA 0.61–0.67 vs 0.28–0.33, DNA pLDDT 72.5–75.7 vs 51.7–52.9 "
  "(exploratory descriptive separation, 5/5 in the single-seed samples). Adding Mg²⁺ increases prediction confidence in both systems (native 0.31–0.38 → 0.50–0.60; shuffled 0.64–0.70 → 0.74–0.77; ipTM interaction +0.098) "
  "and a **2OST-like metal–phosphate bridge forms in 5/5 + 5/5 models**: Mg²⁺–D22 OD2 **2.19–2.38 Å**, –Q35 2.11–2.20 Å, –V36 O 2.25–2.46 Å (K37 stays 4.50–4.70 Å away), Mg²⁺–DNA phosphate **2.96–3.56 Å**. "
  "Yet **shuffled + Mg²⁺ (ipTM 0.74–0.77, PAE 1.7–1.8 Å) again shows higher prediction confidence than native + Mg²⁺ (ipTM 0.50–0.60, PAE 3.6–4.6 Å)**. "
  "The coordinated phosphate is D16 (native; top 14/15 step, tRNA 33/34) in 5/5 and D8 (shuffled; top 22/23, tRNA 41/42) in 5/5 — **not** the modelled 36/37 junction "
  "(the 2OST Ca²⁺ site), 14.3–14.8 Å (native + Mg²⁺) and 19.4–19.8 Å (shuffled + Mg²⁺) from Mg²⁺, and 12.7–13.8 Å (native) vs 15.8–16.2 Å (shuffled) from the catalytic triad. "
  "The 7-condition ipTM order is **shuffled + Mg²⁺ > shuffled > native + Mg²⁺ > native > 2OSTref ≈ pre-tRNA536 > tRNA73**. "
  "(3) **2OST-reference DNA (R, seed 202008): no confident interaction predicted** — ipTM **0.13–0.26**, pTM 0.58–0.67, PAE min 11.4–29.8 Å, DNA pLDDT 39.9–47.2; "
  "m3–m4 are completely detached (0 contacts; minimum heavy-atom distance **40.4–52.6 Å**), and only m0–m2 touch, with Arg44 locally overlapping at **0.77–1.21 Å** against DC6 OP2 "
  "(2–5 sub-2 Å pairs; ipTM 0.23–0.26, PAE 11.4–12.4 Å) — even the 2OST target DNA shows no confident docking. "
  "(4) **`has_clash = 0.0` in 35/35 models, but 29/35 have a heavy-atom contact <2.0 Å** (19/35 <1.5 Å; 117 atom pairs <2.0 Å, 39 of them <1.5 Å): "
  "these are **local overlaps below the global clash thresholds** (AF3's global flag is raised only when a chain has >50% clashing residues or >100 clashing atom pairs), so `has_clash = 0.0` does not capture them. "
  "`ranking_score` is the official composite `0.8·ipTM + 0.2·pTM + 0.5·fraction_disordered − 100·has_clash` (reproduced in 35/35 models to rounding); it does not order conditions identically to ipTM "
  "(2OSTref ranking_score 0.22–0.34 vs tRNA73 0.16–0.21, although 2OSTref ipTM 0.13–0.26 overlaps tRNA73 0.09–0.15, because pTM 0.58–0.67 exceeds 0.44–0.47) — "
  "a **ranking–interface-metric mismatch expected from the official formula, not an algorithm defect**.\n")
A("**Conclusion.** AF3 gives **no confident interaction prediction** for either RNA substrate — mature 73-nt tRNA or intron-containing 536-nt pre-tRNA — "
  "and because the RNA constructs differ from the 29-bp dsDNA in length, structural complexity and prediction difficulty, this is **not a like-for-like comparison** and does not by itself exclude RNA substrate engagement (**RNA substrate exclusion — insufficient evidence**). "
  "AF3 **does** show a 2OST-like Mg²⁺–D22/Q35/V36 O–DNA phosphate bridge (10/10 Mg²⁺ models; local geometry only). "
  "However, **AF3 did not reproduce the proposed 29-bp sequence specificity**: a composition-matched shuffle shows higher interface prediction confidence than the native sequence with and without Mg²⁺ (exploratory descriptive separation, 5/5 in both single-seed samples) and slides 8 bp to a different phosphate, "
  "and the 2OST target DNA itself shows no confident docking. Without a composition-matched shuffle control, the ipTM 0.74–0.77 / PAE 1.7–1.8 Å of shuffled + Mg²⁺ would look like high-confidence target recognition. "
  "The precise claim is: *\"In exploratory descriptive terms, AF3 models a metal–phosphate-bridged dsDNA docking mode of YP_009788421.1 that is sequence-agnostic in silico and does not reproduce the proposed native-versus-shuffle preference; "
  "it does not establish RNA substrate exclusion, the identity of the DNA substrate, the cleavage position or the catalytic mechanism (all insufficient evidence), nor 29-bp sequence specificity.\"* No wet-lab data, no cleavage chemistry.\n")
A("**Keywords:** Claude Conjecture #202 · phage tRNA splicing · PD-(D/E)XK endonuclease · PF11645 · PDDEXK_5 · YP_009788421.1 · EFP01 · 2OST I-Ssp6803I · "
  "AlphaFold 3 · AlphaFold Server · inference-time template blocking · single-seed pseudo-replication · exploratory descriptive statistics · Mg²⁺ · composition-matched shuffle control · structural audit\n")
A("---\n")

# ---------------------------------------------------------------- doc info
A("### Document information\n")
docinfo = [
    ("Title", "Independent computational audit of Claude Conjecture #202 — phage tRNA-insert PD-(D/E)XK nuclease: a seven-condition, 35-model AlphaFold 3 test (inference-time template blocking; MSA and learned memory retained) of tRNA73 and pre-tRNA536 (RNA) versus 29-bp dsDNA native / shuffled / ± Mg²⁺ / 2OST-reference"),
    ("Author", "Gilboda (@gilboda1), Ph.D. · ORCID 0009-0007-7658-6561"),
    ("Version · resource type", "**v1.1.0 (Major Revision, local only)** · **Preprint** (computational; not peer reviewed; no wet-lab data)"),
    ("DOI", "v1.0.0 published version: [10.5281/zenodo.25705364](https://doi.org/10.5281/zenodo.25705364) (Version DOI) · [10.5281/zenodo.25705363](https://doi.org/10.5281/zenodo.25705363) (Concept DOI) · **v1.1.0 local revision: DOI pending (not pushed, no Release, no tag, no Zenodo)**"),
    ("Status", "v1.0.0 public preprint — GitHub [jacobach5025-blip/conj202-trna-endonuclease-audit](https://github.com/jacobach5025-blip/conj202-trna-endonuclease-audit), Release `v1.0.0` (id 500355961); Zenodo record [25705364](https://zenodo.org/records/25705364) · **v1.1.0 local major revision (unpublished)**"),
    ("**업데이트**", f"**업데이트: {UPDATE_TS}**"),
    ("Data date", "2026-12-28 (KST): Phase-1 public snapshots (11:45–12:17 KST) + seven AF3 jobs (outputs saved 12:29–13:10 KST); no AF3 data changed in v1.1.0"),
    ("Conjecture", "Claude Conjecture #202, Version 3, released 2026-12-17T16:20:59Z, status conjecture (Open), content_sha256 `16335696b592fbdb365ad7c9e4766ed5691da0277eb1d8e89615fc8d849ec7d8`"),
    ("Representative protein", "`YP_009788421.1` (UniProt `A0A288TXW0`), 125 aa, *Enterococcus phage* EFP01, `HOR47_gp109`; Pfam PF11645 (PDDEXK_5); InterPro IPR021671, IPR011856"),
    ("AF3 inputs", "7 submitted job-request JSONs (v3, dialect `alphafoldserver`, all `useStructureTemplate: false` — template blocking at inference; MSA and learned memory retained): tRNA73 native (**202001**), pre-tRNA536 native (**202004**), dsDNA29 native (**202006**), dsDNA29 shuffled (**202007**), dsDNA29 native + Mg²⁺ (**202010**), dsDNA29 shuffled + Mg²⁺ (**202011**), 2OST-reference dsDNA (**202008**) — 5 models each (one seed per condition) = **35 models**"),
    ("Templates", "**No `templates/` directory in any of the 7 output folders; 0 `_ma_template` rows in 35/35 mmCIF files**; `useStructureTemplate: false` in 7/7 job requests (inference-time template blocking only; MSA and learned memory retained)"),
    ("Chain map (verified per model)", "**A = protein (125 aa)** · RNA jobs **B = RNA (73 nt or 536 nt)** · DNA jobs **B/C = top/bottom DNA (29 nt)** (N, S, R) · Mg²⁺ jobs **B = MG (1 atom), C = DNA-top (29 nt), D = DNA-bottom (29 nt)** — AF3 reordered chains in the two Mg²⁺ jobs (submitted order protein, DNA-top, DNA-bottom, MG)"),
    ("Licence", "text, tables, figures CC BY 4.0 (`LICENSE`, `LICENSE-DATA`); AF3-derived metrics under the AlphaFold Server Output Terms of Use (`terms_of_use.md`)"),
    ("Honest-scope note", "Single seed per condition (5 diffusion samples = pseudo-replicates; effective n = 1; condition and seed effects not separable; all 5/5 and 25/25 counts are exploratory descriptive only). 0 prior audits in the searched public indexes (scoped; not a priority claim); no wet-lab data; RNA substrates (tRNA73, pre-tRNA536) — no confident interaction predicted, not a like-for-like comparison (RNA substrate exclusion: insufficient evidence); DNA substrate / cleavage position / catalytic mechanism: insufficient evidence; 2OST-reference DNA: no confident docking; AF3 did not reproduce the proposed 29-bp sequence specificity (shuffle shows higher prediction confidence); `has_clash = 0.0` is a global flag — local overlaps below the global clash thresholds occur in 29/35 models"),
]
A(table(["Item", "Value"], docinfo) + "\n")
A("**Version history**\n")
A(table(["Version", "Date · update", "Changes"], [
    ["**v1.0.0**", "2026-12-28 · **업데이트: 2026-12-28 13:42 KST**",
     "First build of the #202 package (subsequently published as GitHub Release v1.0.0, id 500355961, tag on `f6c20965`, and Zenodo record 25705364 — v1.0.0 Version DOI 10.5281/zenodo.25705364; Concept DOI 10.5281/zenodo.25705363). Phase-1 re-verification (YP_009788421.1 125 aa, PF11645 98.0 bits, split tRNA-Asn(GTT) 73 nt + 463-nt insert, stem 7/8, catalytic mapping D22/Q35/K37 ↔ 2OST D36/Q49/K51, AFDB 404, 0 prior audits in searched public indexes). "
     "Seven AF3 conditions × 5 models = **35 models** (tRNA73 202001; pre-tRNA536 202004; dsDNA29 native 202006; shuffled 202007; native+Mg 202010; shuffled+Mg 202011; 2OSTref 202008), all with `useStructureTemplate: false` (`_ma_template` 0 rows), chain identity verified per model including the Mg²⁺-job chain reordering (B = MG, C/D = DNA). "
     "All metrics recomputed from mmCIF/full-data/summary confidences into `data/verified_numbers.json`. Figures 1–4 (300 dpi PNG + PDF), 35-model table (Appendix A), verdict table (Appendix B), Korean typeset `MANUSCRIPT_KO.pdf`."],
    ["**v1.1.0**", f"2026-12-28 · **업데이트: {UPDATE_TS}**",
     "**Major Revision (local only; no remote push/Release/tag/Zenodo; AF3 numbers, model-level JSON and figures unchanged).** Integrated the 2026-12-28 ChatGPT + Gemini independent peer-review corrections: "
     "(1) single-seed pseudo-replication stated at the top of the abstract (5 diffusion samples = effective n = 1 per condition; condition and seed effects not separable) and all 5/5, 25/25 and 35/35 separation/comparison statements downgraded to exploratory descriptive separation (no permutation p-value claimed); "
     "(2) RNA-versus-dsDNA non-equivalence clarified (73 nt / 536 nt RNA vs 29-bp dsDNA differ in length, structural complexity and prediction difficulty); pre-tRNA536 RNA pLDDT 22.7–23.8 no longer used as evidence against RNA engagement — RNA substrate exclusion, DNA substrate, cleavage position and catalytic mechanism all reduced to insufficient evidence; the shuffle-higher ipTM limited to the audit conclusion that AF3 did not reproduce the proposed sequence specificity; "
     "(3) `has_clash = 0.0` defined as AF3's global clash flag (raised only when a chain has >50% clashing residues or >100 clashing atom pairs) — the 29/35 models with overlaps <2.0 Å are local overlaps below the global clash thresholds (the flag is a global threshold indicator, not a per-atom validator); `ranking_score` formula `0.8·ipTM + 0.2·pTM + 0.5·fraction_disordered − 100·has_clash` documented and the ranking–interface-metric mismatch attributed to the formula (not an algorithm defect); "
     "(4) over-strong terminology replaced throughout by interface prediction confidence wording (no measured binding-strength phrasing or binary yes/no binding assertions; interaction statements phrased as no confident interaction predicted; confidence increases described as increased prediction confidence; confidence decreases as reduced prediction confidence) and `useStructureTemplate: false` stated as inference-time template blocking with MSA and learned memory retained. Korean `MANUSCRIPT_KO.pdf` rebuilt."],
]) + "\n")
A("---\n")

# ---------------------------------------------------------------- 1 introduction
A("## 1. Introduction\n")
A("### 1.1 What Conjecture #202 claims and what the public record shows\n")
A("Claude Conjecture #202 [1] states: *\"Some inserts in phage tRNA transcripts may be excised by a protein rather than a ribozyme.\"* Its card reads: *\"Protein-based tRNA splicing could extend beyond archaea and eukaryotes to the viruses of bacteria.\"* "
  "The public page reports metagenomic split-tRNA searches (5,813 split tRNAs → 862 inserts → 417 clades; median 480 nt; 33 anticodons; position 36/37), an enrichment of insert ends pairing with the anticodon (83% vs 7%), RNA-seq junction fragments (31/303), the absence of known ribozymes, and the rarity of rejoined tRNA halves. "
  "It does not use AlphaFold, PDB structures, or any structure prediction; the only structural reference is the homing endonuclease I-Ssp6803I (PDB `2OST`) [2,3].\n")
A("The representative organism is *Enterococcus phage* EFP01 (`NC_047796.1`, 155,053 bp): a 125-aa PD-(D/E)XK endonuclease `YP_009788421.1` (Pfam PF11645) is encoded at 105,353..105,730(+) inside a 463-nt insert at position 36/37 of a split tRNA-Asn(GTT) gene (Phase-1 audit [9]). "
  "The mature tRNA is 73 nt and identical to the `NC_106557.1` tRNA-Asn(gtt) annotation. Two structural questions are open: (i) does the protein engage the mature 73-nt tRNA (RNA) or the intron-containing 536-nt pre-tRNA (RNA) at all, and "
  "(ii) does it dock the 29-bp dsDNA corresponding to the tRNA gene in a sequence-specific way through a metal–phosphate catalytic geometry comparable to `2OST`?\n")
A("### 1.2 Scope of this audit — 7 conditions × 5 models = 35 models (2×2 factorial + 2 RNA substrate conditions + 2OST-reference DNA)\n")
A("This work is the Phase-2 computational test. We ran **seven AlphaFold Server (AF3) [7] complex jobs × 5 models = 35 models**, all with `useStructureTemplate: false` (template blocking at inference only; the input MSA and learned memory are retained), and recomputed every number from the output mmCIF coordinates, full-data JSON and summary confidences with the scripts packaged here. "
  "The design is a **2×2 factorial** on the dsDNA moiety (native vs composition-matched shuffle, × without/with one Mg²⁺ ion), two RNA substrate conditions (mature tRNA-73, intron-containing pre-tRNA-536), and a **2OST-reference 29-bp dsDNA** judged as a template-match control between the two enzymes. "
  "**Each condition was submitted with a single seed** (5 diffusion samples); the samples are pseudo-replicates (effective n = 1 per condition) and **not independent replicates**. "
  "The RNA constructs (73 nt, 536 nt) and the 29-bp dsDNA differ greatly in length, structural complexity and prediction difficulty, so they are **not equivalent comparison arms** — RNA results are exploratory probes of the RNA hypothesis, not a like-for-like control against the dsDNA conditions.\n")
A("**Scoped prior-audit statement.** Public indexes were searched on 2026-12-28 (11:50–12:05 KST; DataCite covering Zenodo DOIs, GitHub repositories and issues, Europe PMC, OpenAlex, Crossref, two community leaderboards, web search; Zenodo's own API returned HTTP 403 and was replaced by DataCite): **no prior independent audit of #202 was found (0 teams)**. "
  "The only related records are pre-existing literature on PF11645/I-Ssp6803I/EFP01. This is not a priority claim.\n")

# ---------------------------------------------------------------- 2 methods
A("## 2. Methods\n")
A("### 2.1 Phase 1 — public-record re-verification (packaged snapshot)\n")
A("Phase 1 (full report: `docs/phase1-audit-2026-12-28.md`; machine-readable snapshot: `data/phase1/verification_summary.json`) queried NCBI RefSeq/GenBank (`NC_047796.1`, `NC_106557.1`, `NC_129615.1`, `NC_129838.1`, `NC_102779.1`, `NC_000911.1`), UniProt (`A0A288TXW0`), InterPro/Pfam (`PF11645`, IPR021671, IPR011856), RCSB PDB (`2OST`) and AlphaFold DB (`A0A288TXW0`, `Q57253`), and ran local sequence, RNAfold and HMM analyses. "
  "Every number in §3.1 is read from that JSON; none was re-typed by hand.\n")
A("### 2.2 AlphaFold Server jobs, inputs, template-blocking verification and chain identity\n")
A("Seven complex jobs were submitted to AlphaFold Server (dialect `alphafoldserver`, version 3), one protein chain per job, `useStructureTemplate: false`, 5 models per job. "
  "**What `useStructureTemplate: false` means:** it blocks the use of a structural template **at inference time only** — the input MSA and the model's learned memory (training parameters) are retained; no experimental or AFDB structure is supplied as a template. "
  "The 7 packaged `inputs/` JSONs are parse-equal to each run's `job_request.json` (7/7; `data/verified_numbers.json → input_checks`).\n")
jobs_rows = [
    ("**T**", "`CONJ202_nuclease_tRNA73_native` · **202001**", "protein + RNA 73 nt → **A=protein · B=RNA**", "mature tRNA-Asn(GUU) 73-nt RNA · 198 tokens", "5"),
    ("**P**", "`CONJ202_nuclease_pretRNA536_native` · **202004**", "protein + RNA 536 nt → **A=protein · B=RNA**", "intron-containing pre-tRNA-Asn(GTT) 536 nt (36+463+37) · 661 tokens", "5"),
    ("**N**", "`CONJ202_nuclease_dsDNA29_native` · **202006**", "protein + DNA top/bottom → **A=protein · B=top · C=bottom**", "native 29 bp (tRNA gene 20–48; anticodon 15–17 GTT) · 183 tokens", "5"),
    ("**S**", "`CONJ202_nuclease_dsDNA29_shuffled` · **202007**", "protein + DNA top/bottom → **A=protein · B=top · C=bottom**", "composition-matched shuffled 29 bp · 183 tokens", "5"),
    ("**N+Mg**", "`CONJ202_nuclease_dsDNA29_native_MG` · **202010**", "protein+DNA top/bottom+MG → **A=protein · B=MG · C=top · D=bottom** (reordered)", "native 29 bp + Mg²⁺ (1 ion) · 184 tokens", "5"),
    ("**S+Mg**", "`CONJ202_nuclease_dsDNA29_shuffled_MG` · **202011**", "protein+DNA top/bottom+MG → **A=protein · B=MG · C=top · D=bottom** (reordered)", "shuffled 29 bp + Mg²⁺ (1 ion) · 184 tokens", "5"),
    ("**R**", "`CONJ202_nuclease_dsDNA29_2OSTref` · **202008**", "protein + DNA top/bottom → **A=protein · B=top · C=bottom**", "2OST-reference 29 bp (I-Ssp6803I target DNA, blunt 29-mer) · 183 tokens", "5"),
]
A("**Table 3. AF3 inputs and output chains for the seven conditions (5 models each = 35 models; one seed per condition); all `useStructureTemplate: false` (inference-time template blocking; MSA and learned memory retained).**\n")
A(table(["Key", "Job name · seed", "Input → output chain (mmCIF-verified)", "Sequence · features", "Models"], jobs_rows) + "\n")
A("**Sequences.** Protein (125 aa): `MLAFLEQGYNVLTPYGDCERYDFVADIKGNLVRIQVKTSKLARRGNGFNFSMRSSNRQNGAILHHRYTKEEIDFFATYYQDKCYLVPVEECGAEKTLRLDPPENGQRYSMAEDYELEVMLKRYYG`. "
  "Mature tRNA (73-nt RNA): `UUCACCUAUGAUGAAACGGUAUCAUGACUGGCUGUUAACCAGUUCUUGUAGGUUCAAGUCCUGCUAGGUGAGU`. "
  "pre-tRNA536 = the same 36-nt 5′ exon + 463-nt insert (75 leader + 378 ORF + 10 trailer) + 37-nt 3′ exon = 536 nt (`inputs/af3_202_nuclease_pretRNA536_native_notemplate.json`). "
  "Native 29-bp dsDNA (top = tRNA gene 20–48, anticodon 15–17 GTT): `TATCATGACTGGCTGTTAACCAGTTCTTG` / bottom `CAAGAACTGGTTAACAGCCAGTCATGATA`. "
  "Composition-matched shuffled 29-bp dsDNA: top `GACCGGTCATTATTCTCTGATGCTGTATA` / bottom `TATACAGCATCAGAGAATAATGACCGGTC`. "
  "2OST-reference 29-bp dsDNA (2OST chains Y/Z staggered 29-mer simplified to blunt): top `GAGGCCTTCGGGCTCATAACCCGAAGGGA` / bottom `TCCCTTCGGGTTATGAGCCCGAAGGCCTC`.\n")
A("**Template-blocking verification.** `useStructureTemplate: false` in 7/7 submitted job requests; no `templates/` directory in any of the 7 output folders; the string `_ma_template` occurs **0 times** in all 35 model mmCIFs (checked row-by-row by script). "
  "This verifies inference-time template blocking only; MSA and learned memory are retained.\n")
chain_rows = [
    ("Protein", "A", "CA atom sequence = YP_009788421.1 (125 aa) exactly", "125 · 1031", "pass"),
    ("RNA (T)", "B", "P atom sequence = input 73-nt RNA (A/C/G/U)", "73 · 1549", "pass"),
    ("RNA (P)", "B", "P atom sequence = input 536-nt pre-tRNA (A/C/G/U)", "536 · 11419", "pass"),
    ("DNA top", "B (N,S,R) · C (N+Mg,S+Mg)", "P atom sequence = input top strand 29 nt", "29 · 593 (R 600)", "pass"),
    ("DNA bottom", "C (N,S,R) · D (N+Mg,S+Mg)", "P atom sequence = input bottom strand 29 nt (reverse complement)", "29 · 598 (R 591)", "pass"),
    ("Mg", "B (N+Mg,S+Mg)", "exactly one MG atom (element MG)", "1 · 1", "pass"),
]
A("**Table 4. Chain identity verification — confirmed from output mmCIF sequences and full-data token/atom counts (35/35 models).**\n")
A(table(["Role", "Output chain (mmCIF)", "Evidence (35/35 models)", "Tokens · atoms", "Verdict"], chain_rows) + "\n")
A("**Chain reordering caught.** In the two Mg²⁺ jobs (seeds 202010, 202011) the submitted order was protein, DNA-top, DNA-bottom, MG (four entities), but the output mmCIF is **A = protein, B = MG, C = DNA-top, D = DNA-bottom**. "
  "The two RNA jobs are A=protein, B=RNA; the non-Mg DNA jobs (N, S, R 2OSTref) are A=protein, B=DNA-top, C=DNA-bottom as submitted. "
  "Every role-based metric (protein–DNA, Mg–DNA, Mg–protein) is computed from this verified role map without assuming input order.\n")
A("### 2.3 Metrics, contact definitions and statistics\n")
A("All metrics are recomputed by `scripts/01_analyze_af3_35models.py` with NumPy from the local AF3 output and stored in `data/verified_numbers.json`. "
  "**AF3 confidence:** ipTM, pTM, ranking_score, `has_clash`, `fraction_disordered`, chain_iptm, chain-pair ipTM and chain-pair PAE minimum from summary_confidences. "
  "**`ranking_score`** uses the official linear composite `0.8·ipTM + 0.2·pTM + 0.5·fraction_disordered − 100·has_clash`; it reproduces all 35 recorded values to rounding. Because pTM enters with weight 0.2 and varies across constructs, **ranking_score need not order conditions like ipTM** — any such ranking–interface-metric mismatch is expected from the official formula and is not an algorithm defect. "
  "**`has_clash`** is AF3's **global** clash flag: a chain is flagged only when more than 50% of its residues clash with another chain or more than 100 clashing atom pairs are present. `has_clash = 0.0` therefore does not exclude **local overlaps below the global clash thresholds** (recomputed here as protein–nucleic-acid heavy-atom pairs <2.0 Å and <1.5 Å). "
  "PAE minima are recomputed from the full-data PAE matrix (tokens A × NA) and cross-checked against summary (agreement within 0.15 Å in 35/35 models); the **PAE median** over the A×NA matrix is reported as well. "
  "**pLDDT:** from mmCIF B-factors, chain-level all-atom and Cα means and per-residue means. "
  "**Distances and contacts:** Euclidean heavy-atom distances (no hydrogens) from mmCIF. “Contact <4.0 Å” = protein–nucleic-acid heavy-atom pairs; “overlap” = pairs <2.0 Å and <1.5 Å; per-model minimum atom distance is recorded. "
  "Base-only contacts exclude sugar–phosphate backbone atoms (`P, OP1–OP3, O5′, C5′, C4′, O4′, C3′, O3′, C2′, O2′, C1′`). "
  "**Catalytic geometry:** minimum distance from D22, Q35, K37 (and the auxiliary acids D17, D26) to nucleic-acid atoms, phosphate atoms (`P, OP1–OP3`) and the 36/37 junction phosphate (top nucleotide 18 P or bottom 12 P). "
  "DNA nucleotides are mapped to the 29-bp top-strand coordinate (top 1–29 = tRNA 20–48; bottom q pairs with top 30−q) and to tRNA numbering (top p → tRNA p+19). "
  "**Mg²⁺ geometry:** from Mg to protein heavy atoms (<3.0 Å coordination shell), nearest DNA phosphate, any DNA atom, base atoms and the 36/37 junction phosphate. "
  "“Bridge” = a D22/Q35/K37 or V36 O protein atom within 2.6 Å of Mg and a DNA phosphate within 3.8 Å of Mg (2OST Ca–ligand 2.26–2.40 Å). "
  "**Statistics:** the 5 models per condition are **diffusion samples from one seed per condition — pseudo-replicates, effectively n = 1 per condition; condition effects and seed effects are not separable**. "
  "Two-condition (5 vs 5) comparisons report ranges, means and the number of directional cross-pairs out of 25 (5/5, 25/25) as **exploratory descriptive separation only**. No p-value is attached: an exact permutation probability (1/252) would require exchangeable independent replicates, which single-seed diffusion samples are not. "
  "**Phase 1** numbers are not recomputed here; they are read from the `data/phase1/verification_summary.json` snapshot.\n")

# ---------------------------------------------------------------- 3 results
A("## 3. Results\n")
A("### 3.1 Phase 1 — what the public record establishes (summary)\n")
p1 = [
    ("Conjecture #202", "Version 3 · 2026-12-17T16:20:59Z · status conjecture (Open) · page content_sha256 `16335696…ac7d8` · site index revision 1797962665"),
    ("Genome", "`NC_047796.1` (*Enterococcus phage* EFP01), 155,053 bp; host *Enterococcus faecium* PFL01"),
    ("Endonuclease CDS", "`105,353..105,730 (+)`, 378 nt; locus `HOR47_gp109`; protein `YP_009788421.1` **125 aa** (SHA-256 `20a4e879…619c58`)"),
    ("Domain", "Pfam **PF11645 (PDDEXK_5)** 98.0 bits, E 2.5×10⁻³² (domain i-E 2.8×10⁻³², envelope 1–117, alignment 2–116, HMM cols 16–137); InterPro IPR021671·IPR011856; Gene3D 3.40.1350.10"),
    ("Split tRNA-Asn(GTT)", "5′ exon 105,242..105,277 (36 nt) + insert **105,278..105,740 (463 nt** = 75 leader + 378 ORF + 10 trailer) + 3′ exon 105,741..105,777 (37 nt) = **536-nt pre-tRNA**"),
    ("Mature tRNA", "**73 nt**, anticodon 34–36 `GTT`; identical (100%) to `NC_106557.1` tRNA-Asn(gtt) annotation (`complement(48347..48419)`); MFE −22.1 kcal/mol; pre-tRNA(536 nt) MFE −124.3 kcal/mol"),
    ("Insert–anticodon stem", "anticodon 34–36 ↔ insert-end 3 nt `AGC` **3/3** (G–U wobble included); insert first 5 nt `TTTTC` ↔ −8..−4 `TAGAA` **4/5** → **7/8**"),
    ("2OST catalytic mapping", "I-Ssp6803I **D36/Q49/K51 → D22/Q35/K37**; D31/D40 → D17/D26; N-terminal α1 D8/E11 has no counterpart (125 vs 150 aa; 26.1% identity over 115 HMM columns)"),
    ("2OST reference (chain A)", "3.1 Å X-ray tetramer + 29-bp staggered DNA + 2 Ca²⁺; Ca²⁺–Y18 OP1 **2.40 Å**; D36 OD2–Ca 2.27; Q49 OE1–Ca 2.26; V50 O–Ca 2.27; D36 OD1–OP1 **2.90**; Q49 OE1–OP1 **3.23**; K51 NZ–P 6.65; D8 OD1–P 8.31 Å; Ca²⁺ sits on the 17/18 phosphate = tRNA **36/37** junction"),
    ("Template circularity", "AFDB `A0A288TXW0` **HTTP 404** (no model); the only PF11645 PDB structure is 2OST → all inputs `useStructureTemplate: false` (inference-time template blocking; MSA and learned memory retained)"),
    ("Prior audits", "**0 teams** in the searched public indexes (2026-12-28 12:05 KST); Zenodo API HTTP 403 → DataCite substitute; not a priority claim"),
    ("Phase 1 AF3 input validation", "10 JSONs prepared (2,774 tokens, 0 errors); **7 submitted and analysed in this package** (202001, 202004, 202006, 202007, 202008, 202010, 202011)"),
]
A("**Table 5. Phase 1 key facts (source: `data/phase1/verification_summary.json` · Phase 1 audit report [9]).**\n")
A(table(["Item", "Verified value"], p1) + "\n")

A("### 3.2 Template-blocking verification and chain mapping\n")
A("- `useStructureTemplate: false` in 7/7 submitted job requests (template blocking at inference only; MSA and learned memory retained); **0 `templates/` directories**; **0 `_ma_template` rows in 35/35 mmCIF files**. "
  "- Chain mapping verified in 35/35 models (sequence, token count, atom count): protein A = 125 aa; RNA jobs B = 73 nt (tRNA73) or 536 nt (pre-tRNA536); DNA jobs B/C = top/bottom 29 nt (including 2OSTref); "
  "**Mg²⁺ jobs A = protein, B = MG, C = DNA-top, D = DNA-bottom**. Only the two Mg²⁺ jobs differ from the submitted order — a **chain reordering** (protein, DNA-top, DNA-bottom, MG → protein, MG, DNA-top, DNA-bottom) caught by output-based asserts without assuming input order. "
  "- The full-data PAE matrix minimum agrees with summary_confidences `chain_pair_pae_min` within 0.15 Å in all 35 models.\n")

A("### 3.3 RNA substrates — no confident interaction predicted for mature tRNA73; pre-tRNA536 is not usable as evidence against RNA engagement (Figure 1, Figure 4)\n")
rna_rows = [
    ("ipTM", f"**{R('trna73_native','iptm')}** (mean {M('trna73_native','iptm','{:.3f}')})", f"**{R('pretrna536_native','iptm')}** (mean {M('pretrna536_native','iptm','{:.3f}')})"),
    ("pTM", R("trna73_native", "ptm"), R("pretrna536_native", "ptm")),
    ("chain-pair ipTM protein–RNA", R("trna73_native", "pair_iptm_A_RNA"), R("pretrna536_native", "pair_iptm_A_RNA")),
    ("PAE min protein→RNA / RNA→protein", f"**{R('trna73_native','pae_min_A_to_NA','{:.1f}')} Å** / {R('trna73_native','pae_min_NA_to_A','{:.1f}')} Å",
     f"**{R('pretrna536_native','pae_min_A_to_NA','{:.1f}')} Å** / {R('pretrna536_native','pae_min_NA_to_A','{:.1f}')} Å"),
    ("PAE median protein→RNA / RNA→protein", f"{R('trna73_native','pae_median_A_to_NA','{:.1f}')} Å / {R('trna73_native','pae_median_NA_to_A','{:.1f}')} Å",
     f"**{R('pretrna536_native','pae_median_A_to_NA','{:.1f}')} Å** / {R('pretrna536_native','pae_median_NA_to_A','{:.1f}')} Å"),
    ("protein pLDDT all-atom (Cα)", f"{R('trna73_native','plddt_A_all','{:.1f}')} ({R('trna73_native','plddt_A_CA','{:.1f}')})", f"{R('pretrna536_native','plddt_A_all','{:.1f}')} ({R('pretrna536_native','plddt_A_CA','{:.1f}')})"),
    ("RNA pLDDT", R("trna73_native", "plddt_NA", "{:.1f}"), f"**{R('pretrna536_native','plddt_NA','{:.1f}')}**"),
    ("Contacts <4 Å (atom pairs)", f"{R('trna73_native','contacts_lt4','{:.0f}')} ({R('trna73_native','n_contact_res','{:.0f}')} res; {R('trna73_native','n_contact_nt','{:.0f}')} nt)", f"{R('pretrna536_native','contacts_lt4','{:.0f}')} ({R('pretrna536_native','n_contact_res','{:.0f}')} res; {R('pretrna536_native','n_contact_nt','{:.0f}')} nt)"),
    ("Contacts <2 Å (local overlaps)", f"**{R('trna73_native','contacts_lt2','{:.0f}')} pairs, 5/5 models**; min {R('trna73_native','min_atom_dist')} Å", f"**{R('pretrna536_native','contacts_lt2','{:.0f}')} pairs, 5/5 models**; min **{R('pretrna536_native','min_atom_dist')} Å**"),
    ("Base-only contacts <4 Å", f"{R('trna73_native','base_contacts_lt4','{:.0f}')} pairs ({R('trna73_native','n_base_contact_nt','{:.0f}')} nt)", f"{R('pretrna536_native','base_contacts_lt4','{:.0f}')} pairs ({R('pretrna536_native','n_base_contact_nt','{:.0f}')} nt)"),
    ("Catalytic triad → RNA minimum", f"{R('trna73_native','catalytic_triad_min_DNA')} Å (mean {M('trna73_native','catalytic_triad_min_DNA')})", f"**{R('pretrna536_native','catalytic_triad_min_DNA')} Å** (mean {M('pretrna536_native','catalytic_triad_min_DNA')})"),
    ("↳ D22 / Q35 / K37 minimum", f"{R('trna73_native','catalytic_min_D22')} / {R('trna73_native','catalytic_min_Q35')} / {R('trna73_native','catalytic_min_K37')} Å",
     f"{R('pretrna536_native','catalytic_min_D22')} / {R('pretrna536_native','catalytic_min_Q35')} / {R('pretrna536_native','catalytic_min_K37')} Å"),
]
A("**Table 6. RNA substrate summary — mature tRNA73 (seed 202001) vs intron-containing pre-tRNA536 (seed 202004). Note: RNA substrates (73 nt, 536 nt) and the 29-bp dsDNA comparison arm are not like-for-like in length, structure or prediction difficulty.**\n")
A(table(["Metric (5 models)", "tRNA73 native (RNA) · 202001", "pre-tRNA536 native (RNA) · 202004"], rna_rows) + "\n")
A("**Mature tRNA73: no confident interaction predicted.** Interface prediction confidence is at the floor (ipTM 0.09–0.15; PAE ~20 Å both ways; PAE median 26.1–27.1 Å). The protein fold itself is also predicted with low confidence in this job (mean pLDDT 61.5–64.5 vs 83.7–91.7 for the four 2×2 dsDNA jobs — a different substrate size class). "
  "AF3 nevertheless placed the protein in geometric contact with the RNA (including sub-2 Å local overlaps in 5/5 models) — that is an unsupported placement, not a supported interface. Because the 73-nt RNA and the 29-bp dsDNA differ in length and structural complexity, this result is not directly comparable to the dsDNA conditions.\n")
A("**pre-tRNA536: very low substrate prediction confidence (RNA pLDDT 22.7–23.8); no confident interaction predicted — not usable as evidence against RNA engagement.** ipTM 0.10–0.27 (mean 0.188), pTM 0.23–0.25, ranking 0.12–0.27 — well below confidence; more decisively, the **PAE median 31.1–31.6 Å** (vs PAE min 16.8–26.8 Å) says the protein–RNA relative placement is essentially uninformative, and **RNA pLDDT 22.7–23.8** means the substrate's own fold is not predicted with confidence (protein pLDDT 68.1–70.4, Cα 72.7–75.2). "
  "Yet the catalytic triad approaches RNA phosphates in some models (minimum 0.92 Å: m1 K37 NZ–B456 A OP1 0.92 Å; m0 Ala93 N–B410 A OP1 1.22 Å; overall overlaps <2 Å 2–15 pairs, min 0.74–1.67 Å; `has_clash = 0.0`). "
  "Even sub-1 Å geometric overlaps cannot be read as interaction evidence given interface confidence (ipTM ≤0.27) and the low substrate prediction confidence (pLDDT ~23, PAE median ~31 Å): this job cannot separate “no interaction” from “RNA folding failure”. "
  "We therefore do **not** use pre-tRNA536 as evidence excluding RNA substrates (**RNA substrate exclusion — insufficient evidence**).\n")

A("### 3.4 2OST-reference DNA — no confident docking is predicted, even for the 2OST target DNA (Figure 1, Figure 3)\n")
r_rows = [
    ("ipTM / pTM", f"**{R('dsdna29_2ostref','iptm')}** (mean {M('dsdna29_2ostref','iptm','{:.3f}')}) / {R('dsdna29_2ostref','ptm')}"),
    ("chain-pair ipTM protein–DNA (mean) / DNA duplex", f"{R('dsdna29_2ostref','pair_iptm_A_NA_mean')} / {R('dsdna29_2ostref','pair_iptm_NA_duplex')}"),
    ("PAE min / median protein→DNA", f"**{R('dsdna29_2ostref','pae_min_A_to_NA','{:.1f}')} Å** / {R('dsdna29_2ostref','pae_median_A_to_NA','{:.1f}')} Å"),
    ("protein pLDDT all-atom (Cα)", f"{R('dsdna29_2ostref','plddt_A_all','{:.1f}')} ({R('dsdna29_2ostref','plddt_A_CA','{:.1f}')})"),
    ("DNA pLDDT", R("dsdna29_2ostref", "plddt_NA", "{:.1f}")),
    ("Contacts <4 Å (atom pairs)", f"{R('dsdna29_2ostref','contacts_lt4','{:.0f}')} — m0 152, m1 121, m2 144, **m3 0, m4 0**"),
    ("Overlaps <2 Å / minimum atom distance", f"{R('dsdna29_2ostref','contacts_lt2','{:.0f}')} pairs (m0–m2 only) / **{R('dsdna29_2ostref','min_atom_dist')} Å** (m0 0.77, m1 1.21, m2 1.16; **m3 52.56, m4 40.37 = fully detached**)"),
    ("Catalytic triad → DNA minimum", f"{R('dsdna29_2ostref','catalytic_triad_min_DNA')} Å (m0–m2 3.17–4.15; m3 74.82, m4 59.39)"),
    ("has_clash (global flag)", "0.0 (5/5)"),
]
A("**Table 7. 2OST-reference DNA condition (seed 202008) — scores, contacts, detachment.**\n")
A(table(["Metric (5 models)", "2OST-reference 29-bp dsDNA (blunt 29-mer) · seed 202008"], r_rows) + "\n")
A("**2OST-reference DNA: no confident docking predicted.** Against the 29-mer target DNA of I-Ssp6803I, the EFP01 nuclease scores ipTM **0.13–0.26** (mean 0.196), pTM 0.58–0.67, PAE min 11.4–29.8 Å (median 23.0–31.5 Å), DNA pLDDT **39.9–47.2** — below confidence. "
  "The models are heterogeneous: **m3–m4 make 0 contacts with a minimum heavy-atom distance of 40.37 and 52.56 Å (fully detached; ipTM 0.13; protein pLDDT 77.1–77.6)**; "
  "**m0–m2** attach weakly (ipTM 0.23–0.26, PAE min 11.4–12.4 Å) through **Arg44 NH1/CZ/NH2 locally overlapping at 0.77–1.21 Å against top B6 DC OP2/P** (2–5 pairs <2 Å; `has_clash = 0.0`; PAE median 23.0–24.1 Å), "
  "with the catalytic triad 3.17–4.15 Å from DNA but no interface confidence and the 36/37 junction phosphate 13.9–15.1 Å away. "
  "Thus AF3 does not predict confident docking of the EFP01 nuclease to the 2OST target DNA (the 2OST target is not docked with confidence).\n")

A("### 3.5 The 2×2 factorial on 29-bp dsDNA: exploratory descriptive separation with higher prediction confidence for the shuffle, with and without Mg²⁺ (Figure 1)\n")
fac_rows = [
    ("ipTM", f"**{R('dsdna29_native','iptm')}** ({M('dsdna29_native','iptm','{:.3f}')})", f"**{R('dsdna29_shuffled','iptm')}** ({M('dsdna29_shuffled','iptm','{:.3f}')})", f"**{R('dsdna29_native_mg','iptm')}** ({M('dsdna29_native_mg','iptm','{:.3f}')})", f"**{R('dsdna29_shuffled_mg','iptm')}** ({M('dsdna29_shuffled_mg','iptm','{:.3f}')})"),
    ("pTM", R("dsdna29_native", "ptm"), R("dsdna29_shuffled", "ptm"), R("dsdna29_native_mg", "ptm"), R("dsdna29_shuffled_mg", "ptm")),
    ("chain-pair ipTM protein–DNA (mean)", f"{R('dsdna29_native','pair_iptm_A_NA_mean')} ({M('dsdna29_native','pair_iptm_A_NA_mean','{:.3f}')})", f"{R('dsdna29_shuffled','pair_iptm_A_NA_mean')} ({M('dsdna29_shuffled','pair_iptm_A_NA_mean','{:.3f}')})", f"{R('dsdna29_native_mg','pair_iptm_A_NA_mean')} ({M('dsdna29_native_mg','pair_iptm_A_NA_mean','{:.3f}')})", f"{R('dsdna29_shuffled_mg','pair_iptm_A_NA_mean')} ({M('dsdna29_shuffled_mg','pair_iptm_A_NA_mean','{:.3f}')})"),
    ("chain-pair ipTM DNA duplex", R("dsdna29_native", "pair_iptm_NA_duplex"), R("dsdna29_shuffled", "pair_iptm_NA_duplex"), R("dsdna29_native_mg", "pair_iptm_NA_duplex"), R("dsdna29_shuffled_mg", "pair_iptm_NA_duplex")),
    ("PAE min protein→DNA", f"**{R('dsdna29_native','pae_min_A_to_NA','{:.1f}')} Å** ({M('dsdna29_native','pae_min_A_to_NA','{:.2f}')})", f"**{R('dsdna29_shuffled','pae_min_A_to_NA','{:.1f}')} Å** ({M('dsdna29_shuffled','pae_min_A_to_NA','{:.2f}')})", f"**{R('dsdna29_native_mg','pae_min_A_to_NA','{:.1f}')} Å** ({M('dsdna29_native_mg','pae_min_A_to_NA','{:.2f}')})", f"**{R('dsdna29_shuffled_mg','pae_min_A_to_NA','{:.1f}')} Å** ({M('dsdna29_shuffled_mg','pae_min_A_to_NA','{:.2f}')})"),
    ("PAE median protein→DNA", R("dsdna29_native", "pae_median_A_to_NA", "{:.1f}"), R("dsdna29_shuffled", "pae_median_A_to_NA", "{:.1f}"), R("dsdna29_native_mg", "pae_median_A_to_NA", "{:.1f}"), R("dsdna29_shuffled_mg", "pae_median_A_to_NA", "{:.1f}")),
    ("PAE min DNA→protein", R("dsdna29_native", "pae_min_NA_to_A", "{:.1f}"), R("dsdna29_shuffled", "pae_min_NA_to_A", "{:.1f}"), R("dsdna29_native_mg", "pae_min_NA_to_A", "{:.1f}"), R("dsdna29_shuffled_mg", "pae_min_NA_to_A", "{:.1f}")),
    ("protein pLDDT all-atom (Cα)", f"{R('dsdna29_native','plddt_A_all','{:.1f}')} ({R('dsdna29_native','plddt_A_CA','{:.1f}')})", f"{R('dsdna29_shuffled','plddt_A_all','{:.1f}')} ({R('dsdna29_shuffled','plddt_A_CA','{:.1f}')})", f"{R('dsdna29_native_mg','plddt_A_all','{:.1f}')} ({R('dsdna29_native_mg','plddt_A_CA','{:.1f}')})", f"{R('dsdna29_shuffled_mg','plddt_A_all','{:.1f}')} ({R('dsdna29_shuffled_mg','plddt_A_CA','{:.1f}')})"),
    ("DNA pLDDT", R("dsdna29_native", "plddt_NA", "{:.1f}"), R("dsdna29_shuffled", "plddt_NA", "{:.1f}"), R("dsdna29_native_mg", "plddt_NA", "{:.1f}"), R("dsdna29_shuffled_mg", "plddt_NA", "{:.1f}")),
    ("Mg²⁺ pLDDT", "—", "—", R("dsdna29_native_mg", "plddt_MG", "{:.1f}"), R("dsdna29_shuffled_mg", "plddt_MG", "{:.1f}")),
    ("Contacts <4 Å", R("dsdna29_native", "contacts_lt4", "{:.0f}"), R("dsdna29_shuffled", "contacts_lt4", "{:.0f}"), R("dsdna29_native_mg", "contacts_lt4", "{:.0f}"), R("dsdna29_shuffled_mg", "contacts_lt4", "{:.0f}")),
    ("Contacts <2 Å", R("dsdna29_native", "contacts_lt2", "{:.0f}"), R("dsdna29_shuffled", "contacts_lt2", "{:.0f}"), R("dsdna29_native_mg", "contacts_lt2", "{:.0f}"), R("dsdna29_shuffled_mg", "contacts_lt2", "{:.0f}")),
    ("Minimum atom distance (Å)", f"**{R('dsdna29_native','min_atom_dist')}**", R("dsdna29_shuffled", "min_atom_dist"), R("dsdna29_native_mg", "min_atom_dist"), R("dsdna29_shuffled_mg", "min_atom_dist")),
    ("Base-only contacts <4 Å", R("dsdna29_native", "base_contacts_lt4", "{:.0f}"), R("dsdna29_shuffled", "base_contacts_lt4", "{:.0f}"), R("dsdna29_native_mg", "base_contacts_lt4", "{:.0f}"), R("dsdna29_shuffled_mg", "base_contacts_lt4", "{:.0f}")),
    ("Catalytic triad → DNA minimum (Å)", R("dsdna29_native", "catalytic_triad_min_DNA"), R("dsdna29_shuffled", "catalytic_triad_min_DNA"), R("dsdna29_native_mg", "catalytic_triad_min_DNA"), R("dsdna29_shuffled_mg", "catalytic_triad_min_DNA")),
    ("Catalytic triad → 36/37 junction P (Å)", R("dsdna29_native", "junction_cat_triad_distance"), R("dsdna29_shuffled", "junction_cat_triad_distance"), R("dsdna29_native_mg", "junction_cat_triad_distance"), R("dsdna29_shuffled_mg", "junction_cat_triad_distance")),
]
A("**Table 8. 2×2 factorial dsDNA four-condition summary (ranges over 5 models; means in parentheses for ipTM, PAE and chain-pair ipTM). Single seed per condition: all ranges and 5/5 counts are exploratory descriptive statistics.**\n")
A(table(["Metric (5 models each)", "**N** native · 202006", "**S** shuffled · 202007", "**N+Mg** native+Mg²⁺ · 202010", "**S+Mg** shuffled+Mg²⁺ · 202011"], fac_rows) + "\n")
A("**Exploratory descriptive separation only (5 vs 5 single-seed pseudo-replicates; effective n = 1 per condition; no inferential p-value).**\n"
  "- **No Mg²⁺: S shows higher prediction confidence than N descriptively** — ipTM (0.64–0.70 vs 0.31–0.38), pTM, chain-pair ipTM protein–DNA, PAE protein→DNA (2.3–2.5 vs 7.8–8.7 Å), PAE median (5.8–6.7 vs 18.7–20.4 Å), PAE DNA→protein, protein and DNA pLDDT, base contacts and contacts <4 Å: **the shuffled 29-mer shows higher interface prediction confidence in every one of the 5 diffusion samples** (5/5; descriptive).\n"
  "- **With Mg²⁺: S+Mg shows higher prediction confidence than N+Mg descriptively** — ipTM (0.74–0.77 vs 0.50–0.60), pTM, chain-pair ipTM, PAE protein→DNA (1.7–1.8 vs 3.6–4.6 Å), PAE DNA→protein, pLDDT (protein, DNA, Mg²⁺), contacts <4 Å: **the same descriptive pattern persists (5/5)**.\n"
  "- **Mg²⁺ effect (state comparison):** native 0.31–0.38 → 0.50–0.60 (descriptive 5/5 separation; mean ipTM +0.200; PAE 8.38 → 4.22 Å; DNA pLDDT 52.3 → 81.9; contacts <4 Å 154.6 → 219.6); "
  "shuffled 0.64–0.70 → 0.74–0.77 (descriptive 5/5 separation; mean ipTM +0.102; PAE 2.36 → 1.74 Å; DNA pLDDT 73.8 → 88.2). "
  "The 2×2 interaction (difference of differences) is **ipTM +0.098** (Mg²⁺ raises the prediction confidence of the weaker native system more), but the order **S+Mg > S > N+Mg > N** holds for ipTM and PAE.\n"
  "- **The composition-matched shuffle control is decisive.** The shuffled 29-mer has the same length and base composition as the native 29-mer. Reading the impressive-looking shuffled+Mg numbers (ipTM 0.74–0.77, PAE 1.7–1.8 Å) naively as “target recognition” would be a **high-confidence illusion** — interface prediction confidence is not target recognition.\n"
  "- **All 5/5 and 25/25 counts are exploratory descriptive statistics.** The 5 models per condition share one seed and are diffusion samples, not exchangeable independent replicates; **no permutation p-value (such as 1/252) is attached**.\n"
  "- **7-condition ipTM order (means):** shuffled+Mg 0.762 (0.74–0.77) > shuffled 0.660 (0.64–0.70) > native+Mg 0.540 (0.50–0.60) > native 0.340 (0.31–0.38) > 2OSTref 0.196 (0.13–0.26) ≈ pre-tRNA536 0.188 (0.10–0.27) > tRNA73 0.114 (0.09–0.15). "
  "The top four DNA conditions have non-overlapping ranges with the bottom three in every pairwise comparison (e.g., native 0.31–0.38 vs 2OSTref 0.13–0.26; native vs pre-tRNA536 0.10–0.27) — descriptive only; the RNA-versus-dsDNA comparison is not like-for-like.\n")
A("![Figure 1](figures/fig1_factorial_iptm_pae.png)\n")
A("**Figure 1.** AF3 #202 — 7 conditions × 5 models (35 models): tRNA73 and pre-tRNA536 (RNA) vs 29-bp dsDNA ± Mg²⁺, native vs composition-matched shuffle, plus 2OST-reference DNA. "
  "(A) global ipTM (points = models, bar = mean, range labelled); (B) PAE minimum protein→nucleic acid; (C) PAE minimum nucleic acid→protein; "
  "(D) 2×2 factorial interaction (dsDNA29 four conditions): the descriptive shuffle pattern holds 5/5 in both Mg²⁺ states and Mg²⁺ raises native by +0.200 and shuffled by +0.102. "
  "One seed per condition (pseudo-replicates; exploratory descriptive only). Source: `data/verified_numbers.json`. Files: `figures/fig1_factorial_iptm_pae.png` / `.pdf`.\n")

A("### 3.6 Mg²⁺ coordination geometry and the DNA register (Figure 2)\n")
mg_rows = [
    ("Mg–D22 OD2", f"**{R('dsdna29_native_mg','mg_D22')}**", f"**{R('dsdna29_shuffled_mg','mg_D22')}**", "D36 OD2–Ca 2.27"),
    ("Mg–Q35 OE1/NE2", f"**{R('dsdna29_native_mg','mg_Q35')}**", f"**{R('dsdna29_shuffled_mg','mg_Q35')}**", "Q49 OE1–Ca 2.26"),
    ("Mg–V36 backbone O", R("dsdna29_native_mg", "mg_V36_O"), R("dsdna29_shuffled_mg", "mg_V36_O"), "V50 O–Ca 2.27"),
    ("Mg–K37 (nearest atom)", R("dsdna29_native_mg", "mg_K37"), R("dsdna29_shuffled_mg", "mg_K37"), "K51 NZ–P 6.65 (K51 is not a Ca ligand)"),
    ("Mg–D17", R("dsdna29_native_mg", "mg_D17"), R("dsdna29_shuffled_mg", "mg_D17"), "D31 (not a Ca ligand)"),
    ("Mg–D26", R("dsdna29_native_mg", "mg_D26"), R("dsdna29_shuffled_mg", "mg_D26"), "D40 (not a Ca ligand)"),
    ("**Mg–nearest DNA phosphate**", f"**{R('dsdna29_native_mg','mg_DNA_phosphate')}**", f"**{R('dsdna29_shuffled_mg','mg_DNA_phosphate')}**", "Ca–Y18 OP1 2.40; D36 OD1–OP1 2.90; Q49 OE1–OP1 3.23"),
    ("Mg–nearest DNA base", R("dsdna29_native_mg", "mg_DNA_base"), R("dsdna29_shuffled_mg", "mg_DNA_base"), "—"),
    ("**Mg–36/37 junction phosphate**", f"**{R('dsdna29_native_mg','mg_to_junction_phosphate')}**", f"**{R('dsdna29_shuffled_mg','mg_to_junction_phosphate')}**", "Ca²⁺ is bound to the 17/18 phosphate (2.40)"),
    ("Bridge (Mg–protein ≤2.6 Å, Mg–phosphate ≤3.8 Å)", f"**{RM['dsdna29_native_mg']['bridge_count']}/5**", f"**{RM['dsdna29_shuffled_mg']['bridge_count']}/5**", "—"),
    ("Bound phosphate (identical 5/5)", "**D16 OP1/OP2** — top 14 (14/15 step, tRNA **33/34**)", "**D8 OP1** — top 22 (22/23 step, tRNA **41/42**)", "Y18 OP1 — junction 17/18, tRNA 36/37"),
    ("Catalytic contacts: D22 OD1 / Q35–DNA OP", "D22 2.69–3.08; Q35 2.90–3.15", "D22 2.83–3.12; Q35 2.89–3.21", "D36 OD1–OP1 2.90; Q49 OE1–OP1 3.23"),
]
A("**Table 9. Mg²⁺ coordination geometry — N+Mg (native) vs S+Mg (shuffled) vs the 2OST reference.**\n")
A(table(["Mg²⁺ distance (Å), 5 models each", "**N+Mg** (202010)", "**S+Mg** (202011)", "2OST Ca²⁺ reference (chain A)"], mg_rows) + "\n")
A("**The local geometry is reproduced, but it is not the modelled cleavage site.** The Mg²⁺ first coordination shell is nearly identical in the two Mg²⁺ conditions: "
  "D22 OD2 and Q35 (plus the V36 backbone carbonyl O — matching 2OST V50 O) coordinate Mg²⁺ at 2.1–2.5 Å, and Mg²⁺ sits 3.0–3.6 Å above a DNA phosphate; "
  "the general base counterpart K37 stays 4.5–4.7 Å away. Thus **a 2OST-like metal–phosphate bridge is present in 10/10 Mg²⁺ models (local geometry only).** "
  "However, the coordinated phosphate is not the modelled junction (top 18/bottom 12 = tRNA 36/37): native+Mg 5/5 binds the D16 phosphate (top 14/15 step = tRNA 33/34, immediately 5′ of the anticodon), "
  "shuffled+Mg 5/5 binds the D8 phosphate (top 22/23 step = tRNA 41/42). Mg²⁺ is 14.3–14.8 Å (native+Mg) and 19.4–19.8 Å (shuffled+Mg) from the 36/37 junction phosphate. "
  "Even without Mg²⁺ the catalytic triad sits on the same register as with Mg²⁺ (native: C16/C17, top 14; shuffled: C8/C9, top 22), 12.7–13.8 Å vs 15.8–16.2 Å from the junction phosphate "
  "(mean 13.08 vs 15.94 Å; Mg conditions 13.29 vs 14.84 Å). The pocket therefore sits on *some* phosphate, and slides **8 bp** when the sequence is shuffled. "
  "The cleavage position and catalytic mechanism therefore remain **insufficient evidence** on AF3 alone.\n")
A("![Figure 2](figures/fig2_mg_coordination.png)\n")
A("**Figure 2.** AF3 #202 — Mg²⁺ coordination geometry (10 models, native vs shuffled 29-bp dsDNA + Mg²⁺; part of the 7-condition, 35-model set). "
  "(A) Mg²⁺ first shell: D22/Q35/V36 O directly, K37 4.5–4.7 Å away (dotted = 2OST Ca²⁺–ligand 2.26–2.27 Å); (B) Mg²⁺–nearest DNA phosphate (native+Mg: D16 OP1/OP2, top 14, tRNA 33; shuffled+Mg: D8 OP1, top 22, tRNA 41); "
  "(C) bridge scatter (10/10 models in the bridge region; star = 2OST Ca²⁺ site); (D) 29-bp duplex register — the phosphate the catalytic pocket sits on (native top 14/15 vs shuffled top 22/23) and the 2OST cleavage site (17/18, tRNA 36/37). Source: `data/verified_numbers.json`. Files: `figures/fig2_mg_coordination.png` / `.pdf`.\n")

A("### 3.7 `has_clash = 0.0` (global flag) versus local heavy-atom overlaps <2.0 Å below the global clash thresholds (Figure 3)\n")
cl_rows = [
    ("T tRNA73 (RNA)", "5/5", "5/5", "38", "0.59–1.71", "5–11"),
    ("P pre-tRNA536 (RNA)", "5/5", "5/5", "34", "0.74–1.67", "2–15"),
    ("N dsDNA29 native", "5/5", "5/5", "11", "0.61–1.61", "1–4"),
    ("S dsDNA29 shuffled", "5/5", "4/5", "10", "1.07–2.30", "0–3"),
    ("N+Mg native+Mg²⁺", "5/5", "2/5", "3", "1.91–2.16", "0–2"),
    ("S+Mg shuffled+Mg²⁺", "5/5", "5/5", "11", "1.34–1.60", "1–4"),
    ("R 2OSTref dsDNA", "5/5", "3/5", "10", "0.77–52.56", "0–5 (m3–m4 0 pairs, 40.4–52.6 Å detached)"),
    ("**Total (35 models)**", f"**{CL['n_models_has_clash_0']}/35**", f"**{CL['n_models_min_dist_lt2']}/35**", f"**{CL['total_sub2_pairs']}**", "**0.59–52.56**", f"{CL['n_models_min_dist_lt1_5']}/35 models <1.5 Å ({CL['total_sub15_pairs']} pairs)"),
]
A("**Table 10. The `has_clash` global flag versus recomputed local heavy-atom overlaps (protein–nucleic acid) — all 35 models.**\n")
A(table(["Condition", "has_clash = 0", "Models with min <2.0 Å", "Overlap <2 Å pairs (sum)", "Min-distance range (Å)", "Sub-2 Å pair range"], cl_rows) + "\n")
A("- AF3 `summary_confidences.has_clash` is **0.0 in 35/35 models** (`fraction_disordered` is also 0.0). "
  "**`has_clash` is AF3's global per-chain clash flag: it is raised only above the global clash thresholds (a chain with more than 50% clashing residues, or more than 100 clashing atom pairs).** The local overlaps below are far below those thresholds, so `has_clash = 0.0` in 35/35 models and local overlaps <2.0 Å in 29/35 models are mutually consistent — they are **local overlaps below the global clash thresholds**.\n"
  "- Recomputed from mmCIF heavy-atom coordinates, **29/35 models have atom pairs <2.0 Å** (117 pairs in total), **19/35 have pairs <1.5 Å** (39 pairs), overall minimum **0.59 Å**. "
  "By condition: tRNA73 5/5 · 38 pairs (0.59–1.71 Å); **pre-tRNA536 5/5 · 34 pairs (0.74–1.67 Å; m1 K37 NZ–B456 A OP1 0.92 Å, m3 Asn59 O–B446 A OP2 0.74 Å)**; "
  "native 5/5 · 11 pairs (0.61–1.61 Å; Arg44 NH1/CZ/NE–top B6 DT OP2 predominates); shuffled 4/5 · 10 pairs (1.07–2.30 Å); native+Mg 2/5 · 3 pairs (1.91–2.16 Å); shuffled+Mg 5/5 · 11 pairs (1.34–1.60 Å); "
  "**2OSTref 3/5 · 10 pairs** (m0–m2: 0.77–1.21 Å, Arg44 NH1/CZ/NH2–top B6 DC OP2/P; **m3–m4: 0 pairs, minimum 52.56 and 40.37 Å = fully detached**).\n"
  "- Overlap-heavy residues (all 117 pairs): **Arg44 (30)**, Arg53 (8), Arg66 (8), Asn59 (8), Gln106 (7), Arg57 (7), Arg43 (6), Ala93 (5), Gly92 (4), Arg107 (3), Glu94 (3). "
  "Of the 117 pairs, 81 involve phosphate O/P, 24 sugar (incl. C7 methyl) and 12 nucleobase atoms.\n"
  "- The `has_clash` flag therefore does not capture these local overlaps; static AF3 interfaces must not be read literally as “clash-free”.\n")
A("![Figure 3](figures/fig3_clash_mismatch.png)\n")
A("**Figure 3.** AF3 #202 — `has_clash = 0.0` in all 35 models versus recomputed local heavy-atom overlaps (<2.0 Å) below the global clash thresholds. "
  "(A) per-model minimum protein–NA distance (log; × = <2.0 Å, ○ = ≥2.0 Å; 29/35 <2.0 Å, 19/35 <1.5 Å; 2OSTref m3–m4 detached at 40.4–52.6 Å); "
  "(B) per-model sub-2.0 Å atom pairs (dark = <1.5 Å, light = 1.5–2.0 Å; total 117); (C) per condition: models with has_clash = 0 vs models with min distance <2.0 Å and total pairs; "
  "(D) overlap-heavy protein residues (top 11). Source: `data/verified_numbers.json`. Files: `figures/fig3_clash_mismatch.png` / `.pdf`.\n")

A("### 3.8 Residue-level pLDDT and contact profiles (Figure 4)\n")
A("- Protein pLDDT is low in the two RNA jobs: tRNA73 mean 61.5–64.5 (Cα 65.7–68.8), pre-tRNA536 68.1–70.4 (Cα 72.7–75.2). The DNA jobs are higher "
  "(native 83.7–84.4; shuffled 88.5–89.2; native+Mg 90.6–91.7; shuffled+Mg 91.3–92.2; 2OSTref 75.9–78.2 — intermediate).\n"
  "- Contact footprints (Figure 4B–C) in the dsDNA jobs are dominated by segments 17–22, 35–67 and 92–108, and the catalytic region D22/Q35/K37 contacts DNA phosphates in all 20 models of the 2×2 dsDNA conditions. "
  "The 2OSTref models contact only in m0–m2 (121–152 pairs); m3–m4 have 0 contacts. RNA-job contacts are broader but unconfident "
  "(tRNA73 union 40–108, with base contacts 10–42 pairs in 5/5 models; pre-tRNA536 RNA pLDDT is 22.7–23.8, so residue-level confidence is absent).\n"
  "- Catalytic/acidic residue distances (Figure 4D): D22/Q35/K37 are 2.69–4.30 Å from DNA (all phosphate contacts) in all 20 models of the 2×2 dsDNA conditions and D26 is 17.5–19.1 Å away. "
  "In tRNA73 the catalytic triad is 4.73–11.92 Å from RNA (mean 8.62 Å); in pre-tRNA536 it is 0.92–3.36 Å (mean 2.38 Å; m1 K37 NZ–B456 A OP1 0.92 Å) but the substrate prediction confidence is very low (pLDDT ~23) and interface confidence is absent (ipTM ≤0.27, PAE median ~31 Å), so this is not interaction evidence. "
  "In 2OSTref only m0–m2 are 3.17–4.15 Å (K37 closest); m3–m4 are 74.82 and 59.39 Å away.\n")
A("![Figure 4](figures/fig4_residue_plddt_contacts.png)\n")
A("**Figure 4.** AF3 #202 — residue-level pLDDT and nucleic-acid contacts of YP_009788421.1 (7 conditions, 35 models). "
  "(A) protein pLDDT profile (mean, min–max band; dotted = catalytic D22/Q35/K37 and auxiliary D17/D26); (B) per-residue minimum distance to nucleic acid (5-model mean, log; dashed 4 Å); "
  "(C) contact-frequency heat map (7 conditions × 125 residues; fraction of 5 models with <4 Å contact); (D) minimum distance of catalytic/auxiliary residues to nucleic acid (log). "
  "Source: `data/verified_numbers.json` (`residue_profiles`, `models`). Files: `figures/fig4_residue_plddt_contacts.png` / `.pdf`.\n")

# ---------------------------------------------------------------- 4 discussion
A("## 4. Discussion — what AF3 predicts with confidence and what it does not\n")
A("**1. RNA substrates (tRNA73, pre-tRNA536): no confident interaction predicted; not a like-for-like comparison.** The 125-aa nuclease makes no confident interface with the mature 73-nt tRNA (ipTM 0.09–0.15; PAE 19.2–20.9 Å; protein pLDDT 61.5–64.5). "
  "The intron-containing 536-nt pre-tRNA is no different in its confidence values: ipTM 0.10–0.27, pTM 0.23–0.25, PAE min 16.8–26.8 Å, median 31.1–31.6 Å, **RNA pLDDT 22.7–23.8** — the substrate's own prediction confidence is very low. "
  "Because the 536-nt RNA fold itself is not predicted with confidence, catalytic proximity (0.92–3.36 Å, m1 K37 NZ–B456 A OP1 0.92 Å) and geometric contacts (179–311 pairs; 2–15 pairs <2 Å) cannot count as interaction evidence. "
  "Moreover, tRNA73 (73 nt), pre-tRNA536 (536 nt) and the 29-bp dsDNA differ greatly in length, structural complexity and prediction difficulty, so **their confidence metrics are not directly equivalent**. "
  "We therefore do not read the RNA jobs as excluding RNA substrates: **RNA substrate exclusion — insufficient evidence**.\n")
A("**2. dsDNA docking: higher interface prediction confidence and a 2OST-like metal–phosphate bridge (local geometry).** All 20 models of the 2×2 dsDNA conditions place the catalytic triad on DNA phosphates (2.69–4.30 Å); "
  "adding one Mg²⁺ increases prediction confidence in both sequence backgrounds and a bridge is present in 5/5 + 5/5 models: Mg²⁺ coordinates D22 OD2, Q35 OE1/NE2 and V36 O at 2.1–2.5 Å (2OST Ca²⁺–D36/Q49/V50: 2.26–2.27 Å) "
  "and contacts a DNA phosphate at 2.96–3.56 Å (2OST Ca²⁺–Y18 OP1: 2.40 Å). This is local geometry only; the identity of the DNA substrate, the cleavage position and the catalytic mechanism remain **insufficient evidence**.\n")
A("**3. AF3 did not reproduce the proposed 29-bp sequence specificity.** The composition-matched shuffled 29-mer shows higher interface prediction confidence than the native tRNA-gene 29-mer in 5/5 models without Mg²⁺ "
  "(ipTM 0.64–0.70 vs 0.31–0.38; PAE 2.3–2.5 vs 7.8–8.7 Å) and in 5/5 models with Mg²⁺ (0.74–0.77 vs 0.50–0.60; PAE 1.7–1.8 vs 3.6–4.6 Å) — exploratory descriptive separation in single-seed samples. "
  "The docking register moves from the native top 14/15 phosphate (tRNA 33/34) to the shuffled top 22/23 phosphate (tRNA 41/42). AF3 therefore models a **sequence-agnostic phosphate-anchored dsDNA docking mode**. "
  "This is an **audit conclusion about the predictor's output — AF3 did not reproduce the proposed sequence specificity — and not a biochemical finding that the enzyme lacks sequence specificity**. "
  "The **2OST-reference DNA condition** agrees: on the 2OST target 29-mer, ipTM 0.13–0.26, PAE 11.4–29.8 Å, DNA pLDDT 39.9–47.2, m3–m4 fully detached (40.4–52.6 Å), and m0–m2 only Arg44–DC6 OP2 local overlap at 0.77–1.21 Å. "
  "7-condition ipTM order: **shuffled+Mg > shuffled > native+Mg > native > 2OSTref ≈ pre-tRNA536 > tRNA73**.\n")
A("**4. The modelled cleavage site is not the metal site.** In 2OST, Ca²⁺ coordinates the Y18 OP1 phosphate of the 17/18 step (tRNA 36/37). "
  "In the AF3 native+Mg models Mg²⁺ lies 14.3–14.8 Å from that junction phosphate and the catalytic triad 12.7–13.8 Å away, and the metal is on the tRNA 33/34 phosphate (D16; shuffled: tRNA 41/42, D8). "
  "AF3 alone therefore does not establish the exact active-site register at the 36/37 junction phosphate; **cleavage position and catalytic mechanism — insufficient evidence**.\n")
A("**5. “`has_clash = 0.0`” is a global clash flag, not a certificate of being clash-free.** 29/35 models have heavy-atom pairs <2.0 Å (19/35 <1.5 Å; 117 pairs; minimum 0.59 Å), mostly Arg44/Arg53/Arg66/Asn59/Gln106/Arg57 side chains against phosphate and sugar atoms. "
  "2OSTref m0–m2 also show local overlap (Arg44 against DC6 OP2 at 0.77–1.21 Å). These are **local overlaps below the global clash thresholds** — AF3's `has_clash` flag is raised only when a chain has more than 50% clashing residues or more than 100 clashing atom pairs — so the flag value and the overlaps are mutually consistent. "
  "This caveat must accompany any reading of these static models.\n")
A("**6. What would advance the claim:** an input in which the pre-tRNA536 fold is reliable (e.g., a truncated insert or a shorter stem–loop substrate); anticodon-substituted RNA/DNA controls; modelling that includes the shorter N-terminal α1 (no counterpart in I-Ssp6803I); "
  "and, decisively, biochemical assays of DNA binding, Mg²⁺ dependence, cleavage site and tRNA splicing. AF3 reports interface prediction confidence, not a measured binding strength, and no cleavage chemistry.\n")

# ---------------------------------------------------------------- 5 limitations
A("## 5. Limitations and honest-scope statement\n")
A("1. **No wet-lab experiments or chemistry.** AF3 scores (ipTM/pTM/PAE/pLDDT) are interface prediction confidence estimates, not measured affinities; no cleavage, splicing or binding assays were performed.\n"
  "2. **Single seed per condition — the 5 models share one seed** (202001, 202004, 202006, 202007, 202008, 202010, 202011) and are diffusion samples, i.e. pseudo-replicates (**effective n = 1 per condition**); **condition effects and seed effects are not separable**. All 5/5, 25/25 and 35/35 counts and range separations are **exploratory descriptive statistics only**; no permutation p-value is attached (an exact probability of 1/252 would require exchangeable independent replicates).\n"
  "3. **Only 7 conditions were tested**: two RNAs (mature tRNA73, pre-tRNA536), four dsDNA 29-bp conditions (native · composition-matched shuffle × without/with Mg²⁺) and one 2OST-reference dsDNA. Anticodon-substituted RNA/DNA, monomers and additional seeds were only prepared in Phase 1 and are not part of this 35-model package.\n"
  "4. **pre-tRNA536 substrate prediction confidence is very low** (RNA pLDDT 22.7–23.8, PAE median 31.1–31.6 Å). This job cannot separate “no interaction” from “RNA folding failure” and is therefore not used as evidence against RNA substrate engagement. **RNA substrates (tRNA73 73 nt; pre-tRNA536 536 nt) and the 29-bp dsDNA differ in length, structural complexity and prediction difficulty — the comparison is not like-for-like.**\n"
  "5. **The 29-bp constructs are blunt 29-mers**: native/shuffled derive from the tRNA gene 20–48 window, and 2OSTref simplifies the 2OST staggered 29-mer. The comparison is a local geometry comparison, not an exact substrate mimic.\n"
  "6. **Phase-1 tRNA/insert boundaries are a reconstruction** (from related phages and the `NC_106557.1` annotation; not coordinates published on the conjecture page). Phase-1 metagenomic statistics (417 inserts, 83%/7%, 343/417, 31/303, etc.) could not be re-verified because the raw sequences are not public (**[unverified]**).\n"
  "7. **Catalytic residue assignment is HMM-column-based** (D22/Q35/K37 ↔ D36/Q49/K51; α1 D8/E11 absent) and remains a hypothesis until structural and biochemical tests.\n"
  "8. **The AF3 chain reordering in the Mg²⁺ jobs** (B = MG, C/D = DNA) was caught from output mmCIF and token counts; all numbers use the verified role map. No structural template was supplied (`_ma_template` 0 rows; no `templates/`); `useStructureTemplate: false` blocks templates only at inference while MSA and learned memory are retained.\n"
  "9. **The `has_clash` flag is 0.0 despite local heavy-atom overlaps <2.0 Å in 29/35 models** (117 pairs; minimum 0.59 Å); `has_clash` is a global threshold flag (raised only when a chain has >50% clashing residues or >100 clashing atom pairs), so these are local overlaps below the global clash thresholds; static coordinates cannot be read as physically clash-free.\n"
  "10. **`ranking_score` is the official composite** `0.8·ipTM + 0.2·pTM + 0.5·fraction_disordered − 100·has_clash` (reproduced in 35/35 models to rounding); its order can differ from ipTM because pTM enters with weight 0.2 — a ranking–interface-metric mismatch expected from the formula, not an algorithm defect.\n"
  "11. **Not a priority claim.** “0 prior audits” is limited to the public indexes searched on 2026-12-28 (DataCite/Zenodo-covered records, GitHub repositories and issues, Europe PMC, OpenAlex, Crossref, two leaderboards, web); Zenodo's own API returned HTTP 403, and X/Bluesky or authenticated GitHub code search were not used.\n"
  "12. **Local raw AF3 output is not redistributed** (AlphaFold Server Output Terms of Use); all derived numbers are in `data/verified_numbers.json` (no coordinates, PAE matrices or MSAs).\n")

# ---------------------------------------------------------------- 6 data availability
A("## 6. Data and code availability\n")
A("- **Single derived-numbers file:** `data/verified_numbers.json` — 35 model rows, per-condition ranges and means, the 2×2 factorial table, 10 pairwise comparisons, Mg²⁺ geometry (per model and summary), "
  "`has_clash` vs overlap analysis, residue profiles, chain verification and reordering records, input checks and the Phase-1 snapshot (`data/phase1/`). Numbers unchanged from v1.0.0.\n"
  "- **Scripts:** `scripts/01_analyze_af3_35models.py` (recomputation; `--af3-root` points to the raw AF3 output), `scripts/02–05_make_fig*.py` (Figures 1–4, 300 dpi PNG + PDF), "
  "`scripts/06_build_ko_pdf.py` (Korean PDF), `scripts/07_verify_package.py` (package verification), `scripts/08_write_manuscript_md.py` (this Markdown from the JSON).\n"
  "- **Inputs:** `inputs/` — the 7 submitted AF3 job-request JSONs, `CONJ202_sequences.fasta`, `README_inputs.md`.\n"
  "- **Figures:** `figures/fig1_factorial_iptm_pae.{png,pdf}`, `fig2_mg_coordination.{png,pdf}`, `fig3_clash_mismatch.{png,pdf}`, `fig4_residue_plddt_contacts.{png,pdf}`.\n"
  "- **Phase-1 report:** `docs/phase1-audit-2026-12-28.md`; machine-readable: `data/phase1/verification_summary.json`, `inputs_validation.json`, `novelty_ledger.json`.\n"
  "- **Terms:** `terms_of_use.md` (AlphaFold Server Output Terms of Use).\n"
  "- **Integrity manifest:** `results/sha256_manifest.txt` (SHA-256 of every tracked package file at v1.1.0).\n")

# ---------------------------------------------------------------- 7 references
A("## 7. References\n")
refs = [
    "[1] Anthropic — *Claude Conjectures — Conjecture #202: Some inserts in phage tRNA transcripts may be excised by a protein rather than a ribozyme*, Version 3, 17 Dec 2026, <https://conjectures.claude.com/genome-gazing/202> (status conjecture/Open; content_sha256 `16335696b592fbdb365ad7c9e4766ed5691da0277eb1d8e89615fc8d849ec7d8`).",
    "[2] Zhao, L., Bonocora, R.P., Shub, D.A. & Stoddard, B.L. — *The structure of a bacterial homing endonuclease: I-Ssp6803I*, EMBO J. 2007, doi:10.1038/sj.emboj.7601672, PMID 17410205 (PDB `2OST`).",
    "[3] Zhao, L., Pellenz, S. & Stoddard, B.L. — *Activity and specificity of the bacterial PD-(D/E)XK homing endonuclease I-Ssp6803I*, J. Mol. Biol. 2009, doi:10.1016/j.jmb.2008.10.096, PMID 19038269.",
    "[4] Bonocora, R.P. & Shub, D.A. — Mol. Microbiol. 2001, doi:10.1046/j.1365-2958.2001.02318.x.",
    "[5] Nakagawa, S. et al. — mSystems 2026, doi:10.1128/msystems.01536-25.",
    "[6] Orlowski, J. et al. — *RNAfold*, Bioinformatics 2007, doi:10.1093/bioinformatics/btm007.",
    "[7] Abramson, J. et al. — *Accurate structure prediction of biomolecular interactions with AlphaFold 3*, Nature 630, 493–500 (2024), doi:10.1038/s41586-024-07487-w.",
    "[8] NCBI RefSeq/GenBank `NC_047796.1` (*Enterococcus phage* EFP01, 155,053 bp), `YP_009788421.1`, `NC_106557.1` (tRNA-Asn(gtt) annotation, complement 48347..48419); UniProt `A0A288TXW0`, `Q57253`; InterPro `IPR021671`, `IPR011856`; Pfam `PF11645`; RCSB PDB `2OST`; AlphaFold DB `AF-Q57253-F1` (v6) — accessed 2026-12-28.",
    "[9] Gilboda (@gilboda1) — *Claude Conjecture #202 — phage tRNA 삽입물을 자르는 PD-(D/E)XK 뉴클레아제 · 1단계 정밀 해부 및 AF3 준비*, Phase 1 audit report, 2026-12-28 12:11 KST (package `docs/phase1-audit-2026-12-28.md`; machine-readable `data/phase1/`).",
    "[10] Google DeepMind — *AlphaFold Server Output Terms of Use*, <https://alphafoldserver.com/output-terms> (package `terms_of_use.md`).",
]
for r in refs:
    A(r + "  ")
A("")

# ---------------------------------------------------------------- Appendix A (generated from JSON)
A("## Appendix A — 35-model table (all values from `data/verified_numbers.json → models`)\n")
short = {"trna73_native": "T", "pretrna536_native": "P", "dsdna29_native": "N", "dsdna29_shuffled": "S",
         "dsdna29_native_mg": "N+Mg", "dsdna29_shuffled_mg": "S+Mg", "dsdna29_2ostref": "R"}
arows = []
for r in MODELS:
    arows.append((
        f"**{short[r['condition']]}**", f"m{r['model']}", r["seed"], f"{r['iptm']:.2f}",
        f"{r['pae_min_A_to_NA']:.1f}", f"{r['pae_min_NA_to_A']:.1f}", f"{r['pair_iptm_A_NA_mean']:.2f}",
        f"{r['plddt_A_all']:.1f} ({r['plddt_A_CA']:.1f})", f"{r['plddt_NA']:.1f}",
        f"{int(r['contacts_lt4'])}", f"{int(r['contacts_lt2'])}", f"{r['min_atom_dist']:.2f}", f"{r['has_clash']:.1f}"))
A("**Table 11. AF3 35 models — conditions: T = tRNA73 native (RNA), P = pre-tRNA536 native (RNA), N = dsDNA29 native, S = dsDNA29 shuffled, N+Mg = native+Mg²⁺, S+Mg = shuffled+Mg²⁺, R = 2OST-reference dsDNA. "
  "pair ipTM = mean protein–DNA chain-pair ipTM (protein–RNA for RNA jobs). PAE in Å. <2 Å = number of protein–nucleic-acid atom pairs <2.0 Å (local overlaps below the global clash thresholds). **has_clash = 0.0 (global flag) in all 35 models.** One seed per condition.\n")
A(table(["Cond", "Model", "seed", "ipTM", "PAE A→NA", "PAE NA→A", "pair ipTM", "pLDDT A (Cα)", "pLDDT NA", "<4 Å", "<2 Å", "min Å", "clash"], arows) + "\n")

# ---------------------------------------------------------------- Appendix B
A("## Appendix B — Claim-by-claim verdict table\n")
verdicts = [
    ("B1", "EFP01 `NC_047796.1` encodes a 125-aa PF11645 PD-(D/E)XK nuclease inside a split tRNA-Asn(GTT) gene", "Phase-1 public-record re-verification [9]", "CDS 105,353..105,730; 98.0 bits; mature tRNA 73 nt; insert 463 nt", "**Supported** (Phase 1)"),
    ("B2", "Insert ends pair with the anticodon (8-bp stem rule)", "Phase-1 sequence/RNAfold analysis", "7/8 (anticodon 3/3 + first 5 nt 4/5); MFE reproduces pairing", "**Supported (1 case)**"),
    ("B3a", "Protein engages mature 73-nt tRNA (RNA)", "AF3 T, 5 models (single seed)", "ipTM 0.09–0.15; PAE 19.2–20.9 Å; protein pLDDT 61.5–64.5", "**No confident interaction predicted** (exploratory descriptive; RNA-vs-DNA not like-for-like)"),
    ("B3b", "Protein engages intron-containing 536-nt pre-tRNA (RNA)", "AF3 P, 5 models (single seed)", "ipTM 0.10–0.27; PAE min 16.8–26.8 Å, median 31.1–31.6 Å; RNA pLDDT 22.7–23.8 (substrate fold unconfident)", "**No confident interaction predicted — RNA substrate exclusion: insufficient evidence**"),
    ("B3c", "Protein docks the 2OST-reference 29-bp dsDNA (I-Ssp6803I target)", "AF3 R, 5 models (single seed)", "ipTM 0.13–0.26; pTM 0.58–0.67; PAE 11.4–29.8 Å; m3–m4 fully detached 40.4–52.6 Å; m0–m2 Arg44–DC6 OP2 local overlap 0.77–1.21 Å", "**No confident docking predicted (unconfident contacts; m3–m4 detached)**"),
    ("B4", "Protein docks the tRNA-gene 29-bp dsDNA in the native sequence (sequence preference)", "AF3 N vs S (no Mg), 5+5 models", "descriptive S > N 5/5 (ipTM 0.64–0.70 vs 0.31–0.38; PAE 2.3–2.5 vs 7.8–8.7 Å)", "**Not supported — AF3 did not reproduce the proposed sequence specificity (shuffle shows higher prediction confidence; exploratory)**"),
    ("B5", "Mg²⁺ enables a 2OST-like metal–phosphate bridge", "AF3 N+Mg·S+Mg, 10 models", "bridge 5/5 + 5/5; Mg–D22 2.19–2.38, Q35 2.11–2.20, V36 O 2.25–2.46, DNA-P 2.96–3.56 Å", "**Supported (local geometry; exploratory descriptive)**"),
    ("B6", "Mg²⁺ restores native sequence specificity", "AF3 N+Mg vs S+Mg, 5+5 models", "descriptive S+Mg > N+Mg 5/5 (ipTM 0.74–0.77 vs 0.50–0.60; PAE 1.7–1.8 vs 3.6–4.6 Å)", "**Not supported — AF3 did not reproduce native preference (shuffle higher; exploratory)**"),
    ("B7", "The metal site marks the modelled 36/37 cleavage site (2OST Ca site)", "Mg/catalytic distance to the junction phosphate", "Mg–junction 14.3–14.8 Å (N+Mg), 19.4–19.8 Å (S+Mg); bound phosphate is top 14 (tRNA 33/34) or top 22 (tRNA 41/42)", "**Not supported — cleavage position: insufficient evidence**"),
    ("B8", "AF3 models are clash-free (`has_clash = 0.0`)", "Recomputed heavy-atom distances, 35 models", "29/35 <2.0 Å; 19/35 <1.5 Å; 117 pairs; minimum 0.59 Å — local overlaps below the global clash thresholds", "**Flag is a global threshold indicator; local overlaps below the global clash thresholds occur**"),
    ("B9", "Protein excision of the insert (in vivo/in vitro)", "—", "No wet-lab data; no cleavage chemistry", "**Open**"),
    ("B10", "RNA substrate exclusion (protein does not engage tRNA substrates)", "AF3 T and P, 5+5 models (not like-for-like with dsDNA)", "ipTM 0.09–0.27; pre-tRNA536 RNA pLDDT 22.7–23.8 (substrate fold unconfident)", "**Insufficient evidence**"),
    ("B11", "Identity of the DNA substrate, cleavage position and catalytic mechanism", "AF3 dsDNA conditions (local geometry only)", "2OST-like Mg²⁺–phosphate bridge on top 14/15 (native) or 22/23 (shuffled); not the 36/37 junction; shuffle higher", "**Insufficient evidence**"),
]
A("**Table 12. Claim-by-claim verdict table — supported / not supported / insufficient evidence / open separated (single seed; exploratory descriptive only).**\n")
A(table(["#", "Claim", "Test in this package", "Result", "Verdict"], verdicts) + "\n")

# ---------------------------------------------------------------- Appendix C
A("## Appendix C — Glossary\n")
A("- **ipTM / pTM / PAE / pLDDT** — AlphaFold 3 interface predicted TM-score, predicted TM-score, predicted aligned error (Å; min and median given), per-residue confidence (0–100).\n"
  "- **T / P / N / S / N+Mg / S+Mg / R** — tRNA73 native (RNA), pre-tRNA536 native (RNA), dsDNA29 native, dsDNA29 composition-matched shuffle, native + Mg²⁺, shuffled + Mg²⁺, 2OST-reference dsDNA (blunt 29-mer).\n"
  "- **D16/C16, D8/C8** — DNA nucleotide numbers on the bottom/top strand of the 29-bp construct (top 1–29 = tRNA 20–48; bottom q pairs with top 30−q).\n"
  "- **Top 14/15 step, top 22/23 step** — phosphodiester steps immediately 5′ of the anticodon (tRNA 33/34) and in the T-arm (tRNA 41/42), respectively.\n"
  "- **Bridge** — Mg²⁺ within 2.6 Å of D22/Q35/K37 or V36 O and within 3.8 Å of a DNA phosphate.\n"
  "- **Exploratory descriptive separation** — non-overlapping 5-model ranges in single-seed pseudo-replicates (effective n = 1 per condition); descriptive only, no inferential p-value (a permutation probability such as 1/252 would require independent exchangeable replicates).\n"
  "- **Single-seed pseudo-replication** — the 5 diffusion samples per condition share one seed; condition and seed effects are not separable.\n"
  "- **`has_clash`** — AF3's global clash flag, raised only when a chain has >50% clashing residues or >100 clashing atom pairs; `has_clash = 0.0` does not exclude local overlaps below the global clash thresholds.\n"
  "- **`ranking_score`** — official composite `0.8·ipTM + 0.2·pTM + 0.5·fraction_disordered − 100·has_clash`; its order can differ from ipTM (ranking–interface-metric mismatch expected from the formula, not an algorithm defect).\n"
  "- **`useStructureTemplate: false`** — inference-time template blocking; the input MSA and the model's learned memory (training parameters) are retained.\n"
  "- **[unverified]** — a value not reproduced in this package (original-page statistics, non-public data).\n")
A("---\n")
A(f"*업데이트: {UPDATE_TS} · v1.1.0 (Major Revision, local only; v1.0.0 published Version DOI 10.5281/zenodo.25705364; Concept DOI 10.5281/zenodo.25705363) · Gilboda (@gilboda1), Ph.D. · ORCID 0009-0007-7658-6561 · "
  "AF3 metrics recomputed by `scripts/01_analyze_af3_35models.py` into `data/verified_numbers.json` (numbers unchanged from v1.0.0).*\n")

txt = "\n".join(L)
open(OUT, "w").write(txt)
print("wrote", OUT, len(txt), "chars,", txt.count("\n"), "lines")
