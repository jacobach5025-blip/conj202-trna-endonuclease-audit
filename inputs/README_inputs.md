# #202 phage tRNA 삽입물 PD-(D/E)XK 뉴클레아제 — 제출한 AlphaFold Server v3 입력 7종

> **업데이트: 2026-12-28 23:15 KST**
> 작성: Gilboda (@gilboda1), Ph.D. · 로컬 preprint 패키지(`publish/conj202-trna-endonuclease-audit/`) · **AlphaFold Server 제출 완료 7종(각 5모델, 35모델)**

## 무엇이 들어 있나

이 폴더의 JSON 7종은 AlphaFold Server v3에 실제로 제출한 작업 요청(`job_request.json`)과 파싱 동등성이 7/7 확인된 입력이다(`data/verified_numbers.json → input_checks`). 전부 `useStructureTemplate: false`, dialect `alphafoldserver`, version 3, 모델 seed 1개씩 고유하다.

| # | 파일 | seed | 작업 이름(`name`) | 체인 → 토큰 | 역할 |
| :-: | --- | ---: | --- | --- | --- |
| 1 | `af3_202_nuclease_tRNA73_native_notemplate.json` | 202001 | `CONJ202_nuclease_tRNA73_native` | 단백질 125 + RNA 73 → **198** | 성숙 tRNA-Asn(GUU) 73 nt RNA — RNA 음성 대조 1 |
| 2 | `af3_202_nuclease_pretRNA536_native_notemplate.json` | 202004 | `CONJ202_nuclease_pretRNA536_native` | 단백질 125 + RNA 536 → **661** | 인트론 포함 pre-tRNA-Asn(GTT) 536 nt(36+463+37) — RNA 음성 대조 2 |
| 3 | `af3_202_nuclease_dsDNA29_native_notemplate.json` | 202006 | `CONJ202_nuclease_dsDNA29_native` | 125 + 29 + 29 → **183** | 정상 29 bp(tRNA 유전자 20–48; 안티코돈 15–17 GTT) — 2×2 팩토리얼 |
| 4 | `af3_202_nuclease_dsDNA29_shuffled_notemplate.json` | 202007 | `CONJ202_nuclease_dsDNA29_shuffled` | 125 + 29 + 29 → **183** | 조성 동일 셔플 29 bp — 2×2 팩토리얼 |
| 5 | `af3_202_nuclease_dsDNA29_native_MG_notemplate.json` | 202010 | `CONJ202_nuclease_dsDNA29_native_MG` | 125 + 29 + 29 + MG 1 → **184** | 정상 29 bp + Mg²⁺ 1개 — 2×2 팩토리얼 |
| 6 | `af3_202_nuclease_dsDNA29_shuffled_MG_notemplate.json` | 202011 | `CONJ202_nuclease_dsDNA29_shuffled_MG` | 125 + 29 + 29 + MG 1 → **184** | 셔플 29 bp + Mg²⁺ 1개 — 2×2 팩토리얼 |
| 7 | `af3_202_nuclease_dsDNA29_2OSTref_notemplate.json` | 202008 | `CONJ202_nuclease_dsDNA29_2OSTref` | 125 + 29 + 29 → **183** | 이종 2OST 참조 29-bp dsDNA(I-Ssp6803I Y 가닥, blunt 29-mer) — 결정구조 양성 대조가 아닌 이종 DNA 비교군 (2OST 결정 DNA는 2-nt 돌출 말단의 27 bp·GC 62.1% vs 입력 blunt 29 bp·GC 41.4%) |

- 형식: top-level 1-element list · `dialect: "alphafoldserver"` · `version: 3` · `name`은 `[A-Za-z0-9_]+` · `modelSeeds` 문자열 1개 · 단백질 20종 표준 AA만 · RNA `ACGU`만 · DNA `ACGT`만 · 전부 `useStructureTemplate: false`.
- **출력 체인 재배치 주의:** Mg²⁺ 작업 2건(202010, 202011)은 제출 순서(단백질, DNA-top, DNA-bottom, MG)와 달리 AF3 출력 mmCIF가 **A = 단백질, B = MG(1원자), C = DNA-top, D = DNA-bottom**이다. 나머지 5건은 제출 순서대로 A = 단백질, (RNA 작업) B = RNA / (DNA 작업) B = top, C = bottom이다. 모든 지표는 출력 mmCIF로 검증한 역할 지도로 계산했다.

## 핵심 서열

- 단백질 125 aa (`YP_009788421.1`; UniProt `A0A288TXW0`):
  `MLAFLEQGYNVLTPYGDCERYDFVADIKGNLVRIQVKTSKLARRGNGFNFSMRSSNRQNGAILHHRYTKEEIDFFATYYQDKCYLVPVEECGAEKTLRLDPPENGQRYSMAEDYELEVMLKRYYG`
- 성숙 tRNA 73 nt (RNA):
  `UUCACCUAUGAUGAAACGGUAUCAUGACUGGCUGUUAACCAGUUCUUGUAGGUUCAAGUCCUGCUAGGUGAGU` (anticodon 34–36 `GUU`)
- pre-tRNA 536 nt (RNA) = 성숙 tRNA의 36/37 사이에 463-nt 삽입물(75 leader + 378 ORF + 10 trailer; 삽입물 첫 5 nt `UUUUC`, 끝 8 nt `UAGAAAGC`)이 들어간 형태. 전체 서열은 `af3_202_nuclease_pretRNA536_native_notemplate.json`과 `CONJ202_sequences.fasta`.
- 정상 29-bp dsDNA(조성 A6 C6 G6 T11, GC 41.4%): top `TATCATGACTGGCTGTTAACCAGTTCTTG` / bottom `CAAGAACTGGTTAACAGCCAGTCATGATA` (anticodon `GTT` = 15–17)
- 조성 동일 셔플 29-bp dsDNA(조성 A6 C6 G6 T11): top `GACCGGTCATTATTCTCTGATGCTGTATA` / bottom `TATACAGCATCAGAGAATAATGACCGGTC`
- `CONJ202_sequences.fasta`에는 위 서열 9개 레코드(단백질, tRNA73, pre-tRNA536, 정상 top/bottom, 셔플 top/bottom, 2OST top/bottom)가 들어 있다.

## 주의·한계

- 2OST 참조 DNA는 원 결정의 27 bp+2-nt 돌출 말단을 **blunt 29 bp**로 단순화했다. 정상/셔플 29-mer의 조성은 A6 C6 G6 T11(GC 41.4%), 2OST Y 가닥은 GC 62.1%다. 이 조건은 이종 DNA 비교군이며 결정구조 양성 대조가 아니다.
- pre-tRNA536의 536-nt RNA는 AF3 예측에서 접힘 신뢰도가 낮다(RNA pLDDT 22.7–23.8). “결합 없음”과 “RNA 접힘 실패”를 구분할 수 없다.
- Phase 1에서 준비만 하고 **제출하지 않은** 입력(단량체 202009, tRNA73 셔플 202002, 안티코돈 치환 202003, pre-tRNA536 셔플 202005)은 이 패키지에 포함하지 않는다. Phase 1 입력 검증 기록은 `data/phase1/inputs_validation.json`에 있다.
- AlphaFold Server 출력(mmCIF, full-data JSON, PAE 행렬, MSA)은 약관상 재배포하지 않는다(`terms_of_use.md`). 파생 수치는 `data/verified_numbers.json`에 있다.
