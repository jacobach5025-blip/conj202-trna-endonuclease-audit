# #202 phage tRNA 삽입물 PD-(D/E)XK 뉴클레아제 — 독립 컴퓨테이션 프리프린트 패키지: tRNA73·pre-tRNA536(RNA) vs 29 bp dsDNA 정상/셔플/±Mg²⁺/2OSTref, AF3 7조건 35모델 (template-free) (v1.0.0 공개 프리프린트; Zenodo Version DOI 10.5281/zenodo.25705364; Concept DOI 10.5281/zenodo.25705363)

[![DOI](https://img.shields.io/badge/DOI-10.5281%2Fzenodo.25705364-brightgreen.svg)](https://doi.org/10.5281/zenodo.25705364)
[![Concept DOI](https://img.shields.io/badge/Concept%20DOI-10.5281%2Fzenodo.25705363-blue.svg)](https://doi.org/10.5281/zenodo.25705363)
[![ORCID](https://img.shields.io/badge/ORCID-0009--0007--7658--6561-A6CE39.svg)](https://orcid.org/0009-0007-7658-6561)

**업데이트: 2026-12-28 13:42 KST** · **Version 1.0.0** · **Resource type: Preprint (computational; not peer reviewed; no wet-lab data)** · **v1.0.0 Version DOI: [10.5281/zenodo.25705364](https://doi.org/10.5281/zenodo.25705364)** · **Concept DOI: [10.5281/zenodo.25705363](https://doi.org/10.5281/zenodo.25705363)** (all versions)
**Author:** Gilboda (@gilboda1), Ph.D. · ORCID [0009-0007-7658-6561](https://orcid.org/0009-0007-7658-6561)
**Status:** public preprint — GitHub [jacobach5025-blip/conj202-trna-endonuclease-audit](https://github.com/jacobach5025-blip/conj202-trna-endonuclease-audit) · Release [`v1.0.0`](https://github.com/jacobach5025-blip/conj202-trna-endonuclease-audit/releases/tag/v1.0.0) (id 500355961) · Zenodo record [25705364](https://zenodo.org/records/25705364) (v1.0.0, Preprint)
**Licence:** 문서·스크립트·그림·파생 데이터·입력 JSON CC BY 4.0 (`LICENSE`, `LICENSE-DATA`) · AF3 파생 지표는 AlphaFold Server Output Terms of Use (`terms_of_use.md`) — AF3 원시 출력(mmCIF·full-data·PAE 행렬·MSA)은 재배포하지 않음
**English manuscript:** [`MANUSCRIPT.md`](MANUSCRIPT.md) · **Korean PDF:** [`MANUSCRIPT_KO.pdf`](MANUSCRIPT_KO.pdf) (14쪽) · **Audit notice:** [`NOTICE.md`](NOTICE.md) · **기계판독 수치:** [`data/verified_numbers.json`](data/verified_numbers.json)

> **AlphaFold Server Output Terms of Use** apply to all AF3-derived numbers and figures (<https://alphafoldserver.com/output-terms>). No AF3 output coordinates (mmCIF), full-data JSON, PAE matrices or MSAs are redistributed.

---

## 1. 이 패키지는 무엇이고 무엇이 아닌가

**Claude Conjecture #202** (*Some inserts in phage tRNA transcripts may be excised by a protein rather than a ribozyme*, Version 3, 2026-12-17T16:20:59Z, <https://conjectures.claude.com/genome-gazing/202>, status conjecture/Open, `content_sha256 16335696…ac7d8`)에 대한 **독립 컴퓨테이션 감사**다.

1. **Phase 1 — 공개 기록 재검증** (`docs/phase1-audit-2026-12-28.md`, 기계판독 스냅샷 `data/phase1/`): EFP01 게놈 `NC_047796.1`(155,053 bp)의 분할 tRNA-Asn(GTT) 유전자 36/37 위치에 들어간 **463-nt 삽입물** 안에 **125-aa PD-(D/E)XK 뉴클레아제 `YP_009788421.1`**(UniProt `A0A288TXW0`; Pfam **PF11645**, 98.0 bits, E 2.5×10⁻³²)가 인코딩됨. 성숙 tRNA **73 nt**는 `NC_106557.1` tRNA-Asn(gtt) 주석과 100% 동일; 삽입물 끝–안티코돈 stem **7/8**; 촉매 대응 **D22/Q35/K37 ↔ 2OST I-Ssp6803I D36/Q49/K51**; AFDB `A0A288TXW0` **404**(템플릿 순환성 0); 검색된 공개 인덱스에서 #202 선행 독립 감사 **0팀**(우선권 주장 아님).
2. **Phase 2 — AF3 7조건 × 5모델 = 35모델, 전부 `useStructureTemplate: false`**:

| 키 | 조건 | seed | 입력 체인 → 출력 체인 (mmCIF 검증) | 토큰 |
| :-: | --- | ---: | --- | ---: |
| **T** | 성숙 tRNA-Asn(GUU) 73 nt RNA | 202001 | 단백질 + RNA → **A=단백질 · B=RNA** | 198 |
| **P** | 인트론 포함 pre-tRNA-Asn(GTT) 536 nt RNA (36+463+37) | 202004 | 단백질 + RNA → **A=단백질 · B=RNA** | 661 |
| **N** | 정상 29 bp dsDNA (tRNA 유전자 20–48) | 202006 | 단백질 + DNA top/bottom → **A · B · C** | 183 |
| **S** | 조성 동일 셔플 29 bp dsDNA | 202007 | 단백질 + DNA top/bottom → **A · B · C** | 183 |
| **N+Mg** | 정상 29 bp dsDNA + Mg²⁺ 1개 | 202010 | 단백질+DNA+MG → **A=단백질 · B=MG · C=top · D=bottom** (AF3 체인 재배치) | 184 |
| **S+Mg** | 셔플 29 bp dsDNA + Mg²⁺ 1개 | 202011 | 단백질+DNA+MG → **A=단백질 · B=MG · C=top · D=bottom** (AF3 체인 재배치) | 184 |
| **R** | 2OST 참조 29 bp dsDNA (I-Ssp6803I 표적 DNA, blunt 29-mer) | 202008 | 단백질 + DNA top/bottom → **A · B · C** | 183 |

- **템플릿-프리 검증:** `useStructureTemplate: false` 7/7; 출력 폴더 7개 모두 `templates/` 없음; **35/35 mmCIF에서 `_ma_template` 행 0**.
- **체인 검증(모델별 assert):** 단백질 A = 125 aa(CA 서열 일치); RNA 작업 B = 73/536 nt; DNA 작업 B/C = 위/아래 29 nt(R 포함); Mg²⁺ 작업은 AF3가 **출력 체인을 재배치**해 A=단백질, B=MG(1원자), C=DNA-top, D=DNA-bottom이 됨.
- **모든 지표는 원시 출력에서 코드로 재계산** → `data/verified_numbers.json` (35모델 행, 조건별 범위·평균, 2×2 팩토리얼, 10개 쌍별 비교, Mg²⁺ 기하, 겹침 분석, 잔기 프로파일, 체인 검증 기록, 입력 검사, Phase 1 스냅샷).

**주장하지 않는 것:** RNA 기질(tRNA73·pre-tRNA536) 결합; 29 bp 서열 특이성; 2OST 표적 DNA 결합; 36/37 절단면 활성부위 레지스터; `has_clash = 0.0`을 근거로 한 “겹침 없음”; 절단 화학·tRNA 스플라이싱(습식 실험 없음); 우선권. → `MANUSCRIPT.md` §4–5, `NOTICE.md` §4.

---

## 2. 핵심 결과 (7조건 × 5모델 = 35모델, 전부 template-free)

### 2.1 RNA 기질 2종 — 모두 음성 (미접힘/미결합)

| 지표 (5모델) | tRNA73 (202001) | pre-tRNA536 (202004) |
| --- | --- | --- |
| ipTM | **0.09–0.15** (평균 0.114) | **0.10–0.27** (평균 0.188) |
| pTM | 0.44–0.47 | 0.23–0.25 |
| PAE 최소 단백질→RNA / 중앙값 | 19.2–20.9 Å / 26.1–27.1 Å | 16.8–26.8 Å / **31.1–31.6 Å** |
| 단백질 pLDDT (all / Cα) | 61.5–64.5 / 65.7–68.8 | 68.1–70.4 / 72.7–75.2 |
| RNA pLDDT | 52.8–55.1 | **22.7–23.8** |
| 접촉 <4 Å / <2 Å | 124–196 / 5–11쌍 (5/5) | 179–311 / 2–15쌍 (5/5) |
| 최소 원자 거리 | 0.59–1.71 Å | 0.74–1.67 Å (m1 K37 NZ–B456 A OP1 0.92 Å) |
| 촉매 삼원체 → RNA | 4.73–11.92 Å (8.62) | 0.92–3.36 Å (2.38) — 신뢰 불가 |

- 성숙 tRNA73: 인터페이스 신뢰도 바닥; 단백질 폴드도 낮은 신뢰도(61.5–64.5). 기하 접촉은 무신뢰 배치.
- pre-tRNA536: **RNA pLDDT 22.7–23.8·PAE 중앙값 31.1–31.6 Å** → 536-nt RNA 접힘 자체가 예측 안 됨. 촉매 근접(0.92 Å)·기하 겹침은 결합 증거가 아님. “결합 없음”과 “RNA 접힘 실패”를 구분할 수 없어 **미접힘/미결합 음성**으로만 읽음.

### 2.2 2×2 팩토리얼 dsDNA — 셔플이 정상을 5/5로 역전, Mg²⁺ 유무 모두에서

| 지표 (각 5모델) | **N** 정상 202006 | **S** 셔플 202007 | **N+Mg** 202010 | **S+Mg** 202011 |
| --- | --- | --- | --- | --- |
| ipTM | 0.31–0.38 (0.340) | 0.64–0.70 (0.660) | 0.50–0.60 (0.540) | **0.74–0.77 (0.762)** |
| pTM | 0.71–0.73 | 0.82–0.84 | 0.74–0.77 | 0.84–0.85 |
| chain-pair ipTM 단백질–DNA | 0.28–0.33 | 0.61–0.67 | 0.44–0.55 | 0.72–0.76 |
| PAE 최소 단백질→DNA | 7.8–8.7 Å | 2.3–2.5 Å | 3.6–4.6 Å | **1.7–1.8 Å** |
| PAE 중앙값 단백질→DNA | 18.7–20.4 Å | 5.8–6.7 Å | 13.2–16.4 Å | 5.5–5.8 Å |
| 단백질 pLDDT all (Cα) | 83.7–84.4 (87.5–88.2) | 88.5–89.2 (92.3–92.9) | 90.6–91.7 (93.5–94.6) | 91.3–92.2 (94.4–95.3) |
| DNA pLDDT / Mg²⁺ pLDDT | 51.7–52.9 / — | 72.5–75.7 / — | 79.5–85.4 / 87.1–89.6 | 86.9–89.0 / 93.4–93.8 |
| 접촉 <4 Å / <2 Å | 133–169 / 1–4 | 141–188 / 0–3 | 209–235 / 0–2 | 210–237 / 1–4 |
| 최소 원자 거리 | 0.61–1.61 Å | 1.07–2.30 Å | 1.91–2.16 Å | 1.34–1.60 Å |
| 촉매 삼원체 → DNA | 2.97–3.32 Å | 3.40–3.89 Å | 2.69–3.06 Å | 2.83–3.12 Å |
| 촉매 → 36/37 경계 P | 12.65–13.81 Å | 15.77–16.24 Å | 12.92–13.46 Å | 14.66–15.01 Å |

- **완전 분리(5 vs 5; 분리 시 정확 순열확률 단측 1/252 = 0.00397, 양측 2/252 = 0.00794):** 무 Mg²⁺ **S > N** (ipTM·PAE·pLDDT·염기 접촉 전부), +Mg²⁺ **S+Mg > N+Mg**.
- **Mg²⁺ 효과:** 정상 0.31–0.38 → 0.50–0.60 (평균 +0.200); 셔플 0.64–0.70 → 0.74–0.77 (+0.102); 상호작용 +0.098. 순서 **S+Mg > S > N+Mg > N** 유지.
- **2OST형 Mg²⁺–인산 브리지 10/10:** Mg–D22 OD2 2.19–2.38 Å, Q35 2.11–2.20 Å, V36 주사슬 O 2.25–2.46 Å, Mg–DNA 인산 2.96–3.56 Å (K37은 4.50–4.70 Å로 이탈).
- **그러나 절단면은 아니다:** 묶인 인산은 정상+Mg 5/5 **D16(위 14/15, tRNA 33/34)**, 셔플+Mg 5/5 **D8(위 22/23, tRNA 41/42)** — 모델링한 36/37 경계(2OST Ca²⁺ 자리)에서 Mg은 14.3–14.8 Å / 19.4–19.8 Å 떨어짐. 서열이 뒤섞이면 포켓이 **8 bp** 이동.

### 2.3 2OST 참조 DNA (R, 202008) — 2OST 표적 DNA조차 결합하지 못함

| 지표 (5모델) | 값 |
| --- | --- |
| ipTM / pTM | **0.13–0.26** (평균 0.196) / 0.58–0.67 |
| PAE 최소 / 중앙값 단백질→DNA | **11.4–29.8 Å** / 23.0–31.5 Å |
| DNA pLDDT / 단백질 pLDDT | 39.9–47.2 / 75.9–78.2 |
| 접촉 <4 Å / <2 Å | 0–152 / 0–5 (m0–m2만) |
| 최소 원자 거리 | **0.77–52.56 Å** — m0–m2: 0.77–1.21 Å (Arg44–DC6 OP2), **m3–m4: 52.56·40.37 Å 완전 이탈(접촉 0)** |
| 촉매 삼원체 → DNA | 3.17–74.82 Å (m0–m2 3.17–4.15; m3–m4 59–75) |
| has_clash | 0.0 (5/5) |

### 2.4 7조건 ipTM 순위

**셔플+Mg 0.762 (0.74–0.77) > 셔플 0.660 (0.64–0.70) > 정상+Mg 0.540 (0.50–0.60) > 정상 0.340 (0.31–0.38) > 2OSTref 0.196 (0.13–0.26) ≈ pre-tRNA536 0.188 (0.10–0.27) > tRNA73 0.114 (0.09–0.15)**

상위 4개 DNA 조건과 하위 3조건 사이는 모든 쌍에서 범위가 완전 분리.

### 2.5 `has_clash = 0.0` vs 2.0 Å 미만 중원자 겹침 — 35모델 전수

| 조건 | has_clash=0 | 최소 거리 <2.0 Å 모델 | 겹침 <2 Å 쌍 | 최소 거리 범위 (Å) |
| --- | :-: | :-: | :-: | --- |
| T tRNA73 (RNA) | 5/5 | 5/5 | 38 | 0.59–1.71 |
| P pre-tRNA536 (RNA) | 5/5 | 5/5 | 34 | 0.74–1.67 |
| N dsDNA29 정상 | 5/5 | 5/5 | 11 | 0.61–1.61 |
| S dsDNA29 셔플 | 5/5 | 4/5 | 10 | 1.07–2.30 |
| N+Mg 정상+Mg²⁺ | 5/5 | 2/5 | 3 | 1.91–2.16 |
| S+Mg 셔플+Mg²⁺ | 5/5 | 5/5 | 11 | 1.34–1.60 |
| R 2OSTref dsDNA | 5/5 | 3/5 | 10 | 0.77–52.56 |
| **합계 (35모델)** | **35/35** | **29/35** | **117** | **0.59–52.56** (19/35 모델 <1.5 Å, 39쌍) |

- 겹침 다발 잔기: **Arg44 (30)**, Arg53 (8), Arg66 (8), Asn59 (8), Gln106 (7), Arg57 (7), Arg43 (6), Ala93 (5), Gly92 (4), Arg107 (3), Glu94 (3). 117쌍 중 인산 O/P 81, 당(및 C7) 24, 염기 12.
- `has_clash` 플래그는 이 겹침을 포착하지 못함.

### 2.6 그림 4장 (300 dpi PNG + PDF)

- **그림 1** `figures/fig1_factorial_iptm_pae.png` — 7조건 ipTM / PAE 최소(양방향) + dsDNA 4조건 2×2 팩토리얼 상호작용.
- **그림 2** `figures/fig2_mg_coordination.png` — Mg²⁺ 1차 껍질·최근접 DNA 인산·브리지 산점도·29-bp 레지스터.
- **그림 3** `figures/fig3_clash_mismatch.png` — `has_clash=0.0` vs 재계산 겹침(로그 y축; 2OSTref m3–m4 이탈 포함).
- **그림 4** `figures/fig4_residue_plddt_contacts.png` — 잔기별 pLDDT·접촉 히트맵·촉매 거리.

---

## 3. 패키지 구성

| 경로 | 내용 |
| --- | --- |
| `MANUSCRIPT.md` | 영문 원고(초록·문서정보표·버전 이력·Ⅰ–Ⅶ장·부록 A 35모델 전체 표·부록 B 판정표·부록 C 용어) — 업데이트 스탬프 포함 |
| `MANUSCRIPT_KO.pdf` | 국문 완역 14쪽(표지·문서정보표·핵심요약·그림 1–4·표 1–12·Ⅴ 한계·참고문헌·부록) — 업데이트 스탬프가 표지·문서정보표(표 1)·모든 페이지 머리글/꼬리글·버전 이력에 기재 |
| `figures/` | 그림 1–4 (300 dpi PNG + 벡터 PDF) |
| `data/verified_numbers.json` | 단일 파생 수치 파일: 35모델 행, 조건별 범위·평균, 2×2 팩토리얼, 10개 비교, Mg²⁺ 기하, 겹침 분석, 잔기 프로파일, 체인 검증·재배치, 입력 검사, Phase 1 스냅샷 |
| `data/phase1/` | `verification_summary.json`, `inputs_validation.json`, `novelty_ledger.json` (Phase 1 스냅샷) |
| `inputs/` | 제출 AF3 작업 요청 JSON 7종, `CONJ202_sequences.fasta`(9레코드), `README_inputs.md` |
| `scripts/` | `01_analyze_af3_35models.py`(재계산), `02–05_make_fig*.py`(그림 1–4), `06_build_ko_pdf.py`(국문 PDF), `07_verify_package.py`(검증), `08_write_manuscript_md.py`(영문 원고 생성), `README.md` |
| `docs/phase1-audit-2026-12-28.md` | Phase 1 감사 보고서 |
| `CITATION.cff` · `NOTICE.md` · `LICENSE` · `LICENSE-DATA` · `terms_of_use.md` | 인용 정보, 고지·출처, CC BY 4.0, AF3 약관 |
| `.gitignore` · `requirements.txt` | 원시 AF3 출력 등 제외, 파이썬 의존성 |

---

## 4. 재현

```bash
cd publish/conj202-trna-endonuclease-audit
python3 scripts/01_analyze_af3_35models.py            # 원시 AF3 출력: --af3-root (기본 ../../../research/conjecture-202)
python3 scripts/02_make_fig1_factorial.py
python3 scripts/03_make_fig2_mg.py
python3 scripts/04_make_fig3_clash.py
python3 scripts/05_make_fig4_residues.py
python3 scripts/06_build_ko_pdf.py                     # → MANUSCRIPT_KO.pdf
python3 scripts/08_write_manuscript_md.py              # → MANUSCRIPT.md
python3 scripts/07_verify_package.py                   # 검증 보고(표준출력; --out PATH로 JSON 저장)
```

- 업데이트 스탬프는 `CONJ202_UPDATE_TS`(기본 `2026-12-28 13:25 KST`)로 01·06 스크립트에서 바꿀 수 있다.
- 01 스크립트는 원시 AF3 출력을 읽기만 하며 복사·저장하지 않는다.

---

## 5. 정직한 범위 (한눈에)

- 습식 실험·절단 화학 없음; AF3 점수는 신뢰도 추정이지 친화도가 아니다. 조건당 5모델은 한 seed 의사반복.
- RNA 기질 2종(tRNA73·pre-tRNA536) 모두 미지지 — 미접힘/미결합 음성.
- dsDNA 도킹 + 2OST형 Mg²⁺ 브리지(10/10)는 국소 기하만 지지; 29 bp 서열 특이성은 미지지(셔플 역전 5/5 두 Mg 상태). 2OST 표적 DNA도 미결합.
- `has_clash = 0.0`은 겹침 없음이 아님(29/35 모델 <2.0 Å, 최소 0.59 Å). 템플릿 0.
- 선행 감사 0팀은 2026-12-28 검색 공개 인덱스 한정(우선권 주장 아님). **공개 프리프린트 — GitHub Release v1.0.0 (id 500355961) · Zenodo v1.0.0 Version DOI 10.5281/zenodo.25705364 (Concept DOI 10.5281/zenodo.25705363; Zenodo record 25705364).**
