# scripts/ — 재계산·그림·PDF·검증 (Claude Conjecture #202 독립 감사 패키지)

**업데이트: 2026-12-28 23:15 KST** · Version 1.2.0 Correction revision (로컬 전용 · 미push; v1.1.0은 GitHub main 커밋 67e792f1; v1.0.0 공개본 DOI 10.5281/zenodo.25705364 · v1.2.0 DOI pending)

Python 3.12 (`numpy`, `matplotlib`, `reportlab`, `pymupdf`, `pypdf`, `fontTools`, `Pillow`). 실행 순서:

| 단계 | 스크립트 | 입력 | 출력 |
| :-: | --- | --- | --- |
| 1 | `01_analyze_af3_35models.py` | 로컬 AF3 원시 출력 7폴더(`--af3-root`, 기본 `../../../research/conjecture-202`) + `inputs/` JSON | `data/verified_numbers.json` |
| 2 | `02_make_fig1_factorial.py` | `data/verified_numbers.json` | `figures/fig1_factorial_iptm_pae.{png,pdf}` |
| 3 | `03_make_fig2_mg.py` | 〃 | `figures/fig2_mg_coordination.{png,pdf}` |
| 4 | `04_make_fig3_clash.py` | 〃 | `figures/fig3_clash_mismatch.{png,pdf}` |
| 5 | `05_make_fig4_residues.py` | 〃 | `figures/fig4_residue_plddt_contacts.{png,pdf}` |
| 6 | `06_build_ko_pdf.py` | `data/verified_numbers.json`, `figures/*.png`, 한국어 TTF(아래 글꼴 탐색) | `MANUSCRIPT_KO.pdf` |
| 7 | `07_verify_package.py` | 패키지 전체, PDF, `data/verified_numbers.json`, git | 표준출력 보고 (원하면 `--out PATH`로 JSON 저장; 저장소 밖 경로 권장) |
| 8 | `08_write_manuscript_md.py` | `data/verified_numbers.json` | `MANUSCRIPT.md` |

## 01_analyze_af3_35models.py

- 7조건 × 5모델 = **35모델** 전부에 대해 mmCIF 좌표, full-data JSON(토큰·두문자·PAE 행렬), summary confidences에서 지표를 재계산한다. 작업 재실행 없이 같은 원시 출력에서 다시 계산한다.
- 조건 설정(디렉터리·stem·seed·작업 이름·출력 체인 역할·예상 토큰/원자 수)은 스크립트 상단 `CONDITIONS`에 있고, **모델마다** mmCIF 서열과 토큰/원자 수로 체인 귀속을 assert한다. Mg²⁺ 작업 2건의 출력 체인 재배치(B = MG, C/D = DNA)도 여기서 잡힌다.
- `templates/` 디렉터리 부재, 35/35 mmCIF의 `_ma_template` 행 0, 입력 JSON과 `job_request.json`의 파싱 동등성 7/7을 검증한다.
- 지표: ipTM/pTM/ranking, chain-pair ipTM·PAE, full-data PAE 행렬 최소·중앙값(교차 확인), pLDDT(A all/Cα, NA, MG), 접촉 <4.0/<2.0/<1.5 Å, 염기 전용 접촉, 최소 원자 거리, 촉매 삼원체(D22/Q35/K37) 및 보조 산성(D17/D26) 거리, 36/37 경계 인산 거리, Mg²⁺ 배위 기하·브리지, 2×2 팩토리얼 표, 쌍별 비교(탐색적 기술 분리 — 단일 seed 의사반복; 추론적 순열확률 없음).
- **v1.2.0 교정**: ① 36/37 경계 인산 후보를 **위 18 P + 아래 13 P**로 정정(5′-인산 방향; 아래 q는 위 30−q와 쌍 → 아래 13 P가 같은 17|18 단계; 이전 v1.1.0은 아래 12 P로 한 뉴클레오타이드 어긋남). 25/25 DNA 모델(10/10 Mg²⁺ 모델)에서 최솟값은 위 18 P로 `junction_definition`에 기록. ② 잔기별 접촉 빈도는 **반올림 전** 최소 거리로 임계치 비교(셔플 res108 <4 Å 0.40→0.60; res98 <2 Å 0.00→0.20; `min_dist_na_mean` 자체는 종전과 동일). ③ Mg²⁺ 브리지는 단백질 쪽 **≤2.6 Å**·DNA 인산 쪽 ≤3.8 Å로 직접 평가(이전 코드는 3.0 Å 배위 껍질 임계를 상속)하고 인산 쪽 임계 민감도(≤3.8 Å 10/10, ≤3.5 Å 9/10, ≤3.2 Å 6/10, ≤3.0 Å 1/10)를 `mg_geometry.bridge_sensitivity_phosphate`에 기록. ④ `ranking_score_check`(정확 6/35, 2자리 일치 28/35, 불일치 7/35, 평균 |잔차| 0.003143, 최대 0.008 N+Mg m4), `shuffle_vs_native_cross_pairs`(Mg 상태별 25교차쌍 계수), `clash_analysis.atom_class_counts`(인산 81·당 15·염기 21, 티민 C7 메틸 9쌍은 염기) 블록을 추가.
- 스탬프는 환경변수 `CONJ202_UPDATE_TS`(기본 `2026-12-28 23:15 KST`)이며 01·06·07·08 모두 같은 기본값을 쓴다.
- **원시 AF3 출력은 이 스크립트가 읽기만 하며 저장하지 않는다**(약관상 재배포 금지).

## 02–05 그림 스크립트

- 각각 300 dpi PNG와 벡터 PDF를 함께 쓴다. 모든 수치는 `data/verified_numbers.json`에서 읽는다.
- Fig 1: 7조건 ipTM / PAE 최소(양방향) + dsDNA 4조건 2×2 팩토리얼 상호작용 — v1.2.0에서 “stronger interface”→ “higher interface prediction confidence”, 수프타이틀의 “template-free”를 `useStructureTemplate: false`(추론 시 템플릿 차단; MSA·학습 기억 유지 각주)로 교체.
- Fig 2: Mg²⁺ 배위 기하·최근접 DNA 인산·브리지 산점도·29-bp 레지스터 — v1.2.0에서 “bound”, “bridge forms”, “binds” 문구 제거, 패널 C 제목에 브리지 기준(≤2.6 Å / ≤3.8 Å), 각주에 인산 쪽 임계 민감도 추가.
- Fig 3: `has_clash=0.0` vs 재계산 겹침(로그 y축, m3–m4 이탈 포함) — v1.2.0에서 원자 분류 수정(티민 C7 메틸 → 염기; 인산 81·당 15·염기 21, 총 117).
- Fig 4: 잔기별 pLDDT·접촉·촉매 거리 — v1.2.0에서 반올림 전 임계치를 쓴 접촉 빈도 히트맵(셔플 res108 0.40→0.60).

## 06_build_ko_pdf.py

- ReportLab A4 국문 완역(표지, 문서정보표, 초록, Ⅰ–Ⅶ장, 부록 A–C, 그림 1–4).
- **글꼴 폴백(v1.2.0)**: `CONJ202_FONT_DIR` → `assets/fonts` → `../../reports/assets/fonts` → `/usr/share/fonts/pickle-hwp` → `/usr/share/fonts/truetype/noto` → `/usr/share/fonts/opentype/noto` → `~/.fonts` → `~/.local/share/fonts` 순으로 탐색하고, 굵기별로 인접 굵기(Medium→Regular 등)로 폴백한다. 한국어 TTF를 어디서도 찾지 못하면 `RuntimeError`로 명시 실패한다. 빌드 시 실제 해석된 글꼴 경로를 출력한다.
- 글꼴에 없는 글자(U+207A ⁺, 이모지)는 `<super>2+</super>` 등으로 조판한다. 업데이트 스탬프 `업데이트: 2026-12-28 23:15 KST`가 표지·문서정보표(표 1)·모든 페이지 머리글/꼬리글·버전 이력에 들어간다. `VERSION = "v1.2.0"`.

## 07_verify_package.py

- PDF 페이지 수·바이트·SHA-256, 추출 텍스트의 금지 문자열(학위 표기 오류, 과장 표현, 영문 금지 표현 2종 등(문자열은 코드에서 결합해 스크립트 자체에는 미포함)) 0건, 글꼴 글리프 커버리지(누락 0; **글꼴이 하나도 없으면 통과가 아니라 실패 — 빈 글꼴 디렉터리 오통과 제거**, 스팬 글꼴의 cmap이 없으면 누락으로 계산), 페이지 여백 초과 블록 0, 업데이트 스탬프가 전 페이지에 있는지, **PDF에 삽입된 그림 4장의 픽셀이 `figures/*.png`와 픽셀 단위로 일치**하는지, v1.2.0 개정 문구(단일 seed 주의·탐색적 기술통계·공식 1.1 Å has_clash 정의·6/35·28/35 ranking_score 검사·브리지 민감도·13 P 경계·이종 DNA 비교군·후속 PENDING)가 한·영 원고에 있는지, `data/verified_numbers.json` 내부 정합(35모델·7조건·`_ma_template` 0·`templates/` 0·`has_clash` 0 35/35 및 v1.2.0 파생 검사: ranking check (6,28,7,0.003143,0.008), junction top18 10/10, 브리지 민감도 10/9/6/1, 원자 분류 81/15/21/117, 교차쌍 21→0·13→15, res108 0.6·res98 0.2), `results/sha256_manifest.txt`의 모든 해시 일치·추적 파일 누락 없음, 시크릿/전화번호/이메일 패턴 0건, `git status` clean·2개 이상 커밋·추적 파일 수를 검사해 표준출력으로 보고한다(저장은 `--out PATH`; 저장소 안에 쓰면 git status가 더러워지므로 저장소 밖 경로를 권장).

## 08_write_manuscript_md.py

- `MANUSCRIPT.md`(영문, v1.2.0)을 `data/verified_numbers.json`에서 표·수치를 끌어와 생성한다. 표 11(35모델 전체 표)은 JSON의 `models`에서 자동 생성한다. 버전 `v1.2.0`, 업데이트 스탬프 기본 `2026-12-28 23:15 KST`(`CONJ202_UPDATE_TS`로 변경 가능). v1.2.0에서 과잉 해석 문구(“sequence-agnostic phosphate-anchored dsDNA docking mode” 등)를 제거·철회하고 정확한 교차쌍 계수·검사 수치를 본문에 반영.

## results/sha256_manifest.txt

- v1.2.0 추적 파일 전체(매니페스트 자신 제외)의 `<sha256>  <상대경로>` 목록. `LC_ALL=C sort` 순서. 07 스크립트가 해시 일치와 추적 파일 누락 여부를 검사한다.
