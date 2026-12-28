#!/usr/bin/env python3
# 업데이트: 2026-12-28 22:05 KST
"""07_verify_package.py — verify the #202 local preprint package (v1.1.0 major revision).

Checks (no network, read-only except an optional --out JSON report):
  * required files exist; 4 figures (PNG 300 dpi + PDF); 7 input JSONs
  * data/verified_numbers.json internal consistency (7 conditions x 5 = 35 models, template-free,
    chain rearrangement 2 conditions, clash totals 29/35, 19/35, 117, 39) — numbers unchanged in v1.1.0
  * MANUSCRIPT_KO.pdf: pages, bytes, SHA-256, per-page update stamp, text margin check,
    glyph coverage per embedded font (0 missing), forbidden string / secret scan
  * v1.1.0 revision wording present (single-seed caveat, exploratory descriptive separation,
    has_clash global flag, ranking_score formula, inference-time template blocking) in MANUSCRIPT.md and PDF
  * text files: update stamp, forbidden degree/exaggeration string and prohibited-wording scan (0 hits), secret patterns (0 hits)
  * results/sha256_manifest.txt: every listed file matches its SHA-256 and the list covers all tracked files
  * git (if repo present): clean working tree, >= 2 commits, tracked file count

Usage:
  python3 scripts/07_verify_package.py [--out /path/outside/repo.json]
Exit code 0 if all checks pass, 1 otherwise.
"""
import argparse
import hashlib
import json
import os
import re
import subprocess
import sys

from fontTools.ttLib import TTFont

HERE = os.path.dirname(os.path.abspath(__file__))
PKG = os.path.dirname(HERE)
ROOT = os.path.dirname(os.path.dirname(PKG))
FONT_DIR = os.path.join(ROOT, "reports", "assets", "fonts")
UPDATE_TS = os.environ.get("CONJ202_UPDATE_TS") or "2026-12-28 22:05 KST"
STAMP = f"업데이트: {UPDATE_TS}"
VERSION = "1.1.0"

# built from code points / concatenation so that the literal strings never occur in this package
FORBIDDEN = ["Pharm\u002eD\u002e", "\uc138\uacc4 \ucd5c\ucd08", "\ucd5c\ucd08", "world" + chr(39) + "s first",
             "\ubaa8\uc21c", "contra" + "diction"]

REVISION_KEYWORDS = {
    "single_seed_caveat": ["\ub2e8\uc77c seed", "\uc2e4\uc9c8 n = 1"],
    "exploratory_descriptive": ["\ud0d0\uc0c9\uc801 \uae30\uc220\ud1b5\uacc4"],
    "global_clash_flag": ["\uc804\uc5ed \ucda9\ub3cc \uc784\uacc4\uce58"],
    "ranking_score_formula": ["0.8\u00b7ipTM + 0.2\u00b7pTM"],
    "template_blocking": ["MSA", "\ud559\uc2b5 \uae30\uc5b5"],
}
REVISION_KEYWORDS_EN = {
    "single_seed_caveat": ["Single-seed caveat", "effective n = 1 per condition"],
    "exploratory_descriptive": ["exploratory descriptive"],
    "global_clash_flag": ["global clash flag"],
    "ranking_score_formula": ["0.8\u00b7ipTM + 0.2\u00b7pTM"],
    "template_blocking": ["inference-time template blocking"],
}

REQUIRED = [
    "MANUSCRIPT.md", "MANUSCRIPT_KO.pdf", "README.md", "CITATION.cff", "LICENSE", "LICENSE-DATA",
    "NOTICE.md", "terms_of_use.md", ".gitignore", "requirements.txt",
    "data/verified_numbers.json",
    "data/phase1/verification_summary.json", "data/phase1/inputs_validation.json", "data/phase1/novelty_ledger.json",
    "docs/phase1-audit-2026-12-28.md",
    "inputs/README_inputs.md", "inputs/CONJ202_sequences.fasta",
    "inputs/af3_202_nuclease_tRNA73_native_notemplate.json",
    "inputs/af3_202_nuclease_pretRNA536_native_notemplate.json",
    "inputs/af3_202_nuclease_dsDNA29_native_notemplate.json",
    "inputs/af3_202_nuclease_dsDNA29_shuffled_notemplate.json",
    "inputs/af3_202_nuclease_dsDNA29_shuffled_MG_notemplate.json",
    "inputs/af3_202_nuclease_dsDNA29_native_MG_notemplate.json",
    "inputs/af3_202_nuclease_dsDNA29_2OSTref_notemplate.json",
    "scripts/01_analyze_af3_35models.py", "scripts/02_make_fig1_factorial.py", "scripts/03_make_fig2_mg.py",
    "scripts/04_make_fig3_clash.py", "scripts/05_make_fig4_residues.py", "scripts/06_build_ko_pdf.py",
    "scripts/07_verify_package.py", "scripts/08_write_manuscript_md.py", "scripts/README.md",
    "results/sha256_manifest.txt",
    "figures/fig1_factorial_iptm_pae.png", "figures/fig1_factorial_iptm_pae.pdf",
    "figures/fig2_mg_coordination.png", "figures/fig2_mg_coordination.pdf",
    "figures/fig3_clash_mismatch.png", "figures/fig3_clash_mismatch.pdf",
    "figures/fig4_residue_plddt_contacts.png", "figures/fig4_residue_plddt_contacts.pdf",
]

TEXT_FILES = ["MANUSCRIPT.md", "README.md", "NOTICE.md", "CITATION.cff", "LICENSE", "LICENSE-DATA",
              "terms_of_use.md", "inputs/README_inputs.md", "scripts/README.md", "scripts/07_verify_package.py",
              "scripts/01_analyze_af3_35models.py", "scripts/06_build_ko_pdf.py", "scripts/08_write_manuscript_md.py",
              "scripts/02_make_fig1_factorial.py", "scripts/03_make_fig2_mg.py", "scripts/04_make_fig3_clash.py",
              "scripts/05_make_fig4_residues.py", "requirements.txt", ".gitignore"]

SECRET_PATTERNS = {
    "github_token": r"\b(?:ghp|gho|ghu|ghs|ghr)_[A-Za-z0-9]{30,}\b|\bgithub_pat_[A-Za-z0-9_]{30,}\b",
    "openai_sk": r"\bsk-[A-Za-z0-9]{20,}\b",
    "slack_token": r"\bxox[baprs]-[A-Za-z0-9-]{10,}\b",
    "aws_key": r"\bAKIA[0-9A-Z]{16}\b",
    "zenodo_token": r"(?i)zenodo[_-]?token\s*[:=]\s*[A-Za-z0-9]{10,}",
    "phone_kr": r"(?:\+82[ -]?10[ -]?\d{3,4}[ -]?\d{4})|\b010[ -]?\d{4}[ -]?\d{4}\b",
    "email": r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}",
}


def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", default=None, help="optional path (outside the repo) to write the JSON report")
    args = ap.parse_args()

    report = {"package": PKG, "update": UPDATE_TS, "checks": {}, "ok": True}

    # ---------- required files
    missing = [p for p in REQUIRED if not os.path.isfile(os.path.join(PKG, p))]
    report["checks"]["required_files"] = {"n_required": len(REQUIRED), "missing": missing, "ok": not missing}
    if missing:
        report["ok"] = False

    # ---------- figures
    figs = {}
    try:
        from PIL import Image
        for name in ["fig1_factorial_iptm_pae", "fig2_mg_coordination", "fig3_clash_mismatch", "fig4_residue_plddt_contacts"]:
            p = os.path.join(PKG, "figures", name + ".png")
            im = Image.open(p)
            dpi = im.info.get("dpi", (0, 0))
            figs[name] = {"pixels": im.size, "dpi": [round(float(dpi[0]), 1), round(float(dpi[1]), 1)],
                          "bytes": os.path.getsize(p), "png_ok": im.format == "PNG" and round(float(dpi[0])) == 300,
                          "pdf_bytes": os.path.getsize(os.path.join(PKG, "figures", name + ".pdf"))}
        figs_ok = all(v["png_ok"] and v["pdf_bytes"] > 20000 for v in figs.values())
    except Exception as e:  # noqa
        figs_ok = False
        figs["error"] = repr(e)
    report["checks"]["figures"] = {"figures": figs, "ok": figs_ok}
    if not figs_ok:
        report["ok"] = False

    # ---------- verified_numbers.json
    D = json.load(open(os.path.join(PKG, "data", "verified_numbers.json")))
    n_models = len(D["models"])
    conds = sorted(set(m["condition"] for m in D["models"]))
    ma_rows = D["af3_design"]["ma_template_rows_total"]
    n_tdirs = D["af3_design"]["n_template_dirs"]
    all_tf = D["af3_design"]["all_useStructureTemplate_false"]
    clash = D["clash_analysis"]
    rearr = sorted(c for c, v in D["chain_verification"]["rearrangement"].items() if v.get("rearranged"))
    inputs_ok = all(v.get("packaged_input_identical") and v.get("useStructureTemplate") is False
                    and v.get("protein_equals_YP_009788421") and v.get("template_dir_present") is False
                    for v in D["input_checks"].values())
    json_ok = (n_models == 35 and len(conds) == 7 and ma_rows == 0 and n_tdirs == 0 and all_tf
               and D["chain_verification"].get("n_models_verified") == 35 and D["chain_verification"].get("all_verified") is True
               and all(m["has_clash"] == 0.0 for m in D["models"])
               and clash["n_models_has_clash_0"] == 35 and clash["n_models_min_dist_lt2"] == 29
               and clash["n_models_min_dist_lt1_5"] == 19 and clash["total_sub2_pairs"] == 117
               and clash["total_sub15_pairs"] == 39 and rearr == ["dsdna29_native_mg", "dsdna29_shuffled_mg"]
               and len(D["input_checks"]) == 7 and inputs_ok)
    report["checks"]["verified_numbers"] = {
        "n_models": n_models, "conditions": conds, "n_conditions": len(conds),
        "ma_template_rows_total": ma_rows, "n_template_dirs": n_tdirs, "all_useStructureTemplate_false": all_tf,
        "has_clash_zero_models": clash["n_models_has_clash_0"],
        "min_dist_lt2_models": clash["n_models_min_dist_lt2"], "min_dist_lt1_5_models": clash["n_models_min_dist_lt1_5"],
        "sub2_pairs_total": clash["total_sub2_pairs"], "sub15_pairs_total": clash["total_sub15_pairs"],
        "rearranged_conditions": rearr, "n_input_checks": len(D["input_checks"]), "ok": bool(json_ok)}
    if not json_ok:
        report["ok"] = False

    # ---------- PDF
    import pymupdf
    pdf_path = os.path.join(PKG, "MANUSCRIPT_KO.pdf")
    doc = pymupdf.open(pdf_path)
    pages = doc.page_count
    W, H = doc[0].rect.width, doc[0].rect.height
    full_text = []
    stamp_pages = 0
    margin_bad = []
    glyph_missing = {}
    fonts_needed = {}
    for f in os.listdir(FONT_DIR):
        if f.startswith("Noto") and f.endswith(".ttf") and "KR" in f:
            cm = set(TTFont(os.path.join(FONT_DIR, f)).getBestCmap().keys())
            fonts_needed[f[:-4]] = cm
    for i, page in enumerate(doc):
        t = page.get_text()
        full_text.append(t)
        if STAMP in t:
            stamp_pages += 1
        for b in page.get_text("blocks"):
            x0, y0, x1, y1 = b[:4]
            if x0 < 38 or x1 > W - 38 or y0 < 28 or y1 > H - 24:
                margin_bad.append({"page": i + 1, "bbox": [round(x0, 1), round(y0, 1), round(x1, 1), round(y1, 1)],
                                   "text": b[4][:40]})
        d = page.get_text("dict")
        for blk in d["blocks"]:
            for line in blk.get("lines", []):
                for span in line.get("spans", []):
                    fname = span["font"].split("+")[-1]
                    cm = fonts_needed.get(fname)
                    for ch in span["text"]:
                        if ch in "\n\r\t \u00a0":
                            continue
                        if ord(ch) == 0 or ch == "\ufffd" or (cm is not None and ord(ch) not in cm):
                            key = f"{fname}: U+{ord(ch):04X}"
                            glyph_missing[key] = glyph_missing.get(key, 0) + 1
    pdf_text = "\n".join(full_text)
    forbidden_hits = {s: pdf_text.count(s) for s in FORBIDDEN}
    pdf_ok = (stamp_pages == pages and not margin_bad and not glyph_missing
              and all(v == 0 for v in forbidden_hits.values()) and "\x00" not in pdf_text)
    rev_ko = {k: all(s in pdf_text for s in v) for k, v in REVISION_KEYWORDS.items()}
    report["checks"]["pdf"] = {
        "path": os.path.relpath(pdf_path, PKG), "pages": pages, "bytes": os.path.getsize(pdf_path),
        "sha256": sha256(pdf_path), "update_stamp_pages": f"{stamp_pages}/{pages}",
        "stamp_string": STAMP,
        "margin_out_of_bounds_blocks": len(margin_bad), "margin_examples": margin_bad[:5],
        "glyph_missing": glyph_missing, "forbidden_hits": forbidden_hits, "nul_chars": pdf_text.count("\x00"),
        "revision_keywords_ko": rev_ko,
        "first_page_title_snippet": full_text[0][:180].replace("\n", " "), "ok": bool(pdf_ok and all(rev_ko.values()))}
    if not pdf_ok:
        report["ok"] = False

    # ---------- text files: stamp, forbidden, secrets
    text_report = {}
    all_text_for_secret = [pdf_text]
    for rel in TEXT_FILES:
        p = os.path.join(PKG, rel)
        if not os.path.isfile(p):
            continue
        t = open(p, errors="replace").read()
        if rel != "scripts/07_verify_package.py":
            all_text_for_secret.append(t)
        fh = {s: t.count(s) for s in FORBIDDEN}
        must_stamp = rel in ("README.md", "MANUSCRIPT.md")
        text_report[rel] = {"forbidden": fh, "has_stamp": STAMP in t, "stamp_required": must_stamp,
                            "forbidden_ok": all(v == 0 for v in fh.values()),
                            "stamp_ok": (STAMP in t) if must_stamp else True}
    text_ok = all(v["forbidden_ok"] and v["stamp_ok"] for v in text_report.values())
    report["checks"]["text_files"] = {"files": text_report, "ok": bool(text_ok)}
    if not text_ok:
        report["ok"] = False

    # ---------- v1.1.0 revision wording (English manuscript + CITATION)
    ms = open(os.path.join(PKG, "MANUSCRIPT.md"), errors="replace").read()
    rev_en = {k: all(s in ms for s in v) for k, v in REVISION_KEYWORDS_EN.items()}
    cit = open(os.path.join(PKG, "CITATION.cff"), errors="replace").read()
    rev_ok = all(rev_en.values()) and ("version: \"1.1.0\"" in cit) and ("1.1.0" in ms)
    report["checks"]["revision_v1_1_0"] = {"manuscript_keywords_en": rev_en,
                                           "citation_version_1_1_0": "version: \"1.1.0\"" in cit,
                                           "ok": bool(rev_ok)}
    if not rev_ok:
        report["ok"] = False

    # ---------- SHA-256 manifest
    man_path = os.path.join(PKG, "results", "sha256_manifest.txt")
    man_missing = []
    man_mismatch = []
    man_listed = []
    if os.path.isfile(man_path):
        for ln in open(man_path, errors="replace"):
            ln = ln.rstrip("\n")
            if not ln.strip():
                continue
            h, rel = ln.split("  ", 1)
            man_listed.append(rel)
            p = os.path.join(PKG, rel)
            if not os.path.isfile(p):
                man_missing.append(rel)
            elif sha256(p) != h:
                man_mismatch.append(rel)
        tracked = set(subprocess.run(["git", "-C", PKG, "ls-files"], capture_output=True, text=True).stdout.splitlines())
        tracked.discard("results/sha256_manifest.txt")
        uncovered = sorted(tracked - set(man_listed))
    else:
        uncovered = []
    man_ok = os.path.isfile(man_path) and not man_missing and not man_mismatch and not uncovered
    report["checks"]["sha256_manifest"] = {"path": "results/sha256_manifest.txt", "n_listed": len(man_listed),
                                          "missing": man_missing[:10], "mismatch": man_mismatch[:10],
                                          "tracked_not_listed": uncovered[:10], "ok": bool(man_ok)}
    if not man_ok:
        report["ok"] = False

    secret_hits = {}
    blob = "\n".join(all_text_for_secret)
    for name, pat in SECRET_PATTERNS.items():
        hits = re.findall(pat, blob)
        if hits:
            secret_hits[name] = len(hits)
    report["checks"]["secrets_scan"] = {"patterns": list(SECRET_PATTERNS), "hits": secret_hits, "ok": not secret_hits}
    if secret_hits:
        report["ok"] = False

    # ---------- git
    git_dir = os.path.join(PKG, ".git")
    git_report = {}
    if os.path.isdir(git_dir):
        def g(*a):
            return subprocess.run(["git", "-C", PKG, *a], capture_output=True, text=True).stdout.strip()
        commits = g("rev-list", "--count", "HEAD")
        sha = g("rev-parse", "HEAD")
        status = g("status", "--porcelain")
        tracked = g("ls-files").splitlines()
        git_report = {"repo": True, "n_commits": int(commits) if commits.isdigit() else commits, "HEAD": sha,
                      "status_clean": status == "", "tracked_files": len(tracked),
                      "branch": g("rev-parse", "--abbrev-ref", "HEAD")}
        git_ok = git_report["status_clean"] and isinstance(git_report["n_commits"], int) and git_report["n_commits"] >= 2
    else:
        git_report = {"repo": False, "note": "no .git yet (commit after verification)"}
        git_ok = True
    report["checks"]["git"] = {**git_report, "ok": bool(git_ok)}
    if not git_ok:
        report["ok"] = False

    # ---------- print summary
    print("=" * 78)
    print("PACKAGE VERIFICATION —", PKG)
    print("=" * 78)
    print(f"overall: {'PASS' if report['ok'] else 'FAIL'}")
    for k, v in report["checks"].items():
        print(f"  [{'ok' if v.get('ok') else 'FAIL'}] {k}")
    p = report["checks"]["pdf"]
    print(f"\nPDF: pages={p['pages']} bytes={p['bytes']} sha256={p['sha256']}")
    print(f"     stamp {p['update_stamp_pages']} | margin violations {p['margin_out_of_bounds_blocks']} | glyph missing {len(p['glyph_missing'])} | forbidden {p['forbidden_hits']}")
    j = report["checks"]["verified_numbers"]
    print(f"JSON: models={j['n_models']} conditions={j['n_conditions']} ma_template={j['ma_template_rows_total']} "
          f"template_dirs={j['n_template_dirs']} has_clash0={j['has_clash_zero_models']}/35 "
          f"min<2A={j['min_dist_lt2_models']}/35 min<1.5A={j['min_dist_lt1_5_models']}/35 sub2={j['sub2_pairs_total']} sub1.5={j['sub15_pairs_total']} rearranged={j['rearranged_conditions']}")
    print("TEXT:", {k: v["forbidden"] for k, v in text_report.items() if any(v["forbidden"].values())} or "forbidden 0 in all scanned text files")
    print("SECRETS:", secret_hits or "0 hits")
    print("GIT:", git_report)

    if args.out:
        with open(args.out, "w") as f:
            json.dump(report, f, ensure_ascii=False, indent=1)
        print("wrote", args.out)
    return 0 if report["ok"] else 1


if __name__ == "__main__":
    sys.exit(main())
