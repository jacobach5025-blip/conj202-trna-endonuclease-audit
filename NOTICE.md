# NOTICE — attribution, AF3 terms, prior-work respect and licence scope

**Version 1.1.0 (Major Revision, local only) · 업데이트: 2026-12-28 22:05 KST**

> **Status note.** **v1.1.0 is a local major revision (not pushed; no Release, no tag, no Zenodo record; DOI pending) that corrects wording and scope only — AF3 numbers, model-level JSON and figures are unchanged from v1.0.0.** The prior published version is **v1.0.0**, a public preprint package — GitHub [jacobach5025-blip/conj202-trna-endonuclease-audit](https://github.com/jacobach5025-blip/conj202-trna-endonuclease-audit) (Release [`v1.0.0`](https://github.com/jacobach5025-blip/conj202-trna-endonuclease-audit/releases/tag/v1.0.0), id 500355961; tag → `f6c20965`) · Zenodo record [25705364](https://zenodo.org/records/25705364) (v1.0.0 Version DOI [10.5281/zenodo.25705364](https://doi.org/10.5281/zenodo.25705364); Concept DOI [10.5281/zenodo.25705363](https://doi.org/10.5281/zenodo.25705363)). **Seven** AlphaFold Server complex jobs were executed by the author (each 5 models, 35 models in total; **one seed per condition**: 202001, 202004, 202006, 202007, 202008, 202010, 202011): `CONJ202_nuclease_tRNA73_native` (seed **202001**), `CONJ202_nuclease_pretRNA536_native` (seed **202004**), `CONJ202_nuclease_dsDNA29_native` (seed **202006**), `CONJ202_nuclease_dsDNA29_shuffled` (seed **202007**), `CONJ202_nuclease_dsDNA29_2OSTref` (seed **202008**), `CONJ202_nuclease_dsDNA29_native_MG` (seed **202010**) and `CONJ202_nuclease_dsDNA29_shuffled_MG` (seed **202011**), all `useStructureTemplate: false` (inference-time template blocking only; the input MSA and learned memory are retained).

## 1. Scope

This package is the record of a computational preprint prepared on 2026-12-28 (KST) that independently audits Claude Conjecture #202 (some inserts in phage tRNA transcripts may be excised by a protein rather than a ribozyme). It contains no new wet-lab data and has not been peer reviewed. **Author:** Gilboda (@gilboda1), Ph.D. · **ORCID:** [0009-0007-7658-6561](https://orcid.org/0009-0007-7658-6561). **Status:** v1.0.0 public preprint — GitHub Release v1.0.0 (id 500355961) · Zenodo record 25705364 (Version DOI [10.5281/zenodo.25705364](https://doi.org/10.5281/zenodo.25705364); Concept DOI [10.5281/zenodo.25705363](https://doi.org/10.5281/zenodo.25705363)) · **v1.1.0 local major revision (unpublished; DOI pending)**.

## 2. AI collaboration notice

The analysis scripts, figures, manuscript text and this notice were prepared by Gilboda (@gilboda1), Ph.D., working with an AI research assistant (Claude-based agent, Anthropic) in the Gilboda one-person laboratory as a computational and editorial aid. All quantitative statements are traceable to the scripts in `scripts/` and the JSON in `data/` and can be recomputed from public data and the local raw AF3 outputs. The author is responsible for all scientific claims, interpretations and errors. AI tools were not authors and are not listed as such.

## 3. Prior independent work — respect and citation

Conjecture #202 was searched in public indexes on 2026-12-28 (11:50–12:05 KST; DataCite covering Zenodo DOIs, GitHub repositories and issues, Europe PMC, OpenAlex, Crossref, two community leaderboards, web search; Zenodo's own API returned HTTP 403 and was replaced by DataCite): **no prior independent audit was found (0 teams)** within those indexes. This is a scoped index statement, not a priority claim. We explicitly acknowledge:

- **Anthropic** — *Claude Conjectures — Conjecture #202: Some inserts in phage tRNA transcripts may be excised by a protein rather than a ribozyme*, Version 3, 17 Dec 2026, <https://conjectures.claude.com/genome-gazing/202> (status conjecture/Open; content_sha256 16335696…ac7d8).
- **Zhao, L., Bonocora, R.P., Shub, D.A. & Stoddard, B.L.** — *The structure of a bacterial homing endonuclease: I-Ssp6803I*, EMBO J. 2007, doi:10.1038/sj.emboj.7601672, PMID 17410205 (PDB `2OST`); **Zhao, L., Pellenz, S. & Stoddard, B.L.** — J. Mol. Biol. 2009, doi:10.1016/j.jmb.2008.10.096, PMID 19038269.
- **Bonocora, R.P. & Shub, D.A.** — Mol. Microbiol. 2001, doi:10.1046/j.1365-2958.2001.02318.x; **Nakagawa, S. et al.** — mSystems 2026, doi:10.1128/msystems.01536-25; **Orlowski, J. et al.** — RNAfold, Bioinformatics 2007, doi:10.1093/bioinformatics/btm007.
- **NCBI** — `NC_047796.1` (*Enterococcus phage* EFP01, 155,053 bp), `YP_009788421.1`, `NC_106557.1`, `NC_129615.1`, `NC_129838.1`, `NC_102779.1`, `NC_000911.1`; **UniProt** — `A0A288TXW0`, `Q57253`; **Pfam** — `PF11645`; **InterPro** — `IPR021671`, `IPR011856`; **RCSB PDB** — `2OST`; **AlphaFold DB** — `AF-Q57253-F1` (v6; `A0A288TXW0` has no AFDB model, HTTP 404).
- **Abramson, J. et al.** — *Nature* **630**, 493–500 (2024) — AlphaFold 3; **Google DeepMind** — AlphaFold Server Output Terms of Use (`terms_of_use.md`).
- **Phase 1 audit report by the same author** — `docs/phase1-audit-2026-12-28.md` (2026-12-28 12:11 KST) and its machine-readable snapshot `data/phase1/`.

Prior-work files were read for comparison only; their content remains under their authors' terms, and nothing from them is relicensed here.

## 4. AlphaFold terms and AF3 status

- **AlphaFold Server output (seven completed complex jobs, 5 models each, 35 models total; one seed per condition — seeds 202001, 202004, 202006, 202007, 202008, 202010, 202011).** The summary confidence metrics (ipTM/pTM, ranking_score, chain-pair ipTM, chain-pair PAE minimum, fraction_disordered, has_clash), full-data PAE matrix minima and medians, pLDDT values, distances, contacts, Mg²⁺ geometry, 2×2 factorial summaries and clash statistics reported in `MANUSCRIPT.md`, `MANUSCRIPT_KO.pdf`, `data/verified_numbers.json` and `figures/fig1…fig4` are derived from AlphaFold Server output and remain subject to the **AlphaFold Server Output Terms of Use** (`terms_of_use.md`; <https://alphafoldserver.com/output-terms>). Our use is non-commercial academic research with open publication; no commercial use, no automated ligand-docking, no model training. **No AF3 output coordinates (mmCIF), full-data JSON, PAE matrices or MSAs are redistributed.** AF3 reports interface prediction confidence, not a measured binding strength. AF3 does not prove binding or catalysis: **in vitro binding, Mg²⁺ dependence, cleavage and tRNA splicing were not tested.**
- **Template blocking and chain-verification status.** All 7 submitted job requests have `useStructureTemplate: false` — this blocks structural-template input **at inference only; the input MSA and the model's learned memory (training parameters) are retained**. No output folder contains a `templates/` directory; all 35 model mmCIFs have 0 `_ma_template` rows. Chain identity was asserted per model from the output mmCIF sequences and full-data token/atom counts. In the two Mg²⁺ jobs AF3 reordered the output chains relative to the submitted order (submitted protein, DNA-top, DNA-bottom, MG → output **A = protein, B = MG, C = DNA-top, D = DNA-bottom**); this is recorded in `data/verified_numbers.json → chain_verification`.
- **Honest-scope status (v1.1.0).** **Single-seed caveat:** each condition was submitted with one seed; the 5 diffusion samples per job are pseudo-replicates (effective n = 1 per condition); condition and seed effects are not separable; all 5/5, 25/25 and 35/35 counts and range separations are **exploratory descriptive statistics only** (no permutation p-value claimed).
  (i) RNA substrates (mature tRNA73, 73 nt; intron-containing pre-tRNA536, 536 nt): **no confident interaction is predicted**; pre-tRNA536 RNA pLDDT 22.7–23.8 means its substrate fold is unconfident and it is **not used as evidence against RNA engagement**; the RNA constructs and the 29-bp dsDNA differ in length, structural complexity and prediction difficulty — **not a like-for-like comparison**. **RNA substrate exclusion — insufficient evidence.**
  (ii) dsDNA: interface prediction confidence is higher and a 2OST-like Mg²⁺–D22/Q35/V36 O–DNA phosphate bridge is present in 10/10 Mg²⁺ models (local geometry only; not at the modelled 36/37 junction). **DNA substrate identity, cleavage position and catalytic mechanism — insufficient evidence.**
  (iii) **AF3 did not reproduce the proposed 29-bp sequence specificity** — the composition-matched shuffle shows higher interface prediction confidence than the native sequence with and without Mg²⁺ (exploratory descriptive separation, 5/5 in both single-seed samples); this is an audit conclusion about the predictor, not a biochemical finding about the enzyme.
  (iv) The 2OST-reference target DNA shows **no confident docking** (ipTM 0.13–0.26; m3–m4 fully detached at 40.4–52.6 Å).
  (v) `has_clash = 0.0` in 35/35 models is **AF3's global clash flag** (raised only when a chain has >50% clashing residues or >100 clashing atom pairs); 29/35 models have **local overlaps below the global clash thresholds** (117 pairs <2.0 Å; minimum 0.59 Å). `ranking_score` is the official composite 0.8·ipTM + 0.2·pTM + 0.5·fraction_disordered − 100·has_clash; any ranking–interface-metric mismatch is expected from the formula, not an algorithm defect.

## 5. Licence scope

- **Text, scripts, figures, derived data, AF3 input JSONs:** CC BY 4.0 (`LICENSE`, `LICENSE-DATA`), copyright 2026 Gilboda (@gilboda1), to the extent they are authored works of the author.
- **AF3-derived numbers/figures:** under the AlphaFold Server Output Terms of Use and **not relicensed** under CC BY 4.0.
- **Public database records cited:** remain subject to their providers' terms; not relicensed here.
- **Raw AF3 outputs** (mmCIF, full_data, summary_confidences, msas) are **not included** in this package.

## 6. Data and privacy

No secrets, tokens, API keys, phone numbers or personal contact details are included. The package contains only public database-derived sequences/metadata and locally computed derived numbers.

---

**업데이트: 2026-12-28 22:05 KST** · v1.1.0 Major Revision (local only; v1.0.0 published Version DOI 10.5281/zenodo.25705364; Concept DOI 10.5281/zenodo.25705363) · Gilboda (@gilboda1), Ph.D. · ORCID 0009-0007-7658-6561
