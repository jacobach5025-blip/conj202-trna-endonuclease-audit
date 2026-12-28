#!/usr/bin/env python3
# 업데이트: 2026-12-28 23:15 KST
"""01_analyze_af3_35models.py — Claude Conjecture #202 (phage tRNA-insert PD-(D/E)XK nuclease)

Recomputes every AF3 metric for the seven completed complex jobs (7 conditions x 5 models
= 35 models) directly from the local raw AF3 output. Reads only local files; writes the
single derived-numbers file data/verified_numbers.json.

Raw AF3 output (default root ../../research/conjecture-202; override with --af3-root):
  af3_trna73_native/          YP_009788421.1 (125 aa) + mature tRNA-Asn(GUU) 73 nt RNA     seed 202001
  af3_pretrna536_native/      125 aa + pre-tRNA-Asn(GTT) 536 nt RNA (36+463+37)            seed 202004
  af3_dsdna29_native/         125 aa + native 29 bp dsDNA (tRNA gene 20-48)                seed 202006
  af3_dsdna29_shuffled/       125 aa + composition-matched shuffled 29 bp dsDNA            seed 202007
  af3_dsdna29_native_mg/      125 aa + native 29 bp dsDNA + Mg2+ (1 ion)                   seed 202010
  af3_dsdna29_shuffled_mg/    125 aa + shuffled 29 bp dsDNA + Mg2+ (1 ion)                 seed 202011
  af3_dsdna29_2ostref/        125 aa + 2OST reference 29 bp dsDNA (I-Ssp6803I target)     seed 202008

Chain identity is asserted from each output mmCIF (label_asym_id + residue sequences) and
from the full-data token chain counts — NOT assumed from the input order.  In the two
Mg2+ jobs AF3 reordered the chains relative to the job request: the ion named as the 4th
input entity is emitted as chain B, and the two DNA strands become C and D:

  input order (job request)        output order (mmCIF / summary_confidences)
  protein, dna_top, dna_bottom     A = protein (125 aa), B = dna_top (29 nt),
  [and MG as 4th entity]           C = dna_bottom (29 nt)               [no ion]
  protein, dna_top, dna_bottom, MG A = protein, B = MG (1 atom),
                                   C = dna_top (29 nt), D = dna_bottom (29 nt)

Output: data/verified_numbers.json (all per-model values, ranges, factorial comparisons,
Mg2+ coordination geometry, has_clash-vs-distance analysis, chain verification, templates).
"""
import argparse
import hashlib
import json
import os
from collections import Counter

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
PKG = os.path.dirname(HERE)
DATA = os.path.join(PKG, "data")
os.makedirs(DATA, exist_ok=True)

UPDATE_TS = os.environ.get("CONJ202_UPDATE_TS", "2026-12-28 23:15 KST")

PROTEIN = ("MLAFLEQGYNVLTPYGDCERYDFVADIKGNLVRIQVKTSKLARRGNGFNFSMRSSNRQNGAILHHRYTKEE"
           "IDFFATYYQDKCYLVPVEECGAEKTLRLDPPENGQRYSMAEDYELEVMLKRYYG")
RNA73 = "UUCACCUAUGAUGAAACGGUAUCAUGACUGGCUGUUAACCAGUUCUUGUAGGUUCAAGUCCUGCUAGGUGAGU"
# pre-tRNA 536 nt = 36-nt 5' exon + 463-nt insert + 37-nt 3' exon; read from the packaged input JSON
RNA536 = json.load(open(os.path.join(PKG, "inputs", "af3_202_nuclease_pretRNA536_native_notemplate.json")))[0]["sequences"][1]["rnaSequence"]["sequence"]
DNA_TOP_NATIVE = "TATCATGACTGGCTGTTAACCAGTTCTTG"      # tRNA gene 20-48 (+); anticodon 15-17 GTT
DNA_BOTTOM_NATIVE = "CAAGAACTGGTTAACAGCCAGTCATGATA"
DNA_TOP_SHUFFLED = "GACCGGTCATTATTCTCTGATGCTGTATA"    # composition-matched shuffle
DNA_BOTTOM_SHUFFLED = "TATACAGCATCAGAGAATAATGACCGGTC"
DNA_TOP_2OST = "GAGGCCTTCGGGCTCATAACCCGAAGGGA"          # 2OST reference 29-mer (chain Y, 1-29)
DNA_BOTTOM_2OST = "TCCCTTCGGGTTATGAGCCCGAAGGCCTC"        # reverse complement

assert len(PROTEIN) == 125 and len(RNA73) == 73 and len(RNA536) == 536
assert RNA536[:36] == RNA73[:36] and RNA536[-37:] == RNA73[36:] and len(RNA536[36:499]) == 463
assert len(DNA_TOP_NATIVE) == 29 and len(DNA_BOTTOM_NATIVE) == 29
assert len(DNA_TOP_SHUFFLED) == 29 and len(DNA_BOTTOM_SHUFFLED) == 29
assert len(DNA_TOP_2OST) == 29 and len(DNA_BOTTOM_2OST) == 29

CONDITIONS = {
    "trna73_native": dict(
        short="T", dir="af3_trna73_native", stem="fold_conj202_nuclease_trna73_native",
        seed="202001", job="CONJ202_nuclease_tRNA73_native",
        kind="RNA", na_type="RNA",
        input_json="af3_202_nuclease_tRNA73_native_notemplate.json",
        top=None, bottom=None, rna="B", rna_seq=RNA73, mg=None,
        expected_tokens={"A": 125, "B": 73},
        expected_atoms={"A": 1031, "B": 1549},
        label="mature tRNA-Asn(GUU) 73 nt RNA"),
    "pretrna536_native": dict(
        short="P", dir="af3_pretrna536_native", stem="fold_conj202_nuclease_pretrna536_native",
        seed="202004", job="CONJ202_nuclease_pretRNA536_native",
        kind="RNA", na_type="RNA",
        input_json="af3_202_nuclease_pretRNA536_native_notemplate.json",
        top=None, bottom=None, rna="B", rna_seq=RNA536, mg=None,
        expected_tokens={"A": 125, "B": 536},
        expected_atoms={"A": 1031, "B": 11419},
        label="pre-tRNA-Asn(GTT) 536 nt RNA (36 nt 5' exon + 463 nt insert + 37 nt 3' exon)"),
    "dsdna29_native": dict(
        short="N", dir="af3_dsdna29_native", stem="fold_conj202_nuclease_dsdna29_native",
        seed="202006", job="CONJ202_nuclease_dsDNA29_native",
        kind="DNA", na_type="DNA",
        input_json="af3_202_nuclease_dsDNA29_native_notemplate.json",
        top="B", bottom="C", rna=None, mg=None,
        expected_tokens={"A": 125, "B": 29, "C": 29},
        expected_atoms={"A": 1031, "B": 593, "C": 598},
        top_seq=DNA_TOP_NATIVE, bottom_seq=DNA_BOTTOM_NATIVE,
        label="native 29 bp dsDNA (tRNA gene 20-48)"),
    "dsdna29_shuffled": dict(
        short="S", dir="af3_dsdna29_shuffled", stem="fold_conj202_nuclease_dsdna29_shuffled",
        seed="202007", job="CONJ202_nuclease_dsDNA29_shuffled",
        kind="DNA", na_type="DNA",
        input_json="af3_202_nuclease_dsDNA29_shuffled_notemplate.json",
        top="B", bottom="C", rna=None, mg=None,
        expected_tokens={"A": 125, "B": 29, "C": 29},
        expected_atoms={"A": 1031, "B": 593, "C": 598},
        top_seq=DNA_TOP_SHUFFLED, bottom_seq=DNA_BOTTOM_SHUFFLED,
        label="composition-matched shuffled 29 bp dsDNA"),
    "dsdna29_native_mg": dict(
        short="N+Mg", dir="af3_dsdna29_native_mg", stem="fold_conj202_nuclease_dsdna29_native_mg",
        seed="202010", job="CONJ202_nuclease_dsDNA29_native_MG",
        kind="DNA+MG", na_type="DNA",
        input_json="af3_202_nuclease_dsDNA29_native_MG_notemplate.json",
        top="C", bottom="D", rna=None, mg="B",
        expected_tokens={"A": 125, "B": 1, "C": 29, "D": 29},
        expected_atoms={"A": 1031, "B": 1, "C": 593, "D": 598},
        top_seq=DNA_TOP_NATIVE, bottom_seq=DNA_BOTTOM_NATIVE,
        label="native 29 bp dsDNA + Mg2+ (1 ion)"),
    "dsdna29_shuffled_mg": dict(
        short="S+Mg", dir="af3_dsdna29_shuffled_mg", stem="fold_conj202_nuclease_dsdna29_shuffled_mg",
        seed="202011", job="CONJ202_nuclease_dsDNA29_shuffled_MG",
        kind="DNA+MG", na_type="DNA",
        input_json="af3_202_nuclease_dsDNA29_shuffled_MG_notemplate.json",
        top="C", bottom="D", rna=None, mg="B",
        expected_tokens={"A": 125, "B": 1, "C": 29, "D": 29},
        expected_atoms={"A": 1031, "B": 1, "C": 593, "D": 598},
        top_seq=DNA_TOP_NATIVE, bottom_seq=DNA_BOTTOM_NATIVE,
        label="shuffled 29 bp dsDNA + Mg2+ (1 ion)"),
    "dsdna29_2ostref": dict(
        short="R", dir="af3_dsdna29_2ostref", stem="fold_conj202_nuclease_dsdna29_2ostref",
        seed="202008", job="CONJ202_nuclease_dsDNA29_2OSTref",
        kind="DNA", na_type="DNA",
        input_json="af3_202_nuclease_dsDNA29_2OSTref_notemplate.json",
        top="B", bottom="C", rna=None, mg=None,
        expected_tokens={"A": 125, "B": 29, "C": 29},
        expected_atoms={"A": 1031, "B": 600, "C": 591},
        top_seq=DNA_TOP_2OST, bottom_seq=DNA_BOTTOM_2OST,
        label="2OST reference 29 bp dsDNA (I-Ssp6803I target DNA, blunt 29-mer)"),
}
# fix the shuffled_mg sequences (the shuffled sequences, not native)
CONDITIONS["dsdna29_shuffled_mg"]["top_seq"] = DNA_TOP_SHUFFLED
CONDITIONS["dsdna29_shuffled_mg"]["bottom_seq"] = DNA_BOTTOM_SHUFFLED

ORDER = ["trna73_native", "pretrna536_native", "dsdna29_native", "dsdna29_shuffled", "dsdna29_native_mg", "dsdna29_shuffled_mg", "dsdna29_2ostref"]
RNA_CONDS = [c for c in ORDER if CONDITIONS[c]["kind"] == "RNA"]

AA3 = {"ALA": "A", "ARG": "R", "ASN": "N", "ASP": "D", "CYS": "C", "GLN": "Q", "GLU": "E", "GLY": "G",
       "HIS": "H", "ILE": "I", "LEU": "L", "LYS": "K", "MET": "M", "PHE": "F", "PRO": "P", "SER": "S",
       "THR": "T", "TRP": "W", "TYR": "Y", "VAL": "V"}
NT1 = {"DA": "A", "DC": "C", "DG": "G", "DT": "T", "A": "A", "C": "C", "G": "G", "U": "U"}
BACKBONE = {"P", "OP1", "OP2", "OP3", "O5'", "C5'", "C4'", "O4'", "C3'", "O3'", "C2'", "O2'", "C1'"}
PHOSPHATE = {"P", "OP1", "OP2", "OP3"}


def load_cif(path):
    """Parse the _atom_site loop of an AF3 mmCIF (quoted atom names cleaned)."""
    lines = open(path).read().splitlines()
    i0 = lines.index("_atom_site.group_PDB")
    cols = []
    j = i0
    while lines[j].startswith("_atom_site."):
        cols.append(lines[j].strip())
        j += 1
    atoms = []
    for l in lines[j:]:
        if l.startswith("#"):
            break
        f = l.split()
        if len(f) < len(cols):
            continue
        d = dict(zip(cols, f))
        g = lambda k: d[k].strip('"')
        atoms.append(dict(
            rec=d["_atom_site.group_PDB"], el=d["_atom_site.type_symbol"],
            atom=g("_atom_site.label_atom_id").strip('"'), comp=d["_atom_site.label_comp_id"],
            chain=d["_atom_site.label_asym_id"],
            res=(int(d["_atom_site.label_seq_id"]) if d["_atom_site.label_seq_id"] != "." else 0),
            x=float(d["_atom_site.Cartn_x"]), y=float(d["_atom_site.Cartn_y"]),
            z=float(d["_atom_site.Cartn_z"]),
            plddt=float(d["_atom_site.B_iso_or_equiv"])))
    return atoms


def coords(atomlist):
    return np.array([[a["x"], a["y"], a["z"]] for a in atomlist], dtype=float)


def dmat(X, Y):
    if len(X) == 0 or len(Y) == 0:
        return np.zeros((len(X), len(Y)))
    return np.sqrt(((X[:, None, :] - Y[None, :, :]) ** 2).sum(-1))


def seq_from_atoms(atoms, chain):
    """Protein sequence (CA atoms) or nucleic-acid sequence (P atoms) from CIF records."""
    seen = {}
    for a in atoms:
        if a["chain"] != chain or a["res"] in seen:
            continue
        if a["atom"] == "CA":
            seen[a["res"]] = AA3[a["comp"]]
        elif a["atom"] == "P":
            seen[a["res"]] = NT1[a["comp"]]
    return "".join(seen[k] for k in sorted(seen))


def role_chains(cond):
    """Ordered roles for a condition: list of (role, chain_id)."""
    c = CONDITIONS[cond]
    if c["kind"] == "RNA":
        return [("protein", "A"), ("rna", c["rna"])]
    if c["mg"] is None:
        return [("protein", "A"), ("dna_top", c["top"]), ("dna_bottom", c["bottom"])]
    return [("protein", "A"), ("mg", c["mg"]), ("dna_top", c["top"]), ("dna_bottom", c["bottom"])]


def hashlib_sha(path):
    return hashlib.sha256(open(path, "rb").read()).hexdigest()


def verify_inputs(af3_root):
    """Check the 5 packaged input JSONs against the submitted job_request.json and the rules."""
    checks = {}
    for cond in ORDER:
        c = CONDITIONS[cond]
        d = os.path.join(af3_root, c["dir"])
        jr_path = os.path.join(d, c["stem"] + "_job_request.json")
        raw = json.load(open(jr_path))
        jr = (raw if isinstance(raw, list) else [raw])[0]
        packaged = json.load(open(os.path.join(PKG, "inputs", c["input_json"])))
        pj = (packaged if isinstance(packaged, list) else [packaged])[0]
        prot = [s for s in jr["sequences"] if "proteinChain" in s][0]["proteinChain"]
        nuc = [s for s in jr["sequences"] if "rnaSequence" in s or "dnaSequence" in s]
        ions = [s for s in jr["sequences"] if "ion" in s]
        tdir = os.path.join(d, "templates")
        entry = dict(
            condition=cond, job_name=jr["name"], seed=str(jr["modelSeeds"][0]),
            seed_expected=c["seed"], name_expected=c["job"],
            input_file=c["input_json"], input_sha256=hashlib_sha(os.path.join(PKG, "inputs", c["input_json"])),
            packaged_input_identical=(packaged == raw),
            protein_len=len(prot["sequence"]), protein_equals_YP_009788421=(prot["sequence"] == PROTEIN),
            useStructureTemplate=prot.get("useStructureTemplate"),
            n_proteinChain=sum(1 for s in jr["sequences"] if "proteinChain" in s),
            n_nucleic_acid=len(nuc),
            n_ions=len(ions),
            ion=(ions[0]["ion"]["ion"] if ions else None),
            template_dir_present=os.path.isdir(tdir),
            dialect=jr.get("dialect"), version=jr.get("version"),
            n_sequences=len(jr["sequences"]))
        if c["kind"] == "RNA":
            entry["rna_seq_matches"] = nuc[0]["rnaSequence"]["sequence"] == c["rna_seq"]
            entry["rna_len"] = len(nuc[0]["rnaSequence"]["sequence"])
        else:
            entry["dna_top_matches"] = nuc[0]["dnaSequence"]["sequence"] == c["top_seq"]
            entry["dna_bottom_matches"] = nuc[1]["dnaSequence"]["sequence"] == c["bottom_seq"]
            entry["dna_is_revcomp"] = (nuc[0]["dnaSequence"]["sequence"] ==
                                       "".join({"A": "T", "T": "A", "C": "G", "G": "C"}[b] for b in nuc[1]["dnaSequence"]["sequence"][::-1]))
        checks[cond] = entry
        assert entry["job_name"] == c["job"] and entry["seed"] == c["seed"], entry
        assert entry["packaged_input_identical"], ("packaged input differs from job_request", cond)
        assert entry["protein_equals_YP_009788421"] and entry["useStructureTemplate"] is False, entry
        assert entry["template_dir_present"] is False, ("templates dir present", cond)
        assert entry["dialect"] == "alphafoldserver" and entry["version"] == 3, entry
        if c["kind"] == "RNA":
            assert entry["rna_seq_matches"] and entry["n_ions"] == 0
        else:
            assert entry["dna_top_matches"] and entry["dna_bottom_matches"] and entry["dna_is_revcomp"]
            assert entry["n_ions"] == (1 if c["mg"] else 0)
    return checks


def analyze_model(af3_root, cond, m):
    c = CONDITIONS[cond]
    d = os.path.join(af3_root, c["dir"])
    stem = c["stem"]
    s = json.load(open(os.path.join(d, f"{stem}_summary_confidences_{m}.json")))
    fd = json.load(open(os.path.join(d, f"{stem}_full_data_{m}.json")))
    cif_path = os.path.join(d, f"{stem}_model_{m}.cif")
    cif_text = open(cif_path).read()
    atoms = load_cif(cif_path)

    # ------------------------------------------------------------------ chain verification
    by_chain = {}
    for a in atoms:
        by_chain.setdefault(a["chain"], []).append(a)
    out_chain_ids = sorted(by_chain.keys())
    seqs = {}
    comps = {}
    heavy = {}
    for ch, al in by_chain.items():
        if any(a["el"] == "MG" for a in al):
            seqs[ch] = "MG"
            comps[ch] = dict(Counter(a["comp"] for a in al))
            heavy[ch] = len(al)
        else:
            seqs[ch] = seq_from_atoms(atoms, ch)
            comps[ch] = dict(Counter(a["comp"] for a in al))
            heavy[ch] = len(al)

    assert seqs["A"] == PROTEIN, (cond, m, "chain A sequence mismatch")
    if c["kind"] == "RNA":
        assert seqs[c["rna"]] == c["rna_seq"], (cond, m, "RNA sequence mismatch")
    else:
        assert seqs[c["top"]] == c["top_seq"], (cond, m, "top DNA mismatch")
        assert seqs[c["bottom"]] == c["bottom_seq"], (cond, m, "bottom DNA mismatch")
    if c["mg"]:
        assert seqs[c["mg"]] == "MG" and heavy[c["mg"]] == 1, (cond, m, "MG chain")

    role_to_chain = dict(role_chains(cond))
    chain_to_role = {v: k for k, v in role_to_chain.items()}
    output_order = [chain_to_role[ch] for ch in [r for r in ("protein", "mg", "dna_top", "dna_bottom", "rna") if r in role_to_chain.values()]]
    # canonical output order by actual chain id letters A, B, C, D
    output_order_by_id = [chain_to_role[ch] for ch in out_chain_ids]

    # token / atom counts from full_data
    tokch = np.array(fd["token_chain_ids"])
    atomch = np.array(fd["atom_chain_ids"])
    token_counts = {ch: int((tokch == ch).sum()) for ch in out_chain_ids}
    atom_counts_fd = {ch: int((atomch == ch).sum()) for ch in out_chain_ids}
    assert token_counts == c["expected_tokens"], (cond, m, token_counts, c["expected_tokens"])
    assert atom_counts_fd == c["expected_atoms"], (cond, m, atom_counts_fd, c["expected_atoms"])
    assert list(s["chain_ids"]) == out_chain_ids, (cond, m, s["chain_ids"], out_chain_ids)
    assert heavy == c["expected_atoms"], (cond, m, heavy, c["expected_atoms"])

    # rearrangement statement (Mg jobs: ion moved from input 4th to output chain B)
    input_order = ["protein", "dna_top", "dna_bottom"] + (["mg"] if c["mg"] else [])
    if c["kind"] == "RNA":
        input_order = ["protein", "rna"]
    rearranged = output_order_by_id != input_order

    # ------------------------------------------------------------------ summary confidence
    cidx = {ch: i for i, ch in enumerate(out_chain_ids)}
    cpi = s["chain_pair_iptm"]        # list of lists (indexed like chain_ids)
    cpm = s["chain_pair_pae_min"]

    def pair_iptm(ch1, ch2):
        i, j = cidx[ch1], cidx[ch2]
        v = cpi[i][j]
        return None if v is None else float(v)

    def pair_pae_sum(ch1, ch2):
        i, j = cidx[ch1], cidx[ch2]
        v = cpm[i][j]
        return None if v is None else float(v)

    chain_iptm = {ch: float(s["chain_iptm"][cidx[ch]]) for ch in out_chain_ids}
    chain_ptm = {ch: (None if s["chain_ptm"][cidx[ch]] is None else float(s["chain_ptm"][cidx[ch]])) for ch in out_chain_ids}

    # PAE matrix minima (from full_data; rows = token i, columns = token j)
    pae = np.array(fd["pae"], dtype=float)
    tok_idx = {ch: np.where(tokch == ch)[0] for ch in out_chain_ids}

    def pae_min(ch_from, ch_to):
        return round(float(pae[np.ix_(tok_idx[ch_from], tok_idx[ch_to])].min()), 2)

    prot = "A"
    if c["kind"] == "RNA":
        na_chains = [c["rna"]]
        top_ch = bot_ch = None
    else:
        top_ch, bot_ch = c["top"], c["bottom"]
        na_chains = [top_ch, bot_ch]
    na_idx_all = np.concatenate([tok_idx[ch] for ch in na_chains])
    a_idx = tok_idx[prot]
    pae_A_to_NA = round(float(pae[np.ix_(a_idx, na_idx_all)].min()), 2)
    pae_NA_to_A = round(float(pae[np.ix_(na_idx_all, a_idx)].min()), 2)
    pae_median_A_to_NA = round(float(np.median(pae[np.ix_(a_idx, na_idx_all)])), 2)
    pae_median_NA_to_A = round(float(np.median(pae[np.ix_(na_idx_all, a_idx)])), 2)

    # cross-check with summary chain_pair_pae_min
    summaries = [cpm[cidx[prot]][cidx[na]] for na in na_chains]
    summary_A_to_NA = round(float(min(summaries)), 2)
    assert abs(summary_A_to_NA - pae_A_to_NA) <= 0.15, (cond, m, summary_A_to_NA, pae_A_to_NA)

    # ------------------------------------------------------------------ atoms by role
    A = by_chain["A"]
    if c["kind"] == "RNA":
        NA_atoms = by_chain[c["rna"]]
        NA_top = NA_bottom = None
    else:
        NA_top = by_chain[top_ch]
        NA_bottom = by_chain[bot_ch]
        NA_atoms = NA_top + NA_bottom

    XA = coords(A)
    XN = coords(NA_atoms)
    D = dmat(XA, XN)   # protein x NA

    # ---- pLDDT
    plddt_A_all = round(float(np.mean([a["plddt"] for a in A])), 2)
    plddt_A_CA = round(float(np.mean([a["plddt"] for a in A if a["atom"] == "CA"])), 2)
    plddt_NA = round(float(np.mean([a["plddt"] for a in NA_atoms])), 2)
    plddt_top = round(float(np.mean([a["plddt"] for a in NA_top])), 2) if NA_top else None
    plddt_bottom = round(float(np.mean([a["plddt"] for a in NA_bottom])), 2) if NA_bottom else None
    plddt_MG = round(float(by_chain[c["mg"]][0]["plddt"]), 2) if c["mg"] else None

    # ---- contacts
    n_lt4 = int((D < 4.0).sum())
    n_lt2 = int((D < 2.0).sum())
    n_lt15 = int((D < 1.5).sum())
    min_idx = np.unravel_index(int(D.argmin()), D.shape)
    min_dist = round(float(D[min_idx]), 2)
    pa = A[min_idx[0]]
    na = NA_atoms[min_idx[1]]
    min_pair = dict(protein_res=int(pa["res"]), protein_aa=pa["comp"], protein_atom=pa["atom"],
                    na_chain=na["chain"], na_res=int(na["res"]), na_comp=na["comp"],
                    na_atom=na["atom"], dist=min_dist)

    sub2_pairs = []
    for i, j in np.argwhere(D < 2.0):
        p2 = A[i]
        n2 = NA_atoms[j]
        sub2_pairs.append(dict(protein_res=int(p2["res"]), protein_aa=p2["comp"], protein_atom=p2["atom"],
                               na_chain=n2["chain"], na_res=int(n2["res"]), na_comp=n2["comp"],
                               na_atom=n2["atom"], dist=round(float(D[i, j]), 2)))
    sub2_pairs.sort(key=lambda x: x["dist"])

    # per-residue pLDDT and min distance (protein residues 1..125)
    res_ids = list(range(1, 126))
    prof_plddt = []
    prof_mindist = []
    prof_mindist_raw = []
    res_min = {}
    for r in res_ids:
        ia = [i for i, a in enumerate(A) if a["res"] == r]
        prof_plddt.append(round(float(np.mean([A[i]["plddt"] for i in ia])), 2))
        v = float(D[ia].min())
        prof_mindist.append(round(v, 2))
        prof_mindist_raw.append(v)
        res_min[r] = v
    contact_res = sorted(r for r, v in res_min.items() if v < 4.0)
    n_contact_res = len(contact_res)
    # contact nucleotides from index pairs
    contact_nt_keys = sorted(set(f"{NA_atoms[j]['chain']}{NA_atoms[j]['res']}"
                                 for i, j in np.argwhere(D < 4.0)))
    n_contact_nt = len(contact_nt_keys)

    # base-only contacts (nucleobase atoms; sugar + phosphate excluded)
    base_atoms = [a for a in NA_atoms if a["atom"] not in BACKBONE]
    Xb = coords(base_atoms)
    Db = dmat(XA, Xb)
    base_contacts_lt4 = int((Db < 4.0).sum())
    min_base_dist = round(float(Db.min()), 2)
    base_contact_nts = sorted(set(f"{base_atoms[j]['chain']}{base_atoms[j]['res']}{base_atoms[j]['comp']}"
                                  for i, j in np.argwhere(Db < 4.0)))
    n_base_contact_nt = len(base_contact_nts)

    # ---- register helper: map a DNA nucleotide to the 29-bp top position and tRNA position
    # top positions 1..29 = tRNA positions 20..48; bottom position q pairs top position 30-q
    def nt_positions(chain, res):
        """Return (top_pos, trna_pos, strand) for a DNA residue; None for RNA."""
        if c["kind"] == "RNA":
            return dict(top_pos=None, trna_pos=None, strand=None, partner=None)
        if chain == top_ch:
            top_pos = int(res)
            partner = 30 - top_pos
            strand = "top"
        else:
            partner = int(res)  # bottom pos
            top_pos = 30 - int(res)
            strand = "bottom"
        return dict(top_pos=int(top_pos), trna_pos=int(top_pos) + 19, strand=strand, partner=int(partner))

    # ---- catalytic residues geometry (D22/Q35/K37 + D17/D26)
    CAT = [22, 35, 37]
    ACID = [17, 26]

    def res_to_na(res):
        idx = [i for i, a in enumerate(A) if a["res"] == res]
        sub = D[idx]
        k = np.unravel_index(int(sub.argmin()), sub.shape)
        ai = idx[k[0]]
        nj = k[1]
        a2 = NA_atoms[nj]
        out = dict(min=round(float(sub.min()), 2), na_chain=a2["chain"], na_res=int(a2["res"]),
                   na_comp=a2["comp"], na_atom=a2["atom"], protein_atom=A[ai]["atom"])
        # phosphate-only
        pidx = [k for k, a in enumerate(NA_atoms) if a["atom"] in PHOSPHATE]
        if pidx:
            subp = D[idx][:, pidx]
            kp = np.unravel_index(int(subp.argmin()), subp.shape)
            n2 = NA_atoms[pidx[kp[1]]]
            out["phosphate_min"] = round(float(subp.min()), 2)
            out["phosphate_chain"] = n2["chain"]
            out["phosphate_res"] = int(n2["res"])
            out["phosphate_comp"] = n2["comp"]
            out["phosphate_atom"] = n2["atom"]
            out.update({"phosphate_" + k2: v for k2, v in nt_positions(n2["chain"], n2["res"]).items()})
        # base-only
        bidx = [k for k, a in enumerate(NA_atoms) if a["atom"] not in BACKBONE]
        if bidx:
            subb = D[idx][:, bidx]
            kb = np.unravel_index(int(subb.argmin()), subb.shape)
            n3 = NA_atoms[bidx[kb[1]]]
            out["base_min"] = round(float(subb.min()), 2)
            out["base_chain"] = n3["chain"]
            out["base_res"] = int(n3["res"])
            out["base_comp"] = n3["comp"]
            out["base_atom"] = n3["atom"]
        out.update({"protein_" + k2: v for k2, v in nt_positions(a2["chain"], a2["res"]).items()})
        return out

    cat_names = {22: "D22", 35: "Q35", 37: "K37", 17: "D17", 26: "D26"}
    cat_geom = {cat_names[r]: res_to_na(r) for r in CAT + ACID}

    # nearest DNA phosphate for the catalytic triad (min over D22/Q35/K37)
    triad_phos = min([cat_geom[cat_names[r]]["phosphate_min"] for r in CAT])
    triad_phos_entry = min([cat_geom[cat_names[r]] for r in CAT], key=lambda x: x["phosphate_min"])

    # distance from catalytic triad (D22/Q35/K37) to the modelled 36/37 junction phosphate.
    # The 36/37 step is the phosphodiester between top 17 and top 18 (top p = tRNA p+19).
    # Each nucleotide's P is its 5'-phosphate: on the top strand that is top 18 P; on the
    # antiparallel bottom strand (bottom q pairs top 30-q) the SAME step is bottom 13 P
    # (bottom 13 pairs top 17; its 5'-phosphate links bottom 13 to bottom 12 = pairs top 18).
    # v1.2.0 correction: earlier builds used bottom 12 P (the bottom 12|11 step, pairing
    # top 18|19), one nucleotide off in 5'-phosphate orientation.
    junction = None
    if c["kind"] != "RNA":
        jp_cand_atoms = {
            "top18_P": [a for a in NA_atoms if a["atom"] == "P" and a["chain"] == top_ch and int(a["res"]) == 18],
            "bottom13_P": [a for a in NA_atoms if a["atom"] == "P" and a["chain"] == bot_ch and int(a["res"]) == 13],
        }
        jp_atoms = jp_cand_atoms["top18_P"] + jp_cand_atoms["bottom13_P"]
        Xj = coords(jp_atoms)
        Xtri = coords([A[i] for i in range(len(A)) if A[i]["res"] in CAT])
        Dj = dmat(Xtri, Xj)
        kj = np.unravel_index(int(Dj.argmin()), Dj.shape)
        cat_for_j = [A[i] for i in range(len(A)) if A[i]["res"] in CAT][kj[0]]
        jj = jp_atoms[kj[1]]
        cand_d = {k: round(float(dmat(Xtri, coords(v)).min()), 2) for k, v in jp_cand_atoms.items()}
        min_candidate = "top18_P" if (jj["chain"] == top_ch and int(jj["res"]) == 18) else "bottom13_P"
        junction = dict(cat_triad_to_junction_phosphate=round(float(Dj.min()), 2),
                        protein_res=int(cat_for_j["res"]), protein_atom=cat_for_j["atom"],
                        junction_chain=jj["chain"], junction_res=int(jj["res"]), junction_atom=jj["atom"],
                        junction_min_candidate=min_candidate,
                        junction_candidate_distances=cand_d)

    # ---- Mg geometry
    mg_info = None
    if c["mg"]:
        mg = by_chain[c["mg"]][0]
        M = np.array([mg["x"], mg["y"], mg["z"]])
        Xall = coords(atoms)
        d_all = np.sqrt(((Xall - M) ** 2).sum(1))
        # protein coordination shell < 3.0 A
        shell = []
        for i, a in enumerate(atoms):
            if a["chain"] == "A" and d_all[i] < 3.0:
                shell.append(dict(res=int(a["res"]), aa=a["comp"], atom=a["atom"], dist=round(float(d_all[i]), 2)))
        shell.sort(key=lambda x: x["dist"])
        # DNA coordination shell < 4.5 A
        dna_shell = []
        for i, a in enumerate(atoms):
            if a["chain"] in (top_ch, bot_ch) and d_all[i] < 4.5:
                dna_shell.append(dict(chain=a["chain"], res=int(a["res"]), comp=a["comp"], atom=a["atom"],
                                      dist=round(float(d_all[i]), 2)))
        dna_shell.sort(key=lambda x: x["dist"])

        def mg_to(res_num, atom_name=None):
            sel = [a for a in A if a["res"] == res_num and (atom_name is None or a["atom"] == atom_name)]
            if not sel:
                return None
            X = coords(sel)
            dd = np.sqrt(((X - M) ** 2).sum(1))
            k = int(dd.argmin())
            return round(float(dd[k]), 2), sel[k]["atom"]

        d_cat = {}
        for r in CAT + ACID:
            v = mg_to(r)
            d_cat[f"D{r}"] = dict(min=v[0], protein_atom=v[1])
        d_V36_O = mg_to(36, "O")
        # DNA phosphate
        dna_phos_atoms = [a for a in NA_atoms if a["atom"] in PHOSPHATE]
        Xp = coords(dna_phos_atoms)
        dp = np.sqrt(((Xp - M) ** 2).sum(1))
        kp = int(dp.argmin())
        pbest = dna_phos_atoms[kp]
        d_dna_phos = round(float(dp[kp]), 2)
        # DNA any atom and base
        dna_d = dmat(XN, M[None, :])[:, 0]
        kany = int(dna_d.argmin())
        anybest = NA_atoms[kany]
        d_dna_any = round(float(dna_d[kany]), 2)
        db = dmat(Xb, M[None, :])[:, 0]
        kb = int(db.argmin())
        bestb = base_atoms[kb]
        d_dna_base = round(float(db[kb]), 2)

        phos_pos = nt_positions(pbest["chain"], pbest["res"])
        # distance to junction phosphate (top 18 P and bottom 13 P; see junction comment above)
        mg_junction = None
        if junction is not None:
            jp_cand_atoms_mg = {
                "top18_P": [a for a in NA_atoms if a["atom"] == "P" and a["chain"] == top_ch and int(a["res"]) == 18],
                "bottom13_P": [a for a in NA_atoms if a["atom"] == "P" and a["chain"] == bot_ch and int(a["res"]) == 13],
            }
            jp_atoms = jp_cand_atoms_mg["top18_P"] + jp_cand_atoms_mg["bottom13_P"]
            Xj = coords(jp_atoms)
            djj = np.sqrt(((Xj - M) ** 2).sum(1))
            kj = int(djj.argmin())
            mg_cand_d = {k: round(float(np.sqrt(((coords(v) - M) ** 2).sum(1)).min()), 2)
                         for k, v in jp_cand_atoms_mg.items()}
            mg_junction = dict(mg_to_junction_phosphate=round(float(djj[kj]), 2),
                               chain=jp_atoms[kj]["chain"], res=int(jp_atoms[kj]["res"]),
                               min_candidate=("top18_P" if (jp_atoms[kj]["chain"] == top_ch and int(jp_atoms[kj]["res"]) == 18) else "bottom13_P"),
                               candidate_distances=mg_cand_d)
        # bridge definition (v1.2.0 fix): Mg <= 2.6 A from a D22/Q35/K37 atom or the V36 O atom
        # AND <= 3.8 A from a DNA phosphate (2OST Ca-O distances are 2.26-2.40 A).  Earlier code
        # inherited the 3.0 A coordination-shell cutoff on the protein side while the text
        # stated 2.6 A; the protein side is now evaluated directly at <= 2.6 A.
        triad_v36_d = []
        for a in A:
            if a["res"] in CAT or (a["res"] == 36 and a["atom"] == "O"):
                dd = float(np.sqrt(((coords([a]) - M) ** 2).sum()))
                triad_v36_d.append(dict(res=int(a["res"]), atom=a["atom"], dist=round(dd, 3)))
        triad_v36_d.sort(key=lambda x: x["dist"])
        d_min_triad_v36 = triad_v36_d[0]["dist"]
        prot_shell_2p6 = [x for x in triad_v36_d if x["dist"] <= 2.6]
        bridge = bool(len(prot_shell_2p6) >= 1 and d_dna_phos <= 3.8)
        bridge_by_phos_threshold = {f"{thr:.1f}": bool(len(prot_shell_2p6) >= 1 and d_dna_phos <= thr)
                                    for thr in (3.8, 3.5, 3.2, 3.0)}
        mg_info = dict(
            mg_plddt=round(float(mg["plddt"]), 2),
            mg_chain=c["mg"],
            protein_shell_lt3A=shell,
            dna_shell_lt4p5A=dna_shell,
            d_D22=d_cat["D22"], d_Q35=d_cat["D35"], d_K37=d_cat["D37"],
            d_D17=d_cat["D17"], d_D26=d_cat["D26"], d_V36_O=dict(min=d_V36_O[0], atom=d_V36_O[1]) if d_V36_O else None,
            d_min_protein=round(float(min(x["dist"] for x in shell)), 2) if shell else None,
            d_DNA_phosphate=d_dna_phos,
            DNA_phosphate_nt=dict(chain=pbest["chain"], res=int(pbest["res"]), comp=pbest["comp"],
                                  atom=pbest["atom"], **phos_pos),
            d_DNA_any=d_dna_any,
            DNA_any_nt=dict(chain=anybest["chain"], res=int(anybest["res"]), comp=anybest["comp"], atom=anybest["atom"]),
            d_DNA_base=d_dna_base,
            DNA_base_nt=dict(chain=bestb["chain"], res=int(bestb["res"]), comp=bestb["comp"], atom=bestb["atom"]),
            catalytic_shell_residues=sorted(set(x["res"] for x in triad_v36_d if x["dist"] <= 2.6)),
            d_min_triad_V36O=round(float(d_min_triad_v36), 2),
            triad_V36O_atoms_le_2p6A=prot_shell_2p6,
            bridge_protein_threshold_A=2.6,
            bridge_phosphate_threshold_A=3.8,
            bridge_by_phos_threshold=bridge_by_phos_threshold,
            mg_junction=mg_junction,
            bridge=bridge,
        )

    # ------------------------------------------------------------------ assemble row
    row = dict(
        condition=cond, short=c["short"], model=m, seed=c["seed"], job_name=c["job"],
        kind=c["kind"], label=c["label"],
        n_models_condition=5,
        iptm=float(s["iptm"]), ptm=float(s["ptm"]), ranking_score=float(s.get("ranking_score")),
        has_clash=float(s["has_clash"]), fraction_disordered=float(s.get("fraction_disordered", 0.0)),
        chain_ids=list(s["chain_ids"]), output_chain_order_by_id=output_order_by_id,
        input_chain_order=input_order, chain_order_rearranged=bool(rearranged),
        chain_map={ch: chain_to_role[ch] for ch in out_chain_ids},
        seqs_from_cif=seqs,
        token_counts=token_counts, atom_counts=atom_counts_fd,
        chain_iptm=chain_iptm, chain_ptm=chain_ptm,
        pair_iptm_A_top=pair_iptm(prot, top_ch) if top_ch else None,
        pair_iptm_A_bottom=pair_iptm(prot, bot_ch) if bot_ch else None,
        pair_iptm_A_RNA=pair_iptm(prot, c["rna"]) if c["kind"] == "RNA" else None,
        pair_iptm_A_NA_mean=(round(float(np.mean([pair_iptm(prot, ch) for ch in na_chains])), 3)),
        pair_iptm_NA_duplex=pair_iptm(top_ch, bot_ch) if top_ch else None,
        pair_iptm_A_MG=pair_iptm(prot, c["mg"]) if c["mg"] else None,
        pair_iptm_MG_top=pair_iptm(c["mg"], top_ch) if c["mg"] else None,
        pair_iptm_MG_bottom=pair_iptm(c["mg"], bot_ch) if c["mg"] else None,
        pae_min_A_to_NA=pae_A_to_NA, pae_min_NA_to_A=pae_NA_to_A,
        pae_median_A_to_NA=pae_median_A_to_NA, pae_median_NA_to_A=pae_median_NA_to_A,
        pae_min_A_to_NA_summary_crosscheck=summary_A_to_NA,
        pae_min_A_to_top=pair_pae_sum(prot, top_ch) if top_ch else None,
        pae_min_A_to_bottom=pair_pae_sum(prot, bot_ch) if bot_ch else None,
        pae_min_top_to_A=pair_pae_sum(top_ch, prot) if top_ch else None,
        pae_min_bottom_to_A=pair_pae_sum(bot_ch, prot) if bot_ch else None,
        pae_min_A_to_RNA=pair_pae_sum(prot, c["rna"]) if c["kind"] == "RNA" else None,
        pae_min_RNA_to_A=pair_pae_sum(c["rna"], prot) if c["kind"] == "RNA" else None,
        pae_min_A_to_MG=pair_pae_sum(prot, c["mg"]) if c["mg"] else None,
        pae_min_MG_to_A=pair_pae_sum(c["mg"], prot) if c["mg"] else None,
        pae_min_MG_to_top=pair_pae_sum(c["mg"], top_ch) if c["mg"] else None,
        pae_min_MG_to_bottom=pair_pae_sum(c["mg"], bot_ch) if c["mg"] else None,
        plddt_A_all=plddt_A_all, plddt_A_CA=plddt_A_CA, plddt_NA=plddt_NA,
        plddt_NA_top=plddt_top, plddt_NA_bottom=plddt_bottom, plddt_MG=plddt_MG,
        contacts_lt4=n_lt4, contacts_lt2=n_lt2, contacts_lt15=n_lt15,
        min_atom_dist=min_dist, min_pair=min_pair,
        n_contact_res=n_contact_res, contact_res=contact_res,
        n_contact_nt=n_contact_nt, contact_nts=contact_nt_keys,
        base_contacts_lt4=base_contacts_lt4, min_base_dist=min_base_dist,
        n_base_contact_nt=n_base_contact_nt, base_contact_nts=base_contact_nts,
        sub2_pairs=sub2_pairs,
        catalytic=cat_geom,
        catalytic_triad_min_DNA=round(float(min(cat_geom[cat_names[r]]["min"] for r in CAT)), 2),
        catalytic_triad_min_phosphate=round(float(triad_phos), 2),
        junction=junction,
        mg=mg_info,
        token_counts_n=sum(token_counts.values()),
    )
    prof = dict(plddt=prof_plddt, min_dist_na=prof_mindist, min_dist_na_raw=prof_mindist_raw)
    return row, prof


def rng(v):
    v = [x for x in v if x is not None]
    if not v:
        return None
    return [round(float(min(v)), 3), round(float(max(v)), 3)]


def rnd_mean(v):
    v = [x for x in v if x is not None]
    if not v:
        return None
    return round(float(np.mean(v)), 3)


METRICS = [
    "iptm", "ptm", "ranking_score",
    "pair_iptm_A_top", "pair_iptm_A_bottom", "pair_iptm_A_RNA", "pair_iptm_A_NA_mean",
    "pair_iptm_NA_duplex", "pair_iptm_A_MG", "pair_iptm_MG_top", "pair_iptm_MG_bottom",
    "pae_min_A_to_NA", "pae_min_NA_to_A", "pae_median_A_to_NA", "pae_median_NA_to_A",
    "pae_min_A_to_top", "pae_min_A_to_bottom",
    "pae_min_top_to_A", "pae_min_bottom_to_A", "pae_min_A_to_MG", "pae_min_MG_to_A",
    "plddt_A_all", "plddt_A_CA", "plddt_NA", "plddt_NA_top", "plddt_NA_bottom", "plddt_MG",
    "contacts_lt4", "contacts_lt2", "contacts_lt15", "min_atom_dist", "n_contact_res", "n_contact_nt",
    "base_contacts_lt4", "min_base_dist", "n_base_contact_nt",
    "catalytic_triad_min_DNA", "catalytic_triad_min_phosphate",
]
CAT_METRICS = ["D22", "Q35", "K37", "D17", "D26"]


def condition_summary(rows):
    out = {}
    for cond in ORDER:
        rr = [r for r in rows if r["condition"] == cond]
        s = {"n_models": len(rr), "ranges": {}, "means": {}}

        def put(key, vals):
            vals = [v for v in vals if v is not None]
            if not vals:
                s["ranges"][key] = None
                s["means"][key] = None
                return
            s["ranges"][key] = rng(vals)
            s["means"][key] = round(float(np.mean(vals)), 3)

        for k in METRICS:
            put(k, [r.get(k) for r in rr])
        for ck in CAT_METRICS:
            put(f"catalytic_min_{ck}", [r["catalytic"][ck]["min"] for r in rr])
            put(f"catalytic_phosphate_min_{ck}", [r["catalytic"][ck]["phosphate_min"] for r in rr])
        if CONDITIONS[cond]["kind"] != "RNA":
            put("junction_cat_triad_distance", [r["junction"]["cat_triad_to_junction_phosphate"] for r in rr])
        if cond in ("dsdna29_native_mg", "dsdna29_shuffled_mg"):
            put("mg_D22", [r["mg"]["d_D22"]["min"] for r in rr])
            put("mg_Q35", [r["mg"]["d_Q35"]["min"] for r in rr])
            put("mg_K37", [r["mg"]["d_K37"]["min"] for r in rr])
            put("mg_V36_O", [r["mg"]["d_V36_O"]["min"] for r in rr])
            put("mg_D17", [r["mg"]["d_D17"]["min"] for r in rr])
            put("mg_D26", [r["mg"]["d_D26"]["min"] for r in rr])
            put("mg_min_protein", [r["mg"]["d_min_protein"] for r in rr])
            put("mg_DNA_phosphate", [r["mg"]["d_DNA_phosphate"] for r in rr])
            put("mg_DNA_any", [r["mg"]["d_DNA_any"] for r in rr])
            put("mg_DNA_base", [r["mg"]["d_DNA_base"] for r in rr])
            put("mg_plddt", [r["mg"]["mg_plddt"] for r in rr])
            put("mg_to_junction_phosphate", [r["mg"]["mg_junction"]["mg_to_junction_phosphate"] for r in rr])
            s["bridge_count"] = int(sum(1 for r in rr if r["mg"]["bridge"]))
            s["shell_residues_union"] = sorted(set((x["res"], x["atom"]) for r in rr for x in r["mg"]["protein_shell_lt3A"]))
            s["DNA_phosphate_nt_by_model"] = [
                f"{r['mg']['DNA_phosphate_nt']['comp']}{r['mg']['DNA_phosphate_nt']['chain']}{r['mg']['DNA_phosphate_nt']['res']}"
                f"@{r['mg']['DNA_phosphate_nt']['atom']}"
                f" (top {r['mg']['DNA_phosphate_nt']['top_pos']} / tRNA {r['mg']['DNA_phosphate_nt']['trna_pos']})"
                for r in rr]
        s["contact_res_union"] = sorted(set(x for r in rr for x in r["contact_res"]))
        s["contact_res_core_all5"] = sorted(set.intersection(*[set(r["contact_res"]) for r in rr]))
        s["sub2_model_count"] = int(sum(1 for r in rr if r["contacts_lt2"] > 0))
        s["sub2_pair_total"] = int(sum(r["contacts_lt2"] for r in rr))
        s["models_min_lt2"] = [r["model"] for r in rr if r["min_atom_dist"] < 2.0]
        s["models_min_lt1_5"] = [r["model"] for r in rr if r["min_atom_dist"] < 1.5]
        s["models_has_clash_nonzero"] = [r["model"] for r in rr if r["has_clash"] != 0.0]
        out[cond] = s
    return out


# direction: +1 = higher is better; -1 = lower is better; 0 = descriptive only
DIRECTION = {
    "iptm": 1, "ptm": 1, "ranking_score": 1,
    "pair_iptm_A_top": 1, "pair_iptm_A_bottom": 1, "pair_iptm_A_RNA": 1, "pair_iptm_A_NA_mean": 1,
    "pair_iptm_NA_duplex": 1, "pair_iptm_A_MG": 1,
    "pae_min_A_to_NA": -1, "pae_min_NA_to_A": -1,
    "plddt_A_all": 1, "plddt_A_CA": 1, "plddt_NA": 1,
    "contacts_lt4": 1, "contacts_lt2": -1, "min_atom_dist": 1,
    "base_contacts_lt4": 1, "min_base_dist": 1,
    "catalytic_triad_min_DNA": -1, "catalytic_triad_min_phosphate": -1,
    "mg_DNA_phosphate": -1,
}


def compare(rows, a, b, metrics=None):
    """Compare condition a vs b over 5 models each (unpaired; different seeds)."""
    metrics = metrics or METRICS
    ra = [r for r in rows if r["condition"] == a]
    rb = [r for r in rows if r["condition"] == b]
    out = {"condition_a": a, "condition_b": b}
    for k in metrics:
        va = [r.get(k) for r in ra if r.get(k) is not None]
        vb = [r.get(k) for r in rb if r.get(k) is not None]
        if not va or not vb or len(va) != 5 or len(vb) != 5:
            continue
        ma, mb = float(np.mean(va)), float(np.mean(vb))
        sep = (min(va) > max(vb)) or (max(va) < min(vb))
        # pairwise count: all 25 cross pairs
        n_a_gt_b = int(sum(1 for x in va for y in vb if x > y))
        n_a_lt_b = int(sum(1 for x in va for y in vb if x < y))
        item = dict(mean_a=round(ma, 3), mean_b=round(mb, 3),
                    range_a=[round(float(min(va)), 3), round(float(max(va)), 3)],
                    range_b=[round(float(min(vb)), 3), round(float(max(vb)), 3)],
                    higher_mean=("a" if ma > mb else ("b" if mb > ma else "tie")),
                    complete_separation=bool(sep),
                    n_cross_pairs_a_gt_b=n_a_gt_b, n_cross_pairs_total=25,
                    a_range_outside_b=bool(sep and (min(va) > max(vb))),
                    b_range_outside_a=bool(sep and (max(va) < min(vb))))
        d = DIRECTION.get(k)
        if d is not None:
            item["direction"] = d
            item["a_better_in_n_of_25_pairs"] = int(n_a_gt_b if d > 0 else n_a_lt_b)
        out[k] = item
    out["exact_permutation_p_one_sided_if_complete_separation"] = round(1 / 252, 5)
    out["exact_permutation_p_two_sided_if_complete_separation"] = round(2 / 252, 5)
    out["note"] = "5 models per condition share one seed per job; models are pseudo-replicates, not biological replicates"
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--af3-root", default=os.path.join(os.path.dirname(os.path.dirname(PKG)),
                                                       "research", "conjecture-202"))
    args = ap.parse_args()
    af3_root = os.path.abspath(args.af3_root)
    assert os.path.isdir(af3_root), af3_root

    input_checks = verify_inputs(af3_root)

    # templates check across all 35 CIFs and output dirs
    template_dirs = [cond for cond in ORDER if os.path.isdir(os.path.join(af3_root, CONDITIONS[cond]["dir"], "templates"))]
    ma_rows = {}
    cif_files = []
    for cond in ORDER:
        c = CONDITIONS[cond]
        for m in range(5):
            p = os.path.join(af3_root, c["dir"], f"{c['stem']}_model_{m}.cif")
            cif_files.append(p)
            ma_rows[f"{cond}_m{m}"] = sum(1 for l in open(p).read().splitlines() if "_ma_template" in l)
    assert len(template_dirs) == 0 and sum(ma_rows.values()) == 0 and len(cif_files) == 35

    rows, profiles = [], {cond: {"plddt": [], "min_dist_na": [], "min_dist_na_raw": []} for cond in ORDER}
    for cond in ORDER:
        for m in range(5):
            row, prof = analyze_model(af3_root, cond, m)
            rows.append(row)
            profiles[cond]["plddt"].append(prof["plddt"])
            profiles[cond]["min_dist_na"].append(prof["min_dist_na"])
            profiles[cond]["min_dist_na_raw"].append(prof["min_dist_na_raw"])
    assert len(rows) == 35

    # chain rearrangement summary
    rearranged = {}
    for cond in ORDER:
        rr = [r for r in rows if r["condition"] == cond]
        rearranged[cond] = dict(
            input_chain_order=rr[0]["input_chain_order"],
            output_chain_order_by_id=rr[0]["output_chain_order_by_id"],
            chain_map=rr[0]["chain_map"],
            all_5_models_identical=bool(len(set(json.dumps(r["chain_map"], sort_keys=True) for r in rr)) == 1),
            rearranged=bool(rr[0]["chain_order_rearranged"]))

    summaries = condition_summary(rows)

    # residue profiles: condition means across 5 models
    res_profiles = {}
    for cond in ORDER:
        P = np.array(profiles[cond]["plddt"])
        Dp = np.array(profiles[cond]["min_dist_na"])
        Dp_raw = np.array(profiles[cond]["min_dist_na_raw"])
        # v1.2.0 fix: contact frequencies compare UNROUNDED per-residue distances with the
        # thresholds (v1.1.0 thresholded the 2-decimal rounded minima, which misclassified
        # e.g. shuffled res108 3.9975 A as 4.00 and res98 1.9967 A as 2.00).
        res_profiles[cond] = dict(
            plddt_mean=[round(float(x), 2) for x in P.mean(0)],
            plddt_min=[round(float(x), 2) for x in P.min(0)],
            plddt_max=[round(float(x), 2) for x in P.max(0)],
            min_dist_na_mean=[round(float(x), 2) for x in Dp.mean(0)],
            contact_freq_lt4=[round(float(x), 2) for x in (Dp_raw < 4.0).mean(0)],
            contact_freq_lt2=[round(float(x), 2) for x in (Dp_raw < 2.0).mean(0)],
        )

    # comparisons
    compare_metrics = ["iptm", "ptm", "ranking_score", "pair_iptm_A_NA_mean", "pair_iptm_A_top",
                       "pair_iptm_A_bottom", "pair_iptm_NA_duplex", "pair_iptm_A_MG",
                       "pae_min_A_to_NA", "pae_min_NA_to_A", "pae_median_A_to_NA", "pae_median_NA_to_A",
    "pae_min_A_to_top", "pae_min_A_to_bottom",
                       "pae_min_A_to_MG", "plddt_A_all", "plddt_A_CA", "plddt_NA",
                       "contacts_lt4", "contacts_lt2", "min_atom_dist",
                       "base_contacts_lt4", "min_base_dist",
                       "catalytic_triad_min_DNA", "catalytic_triad_min_phosphate"]
    comparisons = {
        "trna73_vs_pretrna536": compare(rows, "trna73_native", "pretrna536_native", compare_metrics),
        "trna73_vs_dsdna29_native": compare(rows, "trna73_native", "dsdna29_native", compare_metrics),
        "pretrna536_vs_dsdna29_native": compare(rows, "pretrna536_native", "dsdna29_native", compare_metrics),
        "2ostref_vs_dsdna29_native": compare(rows, "dsdna29_2ostref", "dsdna29_native", compare_metrics),
        "2ostref_vs_dsdna29_shuffled": compare(rows, "dsdna29_2ostref", "dsdna29_shuffled", compare_metrics),
        "noMg_native_vs_shuffled": compare(rows, "dsdna29_native", "dsdna29_shuffled", compare_metrics),
        "Mg_native_vs_shuffled": compare(rows, "dsdna29_native_mg", "dsdna29_shuffled_mg", compare_metrics),
        "native_noMg_vs_Mg": compare(rows, "dsdna29_native", "dsdna29_native_mg", compare_metrics),
        "shuffled_noMg_vs_Mg": compare(rows, "dsdna29_shuffled", "dsdna29_shuffled_mg", compare_metrics),
        "native_noMg_vs_shuffled_Mg": compare(rows, "dsdna29_native", "dsdna29_shuffled_mg", compare_metrics),
    }
    # ---- ranking_score reproduction check (v1.2.0: exact counts replace "35/35 to rounding")
    rs_rows = []
    for r in rows:
        calc = 0.8 * r["iptm"] + 0.2 * r["ptm"] + 0.5 * r["fraction_disordered"] - 100.0 * r["has_clash"]
        stored = r["ranking_score"]
        rs_rows.append(dict(condition=r["condition"], short=r["short"], model=r["model"],
                            calc=round(calc, 6), stored=stored, residual=round(calc - stored, 6),
                            exact_match=bool(round(calc, 6) == round(stored, 6)),
                            match_2dp=bool(round(calc, 2) == round(stored, 2))))
    rs_resid = [abs(x["residual"]) for x in rs_rows]
    rs_imax = int(np.argmax(rs_resid))
    ranking_score_check = dict(
        formula="0.8*ipTM + 0.2*pTM + 0.5*fraction_disordered - 100*has_clash",
        note="calc uses the stored 2-decimal ipTM/pTM values; exact = equal at 6 decimals; "
             "2dp = equal after rounding to 2 decimals; residuals are explained by 2-decimal input/output rounding "
             "(up to 0.005 from rounded ipTM/pTM alone)",
        n_models=len(rs_rows), n_exact=sum(1 for x in rs_rows if x["exact_match"]),
        n_match_2dp=sum(1 for x in rs_rows if x["match_2dp"]),
        n_mismatch=sum(1 for x in rs_rows if not x["match_2dp"]),
        mean_abs_residual=round(float(np.mean(rs_resid)), 6),
        max_abs_residual=round(float(rs_resid[rs_imax]), 6),
        max_residual_model=f"{rs_rows[rs_imax]['condition']}_m{rs_rows[rs_imax]['model']}",
        max_residual_calc=rs_rows[rs_imax]["calc"], max_residual_stored=rs_rows[rs_imax]["stored"],
        mismatches=[x for x in rs_rows if not x["match_2dp"]],
        per_model=rs_rows,
    )

    # ---- shuffle-vs-native cross-pair tallies for both Mg states (v1.2.0; F2)
    def cross_tally(a, b, key):
        va = [r[key] for r in rows if r["condition"] == a]
        vb = [r[key] for r in rows if r["condition"] == b]
        b_gt_a = int(sum(1 for x in vb for y in va if x > y))
        a_gt_b = int(sum(1 for x in va for y in vb if x > y))
        return dict(b_gt_a=b_gt_a, a_gt_b=a_gt_b, ties=25 - b_gt_a - a_gt_b, of=25)
    pair_metrics = ["iptm", "ptm", "ranking_score", "pair_iptm_A_NA_mean", "plddt_A_all", "plddt_A_CA",
                    "plddt_NA", "pae_min_A_to_NA", "pae_median_A_to_NA", "contacts_lt4", "contacts_lt2",
                    "base_contacts_lt4", "min_atom_dist", "catalytic_triad_min_DNA"]
    shuffle_vs_native_cross_pairs = dict(
        note="a = native condition, b = shuffled condition; b_gt_a = number of the 25 cross pairs "
             "(5 shuffled models x 5 native models) in which the shuffled value exceeds the native value "
             "(for PAE lower is the better direction); ties are counted separately. noMg: a=dsdna29_native, "
             "b=dsdna29_shuffled; Mg: a=dsdna29_native_mg, b=dsdna29_shuffled_mg",
        metrics=pair_metrics,
        noMg={k: cross_tally("dsdna29_native", "dsdna29_shuffled", k) for k in pair_metrics},
        Mg={k: cross_tally("dsdna29_native_mg", "dsdna29_shuffled_mg", k) for k in pair_metrics},
    )

    # Mg geometry comparison native_mg vs shuffled_mg
    mgcmp = {}
    for k, fn in [
        ("mg_D22", lambda r: r["mg"]["d_D22"]["min"]),
        ("mg_Q35", lambda r: r["mg"]["d_Q35"]["min"]),
        ("mg_K37", lambda r: r["mg"]["d_K37"]["min"]),
        ("mg_V36_O", lambda r: r["mg"]["d_V36_O"]["min"]),
        ("mg_DNA_phosphate", lambda r: r["mg"]["d_DNA_phosphate"]),
        ("mg_DNA_base", lambda r: r["mg"]["d_DNA_base"]),
        ("mg_to_junction_phosphate", lambda r: r["mg"]["mg_junction"]["mg_to_junction_phosphate"]),
        ("mg_plddt", lambda r: r["mg"]["mg_plddt"]),
    ]:
        va = [fn(r) for r in rows if r["condition"] == "dsdna29_native_mg"]
        vb = [fn(r) for r in rows if r["condition"] == "dsdna29_shuffled_mg"]
        mgcmp[k] = dict(native_mg_range=rng(va), shuffled_mg_range=rng(vb),
                        native_mg_mean=rnd_mean(va), shuffled_mg_mean=rnd_mean(vb))

    # ---- two-by-two factorial table
    def val(cond, k):
        return float(np.mean([r[k] for r in rows if r["condition"] == cond]))

    fac_metrics = ["iptm", "ptm", "pair_iptm_A_NA_mean", "pae_min_A_to_NA", "pae_min_NA_to_A",
                   "plddt_NA", "plddt_A_all", "contacts_lt4", "contacts_lt2", "min_atom_dist"]
    factorial = {}
    for k in fac_metrics:
        n, s = val("dsdna29_native", k), val("dsdna29_shuffled", k)
        nm, sm = val("dsdna29_native_mg", k), val("dsdna29_shuffled_mg", k)
        factorial[k] = dict(native=n, native_mg=nm, shuffled=s, shuffled_mg=sm,
                            mg_effect_native=round(nm - n, 3), mg_effect_shuffled=round(sm - s, 3),
                            sequence_effect_noMg=round(n - s, 3), sequence_effect_Mg=round(nm - sm, 3),
                            interaction=round((nm - n) - (sm - s), 3))

    # ---- clash analysis summary
    clash = dict(
        n_models=35, n_models_has_clash_0=sum(1 for r in rows if r["has_clash"] == 0.0),
        n_models_min_dist_lt2=sum(1 for r in rows if r["min_atom_dist"] < 2.0),
        n_models_min_dist_lt1_5=sum(1 for r in rows if r["min_atom_dist"] < 1.5),
        n_models_sub2_pairs_gt0=sum(1 for r in rows if r["contacts_lt2"] > 0),
        total_sub2_pairs=sum(r["contacts_lt2"] for r in rows),
        total_sub15_pairs=sum(r["contacts_lt15"] for r in rows),
        by_condition={cond: dict(
            n_models_has_clash_0=sum(1 for r in rows if r["condition"] == cond and r["has_clash"] == 0.0),
            n_models_min_dist_lt2=sum(1 for r in rows if r["condition"] == cond and r["min_atom_dist"] < 2.0),
            n_models_sub2_pairs_gt0=sum(1 for r in rows if r["condition"] == cond and r["contacts_lt2"] > 0),
            sub2_pairs_total=sum(r["contacts_lt2"] for r in rows if r["condition"] == cond),
            min_atom_dist_range=rng([r["min_atom_dist"] for r in rows if r["condition"] == cond]),
            sub2_pairs_range=rng([r["contacts_lt2"] for r in rows if r["condition"] == cond]),
            models=[dict(model=r["model"], min_atom_dist=r["min_atom_dist"], contacts_lt2=r["contacts_lt2"],
                         contacts_lt15=r["contacts_lt15"], has_clash=r["has_clash"],
                         min_pair=r["min_pair"]) for r in rows if r["condition"] == cond],
        ) for cond in ORDER},
        definition="heavy-atom protein-NA atom pairs within 2.0 A (AF3 summary has_clash is 0.0 for all 35 models)",
    )
    # ---- atom-class counts of the 117 sub-2.0 A pairs (v1.2.0 fix: thymine C7 methyl is a base atom, not sugar)
    atom_class_counts = {"phosphate": 0, "sugar": 0, "base": 0}
    for r in rows:
        for p in r["sub2_pairs"]:
            a = p["na_atom"]
            if a in PHOSPHATE:
                atom_class_counts["phosphate"] += 1
            elif "'" in a:
                atom_class_counts["sugar"] += 1
            else:
                atom_class_counts["base"] += 1
    atom_class_counts["total"] = sum(v for k, v in atom_class_counts.items() if k != "total")
    assert atom_class_counts["total"] == 117, atom_class_counts
    clash["atom_class_counts"] = atom_class_counts
    clash["atom_class_rule"] = {
        "phosphate": "P, OP1, OP2, OP3",
        "sugar": "atoms with a prime mark (O2', O3', ...); thymine C7 methyl is NOT sugar",
        "base": "all other nucleobase atoms, including thymine C7 methyl",
        "v1.2.0_fix": "9 thymine C7-methyl pairs reclassified sugar -> base (sugar 24 -> 15; base 12 -> 21; phosphate 81 unchanged)",
    }

    # ---- Mg bridge phosphate-side threshold sensitivity (protein side <= 2.6 A fixed)
    bridge_sens = {}
    for thr in (3.8, 3.5, 3.2, 3.0):
        hits = []
        for r in rows:
            if r["mg"] and r["mg"]["d_min_triad_V36O"] <= 2.6 and r["mg"]["d_DNA_phosphate"] <= thr:
                hits.append(f"{r['condition']}_m{r['model']}")
        bridge_sens[f"<={thr:.1f}A"] = dict(models=int(len(hits)), of=10, which=hits)
    assert bridge_sens["<=3.8A"]["models"] == 10 and bridge_sens["<=3.5A"]["models"] == 9 \
        and bridge_sens["<=3.2A"]["models"] == 6 and bridge_sens["<=3.0A"]["models"] == 1, bridge_sens

    # ---- junction phosphate candidate check (v1.2.0: bottom 13 P replaces bottom 12 P)
    dna_j = {}
    mg_j = {}
    for cond in ORDER:
        if CONDITIONS[cond]["kind"] == "RNA":
            continue
        rr = [r for r in rows if r["condition"] == cond]
        dna_j[cond] = [r["junction"]["junction_min_candidate"] for r in rr]
        if CONDITIONS[cond]["mg"]:
            mg_j[cond] = [r["mg"]["mg_junction"]["min_candidate"] for r in rr]
    n_mg_top18 = sum(1 for cond, v in mg_j.items() for x in v if x == "top18_P")
    junction_definition = dict(
        rule="36/37 junction = phosphodiester step top 17|18 (top p = tRNA p+19). Each nucleotide's P is its "
             "5'-phosphate: top 18 P is the top-strand phosphate of that step; on the antiparallel bottom strand "
             "(bottom q pairs top 30-q) the same step is bottom 13 P (bottom 13 pairs top 17; its 5'-phosphate "
             "links bottom 13 to bottom 12, which pairs top 18).",
        candidates=["top 18 P", "bottom 13 P"],
        previous_v1_1_0_definition="top 18 P or bottom 12 P; bottom 12 P is the bottom 12|11 step (pairing top 18|19), "
                                   "one nucleotide off in 5'-phosphate orientation",
        dna_junction_min_candidate_by_condition=dna_j,
        mg_junction_min_candidate_by_condition=mg_j,
        mg_junction_top18_P_models=n_mg_top18,
        mg_junction_models_total=10,
        numeric_effect="the minimum stays on top 18 P in 25/25 DNA models (10/10 Mg2+ models); reported "
                       "junction distances are unchanged, but the candidate set is now correct",
    )

    # ---- phase1 reference block (copied snapshots)
    p1_dir = os.path.join(DATA, "phase1")
    phase1 = {}
    for fn, key in [("verification_summary.json", "verification_summary"),
                    ("inputs_validation.json", "inputs_validation"),
                    ("novelty_ledger.json", "novelty_ledger")]:
        p = os.path.join(p1_dir, fn)
        phase1[key] = json.load(open(p)) if os.path.isfile(p) else None

    verified = dict(
        update=UPDATE_TS,
        package="conj202-trna-endonuclease-audit",
        version="1.2.0",
        conjecture=dict(id="202", version=3, status="conjecture (Open)",
                        title="Some inserts in phage tRNA transcripts may be excised by a protein rather than a ribozyme",
                        url="https://conjectures.claude.com/genome-gazing/202",
                        content_sha256="16335696b592fbdb365ad7c9e4766ed5691da0277eb1d8e89615fc8d849ec7d8"),
        af3_design=dict(
            n_conditions=7, n_models_per_condition=5, n_models_total=35,
            all_useStructureTemplate_false=all(v["useStructureTemplate"] is False for v in input_checks.values()),
            n_template_dirs=len(template_dirs), ma_template_rows_total=int(sum(ma_rows.values())),
            ma_template_rows_by_model=ma_rows,
            conditions={cond: dict(dir=CONDITIONS[cond]["dir"], job=CONDITIONS[cond]["job"],
                                   seed=CONDITIONS[cond]["seed"], kind=CONDITIONS[cond]["kind"],
                                   label=CONDITIONS[cond]["label"],
                                   input_json=CONDITIONS[cond]["input_json"],
                                   output_chain_order_by_id=rearranged[cond]["output_chain_order_by_id"],
                                   input_chain_order=rearranged[cond]["input_chain_order"],
                                   chain_map=rearranged[cond]["chain_map"],
                                   rearranged=rearranged[cond]["rearranged"]) for cond in ORDER},
        ),
        input_checks=input_checks,
        chain_verification=dict(
            rule="every model: chain A CA-sequence == YP_009788421.1 (125 aa); NA chains P-sequence == job input "
                 "(RNA 73 nt; DNA top/bottom 29 nt); MG chain = 1 atom; token and atom counts asserted against full_data",
            n_models_verified=35, all_verified=True,
            rearrangement=rearranged,
            rearrangement_note="In the two Mg2+ jobs (seeds 202010, 202011) the submitted order was "
                               "protein, dna_top, dna_bottom, ion-MG (4 entities); the output mmCIF has "
                               "A = protein, B = MG, C = dna_top, D = dna_bottom. Non-Mg jobs keep "
                               "A = protein, B = dna_top, C = dna_bottom; the RNA job keeps A = protein, B = RNA.",
        ),
        models=rows,
        ranges_means=summaries,
        factorial_2x2=factorial,
        comparisons=comparisons,
        mg_geometry=dict(
            note="Mg2+ coordination in the 2 Mg2+ conditions (native_mg seed 202010, shuffled_mg seed 202011); "
                 "2OST reference (Ca2+ in I-Ssp6803I, chain A): D36 OD2-Ca 2.27 A, Q49 OE1-Ca 2.26 A, "
                 "V50 O-Ca 2.27 A, Ca-Y18 OP1 2.40 A, D36 OD1-OP1 2.90 A, Q49 OE1-OP1 3.23 A.",
            reference_2OST=dict(Ca_to_D36_OD2=2.27, Ca_to_Q49_OE1=2.26, Ca_to_V50_O=2.27,
                                Ca_to_Y18_OP1=2.40, D36_OD1_to_Y18_OP1=2.90, Q49_OE1_to_Y18_OP1=3.23,
                                K51_NZ_to_Y18_P=6.65, D8_OD1_to_Y18_P=8.31),
            bridge_definition=dict(protein_side="<= 2.6 A from any D22/Q35/K37 atom or the V36 O atom",
                                   phosphate_side="<= 3.8 A from any DNA phosphate atom (P/OP1/OP2/OP3)",
                                   note="v1.2.0 fix: earlier code applied the 3.0 A coordination-shell cutoff on the "
                                        "protein side although the text stated 2.6 A; all 10 Mg2+ models have their "
                                        "nearest D22/Q35/K37/V36-O atom at 2.11-2.20 A, so the 2.6 A definition is "
                                        "satisfied 10/10 and the bridge count is unchanged"),
            bridge_sensitivity_phosphate=bridge_sens,
            native_mg_vs_shuffled_mg=mgcmp,
            per_model={f"{r['condition']}_m{r['model']}": r["mg"] for r in rows if r["mg"]},
        ),
        junction_definition=junction_definition,
        ranking_score_check=ranking_score_check,
        shuffle_vs_native_cross_pairs=shuffle_vs_native_cross_pairs,
        clash_analysis=clash,
        residue_profiles=res_profiles,
        phase1=phase1,
        hashes=dict(
            input_files={v["condition"]: dict(file=v["input_file"], sha256=v["input_sha256"])
                         for v in input_checks.values()},
        ),
    )
    out_path = os.path.join(DATA, "verified_numbers.json")
    json.dump(verified, open(out_path, "w"), ensure_ascii=False, indent=1)
    print("wrote", out_path, os.path.getsize(out_path), "bytes")
    print("models:", len(rows), "| templates dirs:", len(template_dirs), "| _ma_template rows:", sum(ma_rows.values()))
    print("rearranged conditions:", [c for c in ORDER if rearranged[c]["rearranged"]])
    print("\n== ranges (iptm / PAE A->NA / PAE NA->A / plddt_NA / contacts<4 / min dist / contacts<2) ==")
    for cond in ORDER:
        s = summaries[cond]
        print(f"{cond:22s} ipTM {s['ranges']['iptm']}  PAE {s['ranges']['pae_min_A_to_NA']} / {s['ranges']['pae_min_NA_to_A']}"
              f"  pLDDT_NA {s['ranges']['plddt_NA']}  c<4 {s['ranges']['contacts_lt4']}  min {s['ranges']['min_atom_dist']}"
              f"  c<2 {s['ranges']['contacts_lt2']}  sub2 models {s['sub2_model_count']}/5 pairs {s['sub2_pair_total']}")
    print("\n== Mg geometry ==")
    for cond in ("dsdna29_native_mg", "dsdna29_shuffled_mg"):
        s = summaries[cond]
        for k in ("mg_D22", "mg_Q35", "mg_K37", "mg_V36_O", "mg_min_protein", "mg_DNA_phosphate", "mg_DNA_base",
                  "mg_to_junction_phosphate", "mg_plddt"):
            print(f"  {cond:22s} {k:24s} {s['ranges'][k]}  mean {s['means'].get(k)}")
        print("   bridge:", s["bridge_count"], "/5; phosphate nt:", s["DNA_phosphate_nt_by_model"])
        print("   shell residues:", s["shell_residues_union"])
    print("\n== key contrasts ==")
    for name in ("noMg_native_vs_shuffled", "Mg_native_vs_shuffled", "native_noMg_vs_Mg", "shuffled_noMg_vs_Mg",
                 "trna73_vs_dsdna29_native", "pretrna536_vs_dsdna29_native", "2ostref_vs_dsdna29_native"):
        c = comparisons[name]
        print(f"-- {name}")
        for k in ("iptm", "pae_min_A_to_NA", "pae_min_NA_to_A", "pae_median_A_to_NA", "pair_iptm_A_NA_mean", "contacts_lt4"):
            if k in c:
                d = c[k]
                print(f"   {k:20s} a {d['range_a']} (mean {d['mean_a']}) vs b {d['range_b']} (mean {d['mean_b']})"
                      f"  sep={d['complete_separation']}")
    print("\n== 2x2 factorial ==")
    for k, v in factorial.items():
        print(f"  {k:20s} N {v['native']:.3f} | N+Mg {v['native_mg']:.3f} | S {v['shuffled']:.3f} | S+Mg {v['shuffled_mg']:.3f}"
              f" | Mg eff N {v['mg_effect_native']:+.3f} S {v['mg_effect_shuffled']:+.3f} | interaction {v['interaction']:+.3f}")
    print("\n== clash ==")
    print(f"  has_clash==0: {clash['n_models_has_clash_0']}/35; min<2A: {clash['n_models_min_dist_lt2']}/35; "
          f"min<1.5A: {clash['n_models_min_dist_lt1_5']}/35; sub2 pairs total {clash['total_sub2_pairs']}")
    print("  by condition:", {k: (v["n_models_min_dist_lt2"], v["sub2_pairs_total"]) for k, v in clash["by_condition"].items()})


if __name__ == "__main__":
    main()
