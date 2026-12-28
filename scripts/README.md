# scripts/ — 재계산·그림·PDF·검증 (Claude Conjecture #202 독립 감사 패키지)

**업데이트: 2026-12-28 22:05 KST** · Version 1.1.0 Major Revision (로컬 전용 · 미투고; v1.0.0 공개본 DOI 10.5281/zenodo.25705364 · v1.1.0 DOI pending)

Python 3.12 (`numpy`, `matplotlib`, `reportlab`, `pymupdf`, `pypdf`, `fontTools`). 실행 순서:

| 단계 | 스크립트 | 입력 | 출력 |
| :-: | --- | --- | --- |
| 1 | `01_analyze_af3_35models.py` | 로컬 AF3 원시 출력 7폴더(`--af3-root`, 기본 `../../../research/conjecture-202`) + `inputs/` JSON | `data/verified_numbers.json` |
| 2 | `02_make_fig1_factorial.py` | `data/verified_numbers.json` | `figures/fig1_factorial_iptm_pae.{png,pdf}` |
| 3 | `03_make_fig2_mg.py` | 〃 | `figures/fig2_mg_coordination.{png,pdf}` |
| 4 | `04_make_fig3_clash.py` | 〃 | `figures/fig3_clash_mismatch.{png,pdf}` |
| 5 | `05_make_fig4_residues.py` | 〃 | `figures/fig4_residue_plddt_contacts.{png,pdf}` |
| 6 | `06_build_ko_pdf.py` | `data/verified_numbers.json`, `figures/*.png`, `../reports/assets/fonts/Noto*KR*.ttf` | `MANUSCRIPT_KO.pdf` |
| 7 | `07_verify_package.py` | 패키지 전체, PDF, `data/verified_numbers.json`, git | 표준출력 보고 (원하면 `--out PATH`로 JSON 저장; 저장소 밖 경로 권장) |
| 8 | `08_write_manuscript_md.py` | `data/verified_numbers.json` | `MANUSCRIPT.md` |

## 01_analyze_af3_35models.py

- 7조건 × 5모델 = **35모델** 전부에 대해 mmCIF 좌표, full-data JSON(토큰·두문자·PAE 행렬), summary confidences에서 지표를 재계산한다.
- 조건 설정(디렉터리·stem·seed·작업 이름·출력 체인 역할·예상 토큰/원자 수)은 스크립트 상단 `CONDITIONS`에 있고, **모델마다** mmCIF 서열과 토큰/원자 수로 체인 귀속을 assert한다. Mg²⁺ 작업 2건의 출력 체인 재배치(B = MG, C/D = DNA)도 여기서 잡힌다.
- `templates/` 디렉터리 부재, 35/35 mmCIF의 `_ma_template` 행 0, 입력 JSON과 `job_request.json`의 파싱 동등성 7/7을 검증한다.
- 지표: ipTM/pTM/ranking, chain-pair ipTM·PAE, full-data PAE 행렬 최소·중앙값(교차 확인), pLDDT(A all/Cα, NA, MG), 접촉 <4.0/<2.0/<1.5 Å, 염기 전용 접촉, 최소 원자 거리, 촉매 삼원체(D22/Q35/K37) 및 보조 산성(D17/D26) 거리, 36/37 경계 인산 거리, Mg²⁺ 배위 기하·브리지, 2×2 팩토리얼 표, 쌍별 비교(탐색적 기술 분리 — 단일 seed 의사반복; 추론적 순열확률 없음).
- 01 스크립트의 기본 스탬프는 `2026-12-28 13:25 KST`이며, v1.1.0에서는 `data/verified_numbers.json`을 재생성하지 않았다(수치·모델 JSON 불변). 06·07·08 스크립트의 업데이트 스탬프는 환경변수 `CONJ202_UPDATE_TS`(기본 `2026-12-28 22:05 KST`)로 바꿀 수 있다.
- **원시 AF3 출력은 이 스크립트가 읽기만 하며 저장하지 않는다**(약관상 재배포 금지).

## 02–05 그림 스크립트

- 각각 300 dpi PNG와 벡터 PDF를 함께 쓴다. 모든 수치는 `data/verified_numbers.json`에서 읽는다.
- Fig 1: 7조건 ipTM / PAE 최소(양방향) + dsDNA 4조건 2×2 팩토리얼 상호작용. Fig 2: Mg²⁺ 배위 기하·브리지·29-bp 레지스터. Fig 3: `has_clash=0.0` vs 재계산 겹침(로그 y축, m3–m4 이탈 포함). Fig 4: 잔기별 pLDDT·접촉·촉매 거리.

## 06_build_ko_pdf.py

- ReportLab A4 국문 완역(표지, 문서정보표, 초록, Ⅰ–Ⅶ장, 부록 A–C, 그림 1–4). 등록 폰트는 `reports/assets/fonts/Noto*KR*.ttf` (저장소 상대경로 `../../../reports/assets/fonts`).
- 글꼴에 없는 글자(U+207A ⁺, 이모지)는 `<super>2+</super>` 등으로 조판한다. 업데이트 스탬프 `업데이트: 2026-12-28 22:05 KST`가 표지·문서정보표(표 1)·모든 페이지 머리글/꼬리글·버전 이력에 들어간다. `VERSION = "v1.1.0"`.

## 07_verify_package.py

- PDF 페이지 수·바이트·SHA-256, 추출 텍스트의 금지 문자열(학위 표기 오류, 과장 표현, 금지 표현(코드포인트로 구성해 스크립트 자체에는 미포함)) 0건, 글꼴 글리프 커버리지(누락 0), 페이지 여백 초과 블록 0, 업데이트 스탬프가 전 페이지에 있는지, v1.1.0 개정 문구(단일 seed 주의·탐색적 기술통계·전역 충돌 임계치·ranking_score 공식·추론 시 템플릿 차단)가 한·영 원고에 있는지, `data/verified_numbers.json` 내부 정합(35모델·7조건·`_ma_template` 0·`templates/` 0·`has_clash` 0 35/35), `results/sha256_manifest.txt`의 모든 해시 일치·추적 파일 누락 없음, 시크릿/전화번호/이메일 패턴 0건, `git status` clean·2개 이상 커밋·추적 파일 수를 검사해 표준출력으로 보고한다(저장은 `--out PATH`; 저장소 안에 쓰면 git status가 더러워지므로 저장소 밖 경로를 권장).

## 08_write_manuscript_md.py

- `MANUSCRIPT.md`(영문, v1.1.0)을 `data/verified_numbers.json`에서 표·수치를 끌어와 생성한다. 표 11(35모델 전체 표)은 JSON의 `models`에서 자동 생성한다. 버전 `v1.1.0`, 업데이트 스탬프 기본 `2026-12-28 22:05 KST`(`CONJ202_UPDATE_TS`로 변경 가능).

## results/sha256_manifest.txt

- v1.1.0 추적 파일 전체(매니페스트 자신 제외)의 `<sha256>  <상대경로>` 목록. `LC_ALL=C sort` 순서. 07 스크립트가 해시 일치와 추적 파일 누락 여부를 검사한다.
