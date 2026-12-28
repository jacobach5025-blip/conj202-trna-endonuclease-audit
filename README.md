# #202 phage tRNA 삽입물 PD-(D/E)XK 뉴클레아제 — 독립 컴퓨테이션 프리프린트 패키지: tRNA73·pre-tRNA536(RNA) vs 29 bp dsDNA 정상/셔플/±Mg²⁺/2OSTref, AF3 7조건 35모델 (v1.2.0 교정 개정, 로컬 전용·미push; v1.1.0은 GitHub main 커밋 67e792f1; v1.0.0 공개 프리프린트 — Zenodo Version DOI 10.5281/zenodo.25705364; Concept DOI 10.5281/zenodo.25705363)

[![DOI](https://img.shields.io/badge/DOI-10.5281%2Fzenodo.25705364-brightgreen.svg)](https://doi.org/10.5281/zenodo.25705364)
[![Concept DOI](https://img.shields.io/badge/Concept%20DOI-10.5281%2Fzenodo.25705363-blue.svg)](https://doi.org/10.5281/zenodo.25705363)
[![ORCID](https://img.shields.io/badge/ORCID-0009--0007--7658--6561-A6CE39.svg)](https://orcid.org/0009-0007-7658-6561)

**업데이트: 2026-12-28 23:15 KST** · **Version 1.2.0 — Correction revision (local only; 미push · 새 Release/tag/Zenodo 없음)** · **Resource type: Preprint (computational; not peer reviewed; no wet-lab data)** · **v1.0.0 공개판 Version DOI: [10.5281/zenodo.25705364](https://doi.org/10.5281/zenodo.25705364)** · **Concept DOI: [10.5281/zenodo.25705363](https://doi.org/10.5281/zenodo.25705363)** (v1.1.0·v1.2.0은 아직 DOI 없음)
**Author:** Gilboda (@gilboda1), Ph.D. · ORCID [0009-0007-7658-6561](https://orcid.org/0009-0007-7658-6561)
**Status:** v1.0.0 public preprint — GitHub [jacobach5025-blip/conj202-trna-endonuclease-audit](https://github.com/jacobach5025-blip/conj202-trna-endonuclease-audit) · Release [`v1.0.0`](https://github.com/jacobach5025-blip/conj202-trna-endonuclease-audit/releases/tag/v1.0.0) (id 500355961) · Zenodo record [25705364](https://zenodo.org/records/25705364) (v1.0.0, Preprint) · **v1.1.0은 2026-12-28 GitHub main(커밋 `67e792f17d4d6084addb0a32d3698668477ceebd`)에 반영** · **v1.2.0 로컬 교정 개정(미push; Release·tag·Zenodo 변경 없음)**
**Licence:** 문서·스크립트·그림·파생 데이터·입력 JSON CC BY 4.0 (`LICENSE`, `LICENSE-DATA`) · AF3 파생 지표는 AlphaFold Server Output Terms of Use (`terms_of_use.md`) — AF3 원시 출력(mmCIF·full-data·PAE 행렬·MSA)은 재배포하지 않음
**English manuscript:** [`MANUSCRIPT.md`](MANUSCRIPT.md) · **Korean PDF:** [`MANUSCRIPT_KO.pdf`](MANUSCRIPT_KO.pdf) (18쪽) · **Audit notice:** [`NOTICE.md`](NOTICE.md) · **기계판독 수치:** [`data/verified_numbers.json`](data/verified_numbers.json) · **무결성 매니페스트:** [`results/sha256_manifest.txt`](results/sha256_manifest.txt)

> **AlphaFold Server Output Terms of Use** apply to all AF3-derived numbers and figures (<https://alphafoldserver.com/output-terms>). No AF3 output coordinates (mmCIF), full-data JSON, PAE matrices or MSAs are redistributed.

> **단일 seed 주의(v1.2.0, 초록 최상단; v1.1.0 도입).** 조건마다 **단일 seed**로 실행했고 작업당 5개 diffusion sample은 의사반복(**조건당 실질 n = 1**)이므로 **조건 효과와 seed 효과를 분리할 수 없다**. 모든 5/5·25/25·35/35 계수와 범위 분리는 **탐색적 기술통계(exploratory descriptive separation)**일 뿐이며 순열 p값을 주장하지 않는다.

---

## 1. 이 패키지는 무엇이고 무엇이 아닌가

**Claude Conjecture #202** (*Some inserts in phage tRNA transcripts may be excised by a protein rather than a ribozyme*, Version 3, 2026-12-17T16:20:59Z, <https://conjectures.claude.com/genome-gazing/202>, status conjecture/Open, `content_sha256 16335696…ac7d8`)에 대한 **독립 컴퓨테이션 감사**다.

**v1.1.0 Major Revision(GitHub main 커밋 `67e792f1…`에 반영; AF3 수치·모델 JSON·그림 불변)** 은 2026-12-28 ChatGPT + Gemini 독립 피어리뷰 교정을 반영했다 — ① 단일 seed 의사반복 명시와 5/5·25/25·35/35 분리·비교의 탐색적 기술통계 격하, ② RNA vs DNA 비등가 비교 한계 명확화·pre-tRNA536을 RNA 비결합 증거로 쓰지 않음(RNA 기질 배제·DNA 기질·절단 위치·촉매 기전 — 근거 부족), ③ `has_clash = 0.0`을 AF3 전역 충돌 플래그로 정의·국소 중첩을 임계치 이하 국소 중첩으로 통일, `ranking_score` 공식 산식 명시, ④ 과잉 용어 치환(인터페이스 예측 신뢰도 / 신뢰할 만한 상호작용 예측 없음 / 예측 신뢰도 상승·하락)과 `useStructureTemplate: false` = **추론 시 템플릿 차단(MSA·학습 기억 유지)** 명시.

**v1.2.0 교정 개정(로컬 전용·미push; 동일 원시 AF3 출력, 작업 재실행 없음)** 은 2026-12-28 22:35 KST 독립 수리·통계 감사(커밋 `67e792f` 대상)의 전면 교정이다 — ①(F1) 36/37 경계 인산을 **위 18 P 또는 아래 13 P**로 정정(5′-인산 방향; v1.1.0의 아래 12 P는 한 뉴클레오타이드 어긋남; 25/25 DNA 모델·10/10 Mg²⁺ 모델에서 더 가까운 경계 인산은 위 18 P로 보고 거리 불변), ②(F2) ‘셔플이 모든 지표에서 정상 우세’ 주장을 **철회**하고 정확한 25교차쌍 계수를 명시(ipTM 25/25·25/25, 단백질–DNA pair ipTM 25/25·25/25, 단백질 pLDDT 25/25·22/25, 총 접촉 <4 Å 13/25·15/25 각 1 동점, **염기 전용 접촉 <4 Å 21/25·0/25 — +Mg²⁺에서 정상 25/25 우세 평균 120.2 vs 102.6**, 최소 원자 거리 19/25·0/25), ‘서열 무관 인산-앵커 dsDNA 도킹 양식’ 문구 철회, ③(M1) `ranking_score` 재현을 **정확 일치 6/35, 2자리 일치 28/35, 불일치 7/35**(평균 |잔차| 0.003143, 최대 0.008 N+Mg m4: 계산 0.548→0.55 vs 저장 0.54)로 정정, ④(M2) 공식 AF3 `has_clash` 정의(고분자 원자쌍 **1.1 Å** 이내, **>100 원자 또는 체인 원자 >50%**), ⑤(M3) 티민 **C7 메틸**을 당→염기로 재분류(9쌍; 인산 81·**당 24→15**·**염기 12→21**), ⑥(M4) 접촉 빈도 임계치를 **반올림 전** 거리로 적용(셔플 res108 <4 Å **40%→60%**, res98 <2 Å **0%→20%**), ⑦(M5) Mg²⁺ 브리지 정의를 단백질 쪽 **≤2.6 Å**으로 정합하고 인산 쪽 임계 민감도 제시(**≤3.8 Å 10/10, ≤3.5 Å 9/10, ≤3.2 Å 6/10, ≤3.0 Å 1/10**), ⑧ Phase 1 DNA 조성 오타 A7 C6 G8 T8 → **A6 C6 G6 T11**, 2OSTref를 **이종 DNA 비교군**으로 재규정(결정 27 bp+2-nt 돌출·GC 62.1% vs 입력 blunt 29 bp·41.4%), 참고문헌 [2] 제목·[4] 완전 인용·[6] ViennaRNA(Lorenz 2011) 교체([11] Orlowski 2007, [12] AF3 코드), 그림 1–4 재생성·재삽입, 06/07 글꼴 폴백·빈 글꼴 디렉터리 오통과 제거, 후속 **N+Mg/S+Mg 교차-seed 바꿔치기 — PENDING, NOT YET RUN**.

1. **Phase 1 — 공개 기록 재검증** (`docs/phase1-audit-2026-12-28.md`, 기계판독 스냅샷 `data/phase1/`): EFP01 게놈 `NC_047796.1`(155,053 bp)의 분할 tRNA-Asn(GTT) 유전자 36/37 위치에 들어간 **463-nt 삽입물** 안에 **125-aa PD-(D/E)XK 뉴클레아제 `YP_009788421.1`**(UniProt `A0A288TXW0`; Pfam **PF11645**, 98.0 bits, E 2.5×10⁻³²)가 인코딩됨. 성숙 tRNA **73 nt**는 `NC_106557.1` tRNA-Asn(gtt) 주석과 100% 동일; 삽입물 끝–안티코돈 stem **7/8**; 촉매 대응 **D22/Q35/K37 ↔ 2OST I-Ssp6803I D36/Q49/K51**; AFDB `A0A288TXW0` **404**(템플릿 순환성 0); 검색된 공개 인덱스에서 #202 선행 독립 감사 **0팀**(우선권 주장 아님).
2. **Phase 2 — AF3 7조건 × 5모델 = 35모델, 전부 `useStructureTemplate: false`(추론 시 템플릿 차단; 입력 MSA·학습 기억 유지), 조건당 단일 seed**:

| 키 | 조건 | seed | 입력 체인 → 출력 체인 (mmCIF 검증) | 토큰 |
| :-: | --- | ---: | --- | ---: |
| **T** | 성숙 tRNA-Asn(GUU) 73 nt RNA | 202001 | 단백질 + RNA → **A=단백질 · B=RNA** | 198 |
| **P** | 인트론 포함 pre-tRNA-Asn(GTT) 536 nt RNA (36+463+37) | 202004 | 단백질 + RNA → **A=단백질 · B=RNA** | 661 |
| **N** | 정상 29 bp dsDNA (tRNA 유전자 20–48) | 202006 | 단백질 + DNA top/bottom → **A · B · C** | 183 |
| **S** | 조성 동일 셔플 29 bp dsDNA | 202007 | 단백질 + DNA top/bottom → **A · B · C** | 183 |
| **N+Mg** | 정상 29 bp dsDNA + Mg²⁺ 1개 | 202010 | 단백질+DNA+MG → **A=단백질 · B=MG · C=top · D=bottom** (AF3 체인 재배치) | 184 |
| **S+Mg** | 셔플 29 bp dsDNA + Mg²⁺ 1개 | 202011 | 단백질+DNA+MG → **A=단백질 · B=MG · C=top · D=bottom** (AF3 체인 재배치) | 184 |
| **R** | 이종 2OST 참조 29 bp dsDNA (I-Ssp6803I Y 가닥, blunt 29-mer — 결정구조 양성 대조 아님) | 202008 | 단백질 + DNA top/bottom → **A · B · C** | 183 |

- **템플릿 차단 검증(추론 시):** `useStructureTemplate: false` 7/7(추론 시 템플릿만 차단; MSA·학습 기억은 유지); 출력 폴더 7개 모두 `templates/` 없음; **35/35 mmCIF에서 `_ma_template` 행 0**.
- **체인 검증(모델별 assert):** 단백질 A = 125 aa(CA 서열 일치); RNA 작업 B = 73/536 nt; DNA 작업 B/C = 위/아래 29 nt(R 포함); Mg²⁺ 작업은 AF3가 **출력 체인을 재배치**해 A=단백질, B=MG(1원자), C=DNA-top, D=DNA-bottom이 됨.
- **모든 지표는 원시 출력에서 코드로 재계산** → `data/verified_numbers.json` (35모델 행, 조건별 범위·평균, 2×2 팩토리얼, 10개 쌍별 비교, Mg²⁺ 기하, 겹침 분석, 잔기 프로파일, 체인 검증 기록, 입력 검사, Phase 1 스냅샷). v1.2.0에서 같은 원시 출력으로 재계산: 접촉 빈도 반올림 전 임계치(셔플 res108 <4 Å 0.40→0.60; res98 <2 Å 0.00→0.20), 경계 인산 후보 위 18 P·아래 13 P(보고 최솟값 불변), `ranking_score_check`·`shuffle_vs_native_cross_pairs`·`mg_geometry.bridge_sensitivity_phosphate`·`clash_analysis.atom_class_counts` 블록 추가.

**주장하지 않는 것:** RNA 기질 배제(근거 부족 — RNA 기질은 비교 대상인 29 bp dsDNA와 길이·구조 복잡성·예측 난도가 달라 등가 비교가 아님); DNA 기질의 정체·절단 위치·촉매 기전 확정(근거 부족); 제안된 29 bp 서열 특이성의 재현(AF3는 인터페이스 지표에서 재현하지 못함 — 효소가 서열 특이성이 없다는 생화학적 발견이 아님); 36/37 절단면 활성부위 레지스터; `has_clash = 0.0`을 근거로 한 “겹침 없음”(전역 플래그일 뿐, 29/35 모델에 전역 임계치 이하 국소 중첩); 절단 화학·tRNA 스플라이싱(습식 실험 없음); 우선권. → `MANUSCRIPT.md` §4–5, `NOTICE.md` §4.

---

## 2. 핵심 결과 (7조건 × 5모델 = 35모델, 조건당 단일 seed — 탐색적 기술통계)

### 2.1 RNA 기질 2종 — 신뢰할 만한 상호작용 예측 없음; RNA vs DNA는 비등가 비교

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

- 성숙 tRNA73: 인터페이스 예측 신뢰도 바닥; 단백질 폴드도 낮은 신뢰도(61.5–64.5). 기하 접촉은 무신뢰 배치.
- pre-tRNA536: **RNA pLDDT 22.7–23.8·PAE 중앙값 31.1–31.6 Å** → 기질 자체의 예측 신뢰도가 매우 낮음. 촉매 근접(0.92 Å)·기하 중첩은 상호작용 증거가 아님. “상호작용 없음”과 “RNA 접힘 실패”를 구분할 수 없어 **RNA 기질 배제의 증거로 쓰지 않음(근거 부족)**.
- **RNA vs DNA 비등가:** tRNA73(73 nt)·pre-tRNA536(536 nt)과 29 bp dsDNA(29 bp)는 길이·구조 복잡성·예측 난도가 크게 달라 신뢰도 지표를 직접 등가 비교할 수 없음.

### 2.2 2×2 팩토리얼 dsDNA — 인터페이스 지표에서 셔플이 더 높은 예측 신뢰도(탐색적, 일부 지표는 정상 우세)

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

- **탐색적 기술 분리(5 vs 5 단일 seed 의사반복; 조건당 실질 n = 1; 추론적 p값 없음):**
  - 무 Mg²⁺ — 인터페이스 지표는 **S > N 25/25 교차쌍**: ipTM(0.64–0.70 vs 0.31–0.38), pTM, ranking_score, chain-pair ipTM 단백질–DNA(0.61–0.67 vs 0.28–0.33), PAE 양방향(2.3–2.5 vs 7.8–8.7 Å), 단백질·DNA pLDDT, 촉매 삼원체→DNA 최소. **일부 지표는 아님**: 염기 전용 접촉 <4 Å 21/25, 총 접촉 <4 Å 13/25(1 동점), 접촉 <2 Å 9/25(5 동점), 최소 원자 거리 19/25.
  - +Mg²⁺ — S+Mg > N+Mg: ipTM(0.74–0.77 vs 0.50–0.60)·pair ipTM·PAE 양방향·DNA pLDDT 모두 25/25, 단백질 pLDDT 22/25(Cα 23/25), 촉매 삼원체→DNA 최소 18/25. **정상+Mg²⁺가 앞서는 지표**: 염기 전용 접촉 <4 Å **25/25**(평균 120.2 vs 102.6), 최소 원자 거리 **25/25**(평균 2.03 vs 1.51 Å). 총 접촉 <4 Å 15/25(1 동점, 평균 219.6 vs 221.6).
- **Mg²⁺ 효과:** 정상 0.31–0.38 → 0.50–0.60 (평균 +0.200); 셔플 0.64–0.70 → 0.74–0.77 (+0.102); 상호작용 +0.098. 순서 **S+Mg > S > N+Mg > N** 유지.
- **2OST형 Mg²⁺–인산 국소 기하 10/10:** 브리지 정의(단백질 쪽 ≤2.6 Å, DNA 인산 쪽 ≤3.8 Å) 충족 5/5+5/5; Mg–D22 OD2 2.19–2.38 Å, Q35 2.11–2.20 Å, V36 주사슬 O 2.25–2.46 Å, Mg–DNA 인산 2.96–3.56 Å (K37은 4.50–4.70 Å로 이탈). **인산 쪽 임계 민감도: ≤3.8 Å 10/10, ≤3.5 Å 9/10, ≤3.2 Å 6/10, ≤3.0 Å 1/10** — 국소 기하만, 촉매 배위 확립 아님.
- **그러나 절단면은 아니다:** 배위된 인산은 정상+Mg 5/5 **D16(위 14/15, tRNA 33/34)**, 셔플+Mg 5/5 **D8(위 22/23, tRNA 41/42)** — 모델링한 36/37 경계(2OST Ca²⁺ 자리; 경계 인산 = 위 18 P 또는 아래 13 P, 10/10 Mg 모델에서 위 18 P가 더 가까움)에서 Mg은 14.3–14.8 Å / 19.4–19.8 Å 떨어짐. 서열이 뒤섞이면 포켓이 **8 bp** 이동. **AF3는 인터페이스 지표에서 제안된 서열 특이성을 재현하지 못함**(감사 결론; 모든 지표 균일하지 않음).

### 2.3 2OST 참조 DNA (R, 202008, 이종 DNA 비교군) — 신뢰할 만한 도킹 예측 없음

| 지표 (5모델) | 값 |
| --- | --- |
| ipTM / pTM | **0.13–0.26** (평균 0.196) / 0.58–0.67 |
| PAE 최소 / 중앙값 단백질→DNA | **11.4–29.8 Å** / 23.0–31.5 Å |
| DNA pLDDT / 단백질 pLDDT | 39.9–47.2 / 75.9–78.2 |
| 접촉 <4 Å / <2 Å | 0–152 / 0–5 (m0–m2만) |
| 최소 원자 거리 | **0.77–52.56 Å** — m0–m2: 0.77–1.21 Å (Arg44–DC6 OP2), **m3–m4: 52.56·40.37 Å 완전 이탈(접촉 0)** |
| 촉매 삼원체 → DNA | 3.17–74.82 Å (m0–m2 3.17–4.15; m3–m4 59–75) |
| has_clash (전역 플래그) | 0.0 (5/5) |

- **이종 DNA 비교군이며 결정구조 양성 대조가 아니다**: 2OST 결정 DNA는 2-nt 돌출 말단의 27-bp 듀플렉스(체인 Y·Z 각 29 nt, Z가 2 nt 어긋남)·GC 62.1%, 입력은 Y 가닥의 blunt 29-bp 듀플렉스·GC 41.4%(정상 tRNA 유전자 29-mer와 같은 GC); EFP01 뉴클레아제 125 aa vs I-Ssp6803I 150 aa(동일성 26.1%).

### 2.4 7조건 ipTM 순서

**셔플+Mg 0.762 (0.74–0.77) > 셔플 0.660 (0.64–0.70) > 정상+Mg 0.540 (0.50–0.60) > 정상 0.340 (0.31–0.38) > 2OSTref 0.196 (0.13–0.26) ≈ pre-tRNA536 0.188 (0.10–0.27) > tRNA73 0.114 (0.09–0.15)**

상위 4개 DNA 조건과 하위 3조건 사이는 모든 쌍에서 범위 비겹침(탐색적 기술통계; RNA 대 dsDNA는 비등가).

### 2.5 `has_clash = 0.0`(전역 플래그) vs 전역 임계치 이하 국소 중원자 겹침 — 35모델 전수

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

- **`has_clash`는 AF3의 전역(체인별) 충돌 플래그**다(공개 AF3 코드[12]: 고분자 단백질/RNA/DNA 원자쌍 **1.1 Å** 이내·같은 체인 인접 잔기 제외를 충돌로 보고, 한 체인의 충돌 원자가 **100개 초과** 또는 체인 원자의 **50% 초과**일 때만 표시). 위 국소 중첩은 이 전역 임계치보다 훨씬 작아 **전역 충돌 임계치 이하의 국소 중첩(local overlaps below global clash thresholds)** — 플래그 값과 양립한다.
- `ranking_score`는 공식 합성식 `0.8·ipTM + 0.2·pTM + 0.5·fraction_disordered − 100·has_clash`이며 저장된 2자리 값으로 재계산하면 **정확 일치 6/35, 2자리 일치 28/35, 불일치 7/35**(평균 |잔차| 0.003143, 최대 0.008 — N+Mg m4: 계산 0.548→0.55 vs 저장 0.54), 2자리 입력·출력 반올림으로 설명된다. pTM 항 때문에 순서가 ipTM과 다를 수 있음(예: 2OSTref 0.22–0.34 vs tRNA73 0.16–0.21) — **공식 산식상 예상되는 순위–계면 지표 불일치이며 알고리즘 결함 아님**.
- 겹침 다발 잔기: **Arg44 (30)**, Arg53 (8), Arg66 (8), Asn59 (8), Gln106 (7), Arg57 (7), Arg43 (6), Ala93 (5), Gly92 (4), Arg107 (3), Glu94 (3). 117쌍 중 인산 O/P 81, 당(프라임 원자) **15**, 염기 **21**(티민 C7 메틸 9쌍 포함 — v1.2.0에서 당→염기 재분류).

### 2.6 그림 4장 (300 dpi PNG + PDF — v1.2.0에서 재생성)

- **그림 1** `figures/fig1_factorial_iptm_pae.png` — 7조건 ipTM / PAE 최소(양방향) + dsDNA 4조건 2×2 팩토리얼 상호작용.
- **그림 2** `figures/fig2_mg_coordination.png` — Mg²⁺ 1차 껍질·최근접 DNA 인산·브리지 산점도·29-bp 레지스터.
- **그림 3** `figures/fig3_clash_mismatch.png` — `has_clash=0.0` vs 재계산 국소 겹침(로그 y축; 2OSTref m3–m4 이탈 포함).
- **그림 4** `figures/fig4_residue_plddt_contacts.png` — 잔기별 pLDDT·접촉 히트맵·촉매 거리.

---

## 3. 패키지 구성

| 경로 | 내용 |
| --- | --- |
| `MANUSCRIPT.md` | 영문 원고(초록·문서정보표·버전 이력·Ⅰ–Ⅶ장·부록 A 35모델 전체 표·부록 B 판정표·부록 C 용어) — 업데이트 스탬프 포함 |
| `MANUSCRIPT_KO.pdf` | 국문 완역 18쪽(표지·문서정보표·핵심요약·그림 1–4·표 1–12·Ⅴ 한계·참고문헌·부록) — 업데이트 스탬프가 표지·문서정보표(표 1)·모든 페이지 머리글/꼬리글·버전 이력에 기재 |
| `figures/` | 그림 1–4 (300 dpi PNG + 벡터 PDF, v1.2.0에서 재생성 — PDF 삽입 이미지와 픽셀 단위 일치 검증) |
| `data/verified_numbers.json` | 단일 파생 수치 파일: 35모델 행, 조건별 범위·평균, 2×2 팩토리얼, 10개 비교, Mg²⁺ 기하, 겹침 분석, 잔기 프로파일, 체인 검증·재배치, 입력 검사, Phase 1 스냅샷, v1.2.0 새 블록(ranking_score 검사·교차쌍 계수·브리지 민감도·원자 분류) |
| `data/phase1/` | `verification_summary.json`, `inputs_validation.json`, `novelty_ledger.json` (Phase 1 스냅샷) |
| `inputs/` | 제출 AF3 작업 요청 JSON 7종, `CONJ202_sequences.fasta`(9레코드), `README_inputs.md` |
| `results/sha256_manifest.txt` | v1.2.0 추적 파일 전체의 SHA-256 무결성 매니페스트 |
| `scripts/` | `01_analyze_af3_35models.py`(재계산), `02–05_make_fig*.py`(그림 1–4), `06_build_ko_pdf.py`(국문 PDF), `07_verify_package.py`(검증), `08_write_manuscript_md.py`(영문 원고 생성), `README.md` |
| `docs/phase1-audit-2026-12-28.md` | Phase 1 감사 보고서 |
| `CITATION.cff` · `NOTICE.md` · `LICENSE` · `LICENSE-DATA` · `terms_of_use.md` | 인용 정보(version 1.2.0), 고지·출처, CC BY 4.0, AF3 약관 |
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

- 업데이트 스탬프는 `CONJ202_UPDATE_TS`(기본 `2026-12-28 23:15 KST`)로 01·06·07·08 스크립트에서 바꿀 수 있다.
- 01 스크립트는 원시 AF3 출력을 읽기만 하며 복사·저장하지 않는다(작업 재실행 없음; v1.2.0은 파생 지표 정의를 교정해 `data/verified_numbers.json`·그림 1–4·PDF를 재생성).
- 글꼴은 `CONJ202_FONT_DIR` → `assets/fonts` → `../../reports/assets/fonts` → 시스템 글꼴 디렉터리 순으로 폴백 탐색하며, 한국어 폰트를 찾지 못하면 빌드/검증이 명시적으로 실패한다(빈 글꼴 디렉터리 오통과 없음).

---

## 5. 정직한 범위 (한눈에)

- 습식 실험·절단 화학 없음; AF3 점수는 인터페이스 예측 신뢰도이지 측정된 결합 세기가 아니다. **조건당 단일 seed(5 diffusion sample = 실질 n=1/조건; 조건·seed 효과 분리 불가)** — 모든 5/5·25/25·35/35 계수는 탐색적 기술통계.
- RNA 기질 2종(tRNA73·pre-tRNA536): **신뢰할 만한 상호작용 예측 없음**. RNA 기질은 29 bp dsDNA와 길이·구조·예측 난도가 달라 **비등가 비교**이며, pre-tRNA536의 RNA pLDDT 22.7–23.8은 RNA 비결합 증거로 쓰지 않음 → **RNA 기질 배제 — 근거 부족 / DNA 기질·절단 위치·촉매 기전 — 근거 부족**.
- dsDNA에서 2OST형 Mg²⁺ 국소 기하(≤2.6/≤3.8 Å 기준 10/10, 인산 쪽 임계 의존: ≤3.2 Å 6/10)는 **국소 기하만**; **AF3는 인터페이스 지표에서 제안된 29 bp 서열 특이성을 재현하지 못함**(ipTM·pair ipTM·PAE 셔플 25/25 교차쌍, 두 Mg 상태; +Mg²⁺ 염기 접촉 0/25·최소 거리 0/25는 정상 우세; 효소의 생화학적 비특이성 주장 아님). 이종 2OST 참조 DNA도 신뢰할 만한 도킹 없음(양성 대조 아님: 결정 27 bp+2-nt 돌출·GC 62.1% vs 입력 blunt 29 bp·41.4%).
- `has_clash = 0.0`은 **전역 충돌 플래그**(고분자 원자쌍 1.1 Å 이내, >100 원자 또는 체인 >50%)일 뿐 겹침 없음이 아님(29/35 모델에 전역 임계치 이하 국소 중첩, 최소 0.59 Å). 구조 템플릿 미제공(`useStructureTemplate: false` = 추론 시 템플릿 차단; MSA·학습 기억 유지). **계획된 후속 작업: N+Mg/S+Mg 교차-seed 바꿔치기 — PENDING, NOT YET RUN.**
- 선행 감사 0팀은 2026-12-28 검색 공개 인덱스 한정(우선권 주장 아님). **v1.0.0 공개 프리프린트 — GitHub Release v1.0.0 (id 500355961) · Zenodo v1.0.0 Version DOI 10.5281/zenodo.25705364 (Concept DOI 10.5281/zenodo.25705363; Zenodo record 25705364). v1.1.0 Major Revision은 GitHub main(커밋 67e792f1…)에 반영; v1.2.0 교정 개정은 로컬 전용(미push; Release·tag·Zenodo 없음).**
