# 🧬 Claude Conjecture #202 — phage tRNA 삽입물을 자르는 PD-(D/E)XK 뉴클레아제 · 1단계 정밀 해부 및 AF3 준비

> **업데이트: 2026-12-28 23:15 KST** (v1.2.0 교정 반영 — 조성 오타·2OST DNA 기재·템플릿 표현 정리; Phase 1 원본 2026-12-28 12:11 KST, 수치 변경 없음)
>
> 작성: **Gilboda, Ph.D.** — 길보다 1인 연구실 배경 조사 (Phase 1, 로컬 전용 — 브라우저·메일·GitHub push·Zenodo·AF3 제출 없음)
> 원문: https://conjectures.claude.com/genome-gazing/202 — *"Some inserts in phage tRNA transcripts may be excised by a protein rather than a ribozyme"*, **Version 3**, released 2026-12-17T16:20:59Z
> 검증 태그: `[원문확인]` 원문/페이지 직접 확인 · `[API실측]` 공개 API 직접 호출 · `[계산]` 본 보고서 스크립트 재현 · `[미확인]` 재현 못 함

| 항목 | 값 |
| --- | --- |
| **업데이트** | **2026-12-28 23:15 KST** (v1.2.0 교정 반영; Phase 1 원본 12:11 KST) |
| 난제 | **#202** · `splicing` · v3 · **conjecture (Open)** · related 83, 113, 29, 138 |
| 제목 | Some inserts in phage tRNA transcripts may be excised by a protein rather than a ribozyme |
| 카드 | "Protein-based tRNA splicing could extend beyond archaea and eukaryotes to the viruses of bacteria." |
| 원문 해시 | `content_sha256: 16335696b592fbdb365ad7c9e4766ed5691da0277eb1d8e89615fc8d849ec7d8` (page.json md5 `ac18aedc…`) |
| 대표 단백질 | **`YP_009788421.1`** (UniProt `A0A288TXW0`, 125 aa, *Enterococcus phage EFP01*, `HOR47_gp109`) |
| 대표 게놈 | **`NC_047796.1`** (EFP01, 155,053 bp) · tRNA-Asn(GTT) 73 nt, 삽입물 463 nt |
| 참조 구조 | PDB **`2OST`** (I-Ssp6803I, 3.1 Å, tetramer + 29-bp DNA + Ca²⁺) · UniProt `Q57253` |
| 선행 감사 | **0팀** (공개 인덱스 기준, 2026-12-28 12:05 KST) |
| AFDB 템플릿 순환 | **해당 없음** — `A0A288TXW0` AFDB 모델 없음(HTTP 404; InterPro `in_alphafold: false`) · PF11645 PDB 구조는 2OST 단 하나 |
| **AF3 결정력** | **4.5/5** — 폴드·DNA 표적 기하·anticodon 결합·삽입물 stem 인식은 시험 가능하나 **절단 화학(RNA 가수분해) 자체는 AF3로 증명 불가**, 536-nt RNA 접힘 신뢰도가 관건 |
| 준비된 입력 | AF3 v3 JSON **10종** (`inputs/`), 전부 문법 검증 통과 · **미제출** · 총 2,774 토큰 |
| 1순위 JSON | `inputs/af3_202_nuclease_tRNA73_native_notemplate.json` (seed 202001) |

---

## 0. 한 줄 결론

**"EFP01 게놈 `NC_047796.1`에서 125 aa PD-(D/E)XK 뉴클레아제(`YP_009788421.1`, PF11645)가 73-nt tRNA-Asn(GTT) 유전자의 36/37번 위치에 들어간 463-nt 삽입물을 인코딩한다는 원문의 전제를 게놈 수준에서 재구성·확인했고, 삽입물 말단–anticodon 8-bp stem 규칙도 7/8(3/3 + 4/5, G–U 포함)로 부합하며 RNAfold MFE(−124.3 kcal/mol)에서도 anticodon 34–36이 삽입물 497–499와 쌍을 이룬다. 성숙 tRNA 73 nt는 `NC_106557.1`의 주석 tRNA-Asn(gtt) 73 nt와 100% 동일하다. 뉴클레아제는 PF11645 HMM 98.0 bits(E 2.5×10⁻³²), I-Ssp6803I(2OST) 촉매 잔기 D36/Q49/K51에 대응하는 D22/Q35/K37이 보존된다. 선행 감사 0팀. 다만 원문 통계(417 삽입물 등)와 메타게놈 서열은 비공개로 `[미확인]`이며, 2OST의 Ca²⁺가 DNA 17/18번(anticodon 직후 = tRNA 36/37) 인산에 배위된다는 구조적 정합성은 이번에 직접 실측했다. AF3 입력 10종(단백질 125 aa × tRNA 73 / pre-tRNA 536 / 29-bp dsDNA + 조성 동일 셔플·anticodon 치환·MG 대조)을 준비·검증했다. AF3 결정력 4.5/5."**

---

## 1. 확인한 사실

### 1.1 원문 상태·스냅샷 (2026-12-28 11:45 KST 라이브) `[원문확인]`

| 항목 | 값 |
| --- | --- |
| 제목 | Some inserts in phage tRNA transcripts may be excised by a protein rather than a ribozyme |
| 카드 | "Protein-based tRNA splicing could extend beyond archaea and eukaryotes to the viruses of bacteria." |
| 버전 | **Version 3** (kind `first`, note 없음), released **2026-12-17T16:20:59Z**; index `first_released_at` 2026-12-16T07:00:25Z |
| 상태 | `status: conjecture` · **Open** (`is_work_active` 없음, `status_changed_at: null`) |
| 섹션 | `splicing` · related 83, 113, 29, 138 |
| 페이지 블록 | sig · sum · fig · **ev-pairing** · **ev-excision** · **ev-ribozyme** · **ev-rejoining** · questions(2) · refs(12) · data(dat1–dat7) |
| 파일 | `figure.svg`, `figures/ev-pairing-chart.svg`, `figures/ev-excision-chart.svg`, `figures/ev-ribozyme-chart.svg`, `share.png` |
| 사이트 인덱스 | revision `1797962665`, 270건 — `202`: current_version 3, `conjecture`, `splicing`; index md5 `1d577443…` (스카우팅 12-28 05:44 스냅샷과 동일) |
| 저장 | `data/page-202-v3.live.json`, `data/conjecture-202.html`, `data/site-index.live.json`, `data/figure.svg`, `data/figures/` |

- 원문은 **AlphaFold/PDB/AFDB 기반 구조 예측을 전혀 사용하지 않음** — 서열·계통·Rfam·read 통계만. 구조 도구 사용은 참조 구조 2OST 인용뿐. `[원문확인]`

### 1.2 원문 주장·수치 전표 `[원문확인]`

| # | 주장 | 원문 수치 |
| --- | --- | --- |
| C1 | 메타게놈 split tRNA 검색 | split tRNA 유전자 **5,813** → 삽입물(≥300 nt, PF11645 단백질) **862**(619 클러스터 @90% identity) → 이번 계열 **417**(median 480 nt) · **33**가지 anticodon · **36/37번 위치** 사이에 삽입 · BHB 모티프 **8/417** · 삽입물 없는 ortholog 81개와 비교 |
| C2 | anticodon 염기쌍 | 삽입물 끝 3 nt가 자기 anticodon과 쌍(G–U 포함) **83%** vs 끝을 맞바꾼 대조 **7%** · IMG/VR held-out 클러스터 **87/100** · **343/417**이 8쌍 중 ≥7쌍 stem |
| C3 | RNA-seq 환형 junction | 양 rumen tRNA-Lys(UUU) 삽입물: 정확 junction 8 fragment(+1–2 nt 짧은 것 9) · 146개 축산 gut 메타전사체 → 303 삽입물 조사 · 정확 junction **31/303**(그중 15개만 fragment >1종) · **102** fragment(100개 매핑 중 72 distinct) vs unspliced 19,939 · 맞춤 DNA **0** junction(DNA unspliced 4,327 vs RNA 3,985) · 추가 140 RNA run/36 project → **71** read, **21/303**(13 신규) — 71 중 56이 DNA 없는 한 cow project · tmRNA 대조 거의 0 · 다른 RNA의 삽입물 유사 stem 170개는 드문 부정확 junction만 |
| C4 | 리보자임 부재 | Rfam 박테리아·고세균 모델 417개 무매치 · 소형 리보자임 21 모델 → 138 삽입물 유의 매치 0 · excised 31개도 group I/II 무매치, 소형 리보자임 15.7 vs 셔플 16.2 · Patescibacteria group I 모델(4 intron): left-out 30–75 bits이지만 417/303엔 ≤13.4 vs 셔플 14.5(84개) · group I tRNA intron 끝 G **332/333** vs excised 31 중 G **1/31**, 417 중 **98/417** · 유전자 앞뒤 여백 ~29/13 nt vs 관련 group I 129/53 nt |
| C5 | tRNA 반쪽 재결합 | joined fragment는 insert-free 대립유전자로 설명(**74/75**) · 18 RNA-seq run(204 Gb)에서 삽입물 보유 phage 유래 joined fragment 0 · 성숙 tRNA 희소(**4/11,078**) · *Synechocystis* tRNA-fMet joined 0.2% vs 2–31% |
| Q1 | 후속 질문 1 | homing endonuclease가 DNA에서 삽입물을 퍼뜨리면서 RNA에서도 자르는가? (CasΦ 이중 절단; *M. jannaschii* EndA 조상 가설) |
| Q2 | 후속 질문 2 | tRNA 수리 효소가 phage의 삽입물 내성을 돕는가? (PrrC; T4 tRNA ligase 대체) |

**원문 스스로 적은 한계** `[원문확인]`: *"Anticodon pairing could reflect selection for an unbroken stem rather than a splicing role, because neighboring positions paired about as often. Only 13 of 31 apparently excised inserts in a separate set had fully paired stems."* / *"The junctions could be reverse-transcription artifacts, because the same libraries showed template switching in another RNA. Junctions were not significantly more frequent at inserts than at similar RNA stems when those controls included one DNA-encoded repeat."* / *"The searches cannot exclude a novel, degenerate or trans-acting ribozyme. Stop codons interrupt the endonuclease gene in 4 of 31 apparently excised inserts."* / *"Cutting without rejoining, known in bacteria [8], remains a strong rival to splicing."*

**데이터 블록이 링크한 핵심 accession**: `NC_047796.1` (EFP01), `2OST` (I-Ssp6803I), SRA sheep rumen `SRR39172674/620/663`·DNA `SRR39369009/002`, 프로젝트 `PRJNA1478216`·`PRJNA1458678` 등. `[원문확인]`

---

## 2. 선행연구 · 경쟁 감사 전수조사 — **공개 인덱스 기준 0팀**

> 원장: `results/novelty_ledger.json` · 원시 응답 `data/novelty/*.json`

| 소스 | 검색 (2026-12-28 11:50–12:05 KST) | 결과 |
| --- | --- | --- |
| DataCite | `"genome-gazing/202"`(0) · `"Claude Conjecture 202"`(0) · `"Claude Conjecture #202"`(0) · `PF11645`(0) · `YP_009788421`(0) · `A0A288TXW0`(0) · `NC_047796`(0) · `2OST endonuclease`(0) · `"tRNA" + homing endonuclease + insert + phage`(0) · `"PD-(D/E)XK" + tRNA`(0). `"Claude Conjectures"` 89건 전수 확인(전부 다른 난제 감사·기존 문헌; #202 없음). sanity check: `"I-Ssp6803I"` 1건 = 2OST 구조 논문 레코드(감사 아님) | **0** `[API실측]` |
| Zenodo | API **HTTP 403** ("unusual traffic from your network") — 직접 조회 불가 → **DataCite API로 대체**(Zenodo DOI는 DataCite 등록) | `[미확인]`(Zenodo 자체 검색) |
| GitHub repo | `genome-gazing 202`(0) · `conjecture 202`(576 — 전부 무관 수학) · `PF11645`(0) · `PDDEXK_5`(0) · `YP_009788421`(0) · `A0A288TXW0`(0) · `NC_047796`(0) · `EFP01 phage`(0) · `tRNA homing endonuclease insert phage`(0) · `I-Ssp6803I`(0) | **0** `[API실측]` |
| GitHub issues | `"genome-gazing/202"`(0) · `"PF11645"`(0) · `"YP_009788421"`(0) · `"A0A288TXW0"`(0) · `"NC_047796"`(0) · `"tRNA" "homing endonuclease" phage insert`(1 — 2015 SO 온톨로지 이슈, 무관) | **0** `[API실측]` |
| Europe PMC | `"Claude Conjecture" AND 202`(0) · `"conjecture 202"`(0) · `YP_009788421`(0) · `A0A288TXW0`(0) · `NC_047796`(0). `"Claude Conjecture(s)"` = **1** (Liu H. 프리프린트 리뷰 "From 270 Claude Conjectures to Eight Questions for Cancer Genetics" — 감사 아님). `PF11645` 7건·`I-Ssp6803I` 23건·`EFP01 phage` 11건은 전부 기존 문헌 | **0** `[API실측]` |
| OpenAlex | `Claude Conjecture 202` 5,897(전부 무관 수학/기타) · `PF11645` 3(기존 문헌) · `NC_047796` 0 · `phage tRNA ... homing endonuclease` 386(기존 문헌) → #202 감사 **0** | **0** `[API실측]` |
| Crossref | `Claude Conjecture 202` 418,835(무관) · `PF11645` 8,717(무관) · `phage tRNA splicing homing endonuclease insert` 1,518,065(기존 문헌) → #202 감사 **0** | **0** `[API실측]` |
| 허브 리더보드 | Pinho `leaderboard_100.json` 100건에 **#202 없음** · EvoMeter 125건에 **#202 없음** | **0** `[계산]` |
| 웹 검색 | `"genome-gazing/202" OR "Claude Conjecture 202" …` → 카탈로그·기존 tRNA/HE 문헌뿐. `atomgrants.com/grant/anthropic-phage-trna-protein-excision-conjecture` — Anthropic Exploration Grant 목록 미러(독립 감사 아님; 지원금 $120,000 + Claude credits $100,000, 2026-12-17 접수 개시) | **0** `[검색]` |

**판정**: `#202`는 2026-12-28 현재 **공개 인덱스 기준 선행 감사 0팀**. 공개 12일째. GitHub code search(인증)·X/Bluesky·미공개 프리프린트·Zenodo 자체 검색은 `[미확인]`.

---

## 3. 핵심 분자 재검증 (공개 데이터·로컬 계산)

### 3.1 게놈·단백질 실측 `[API실측]` `[계산]`

| 항목 | 값 |
| --- | --- |
| 게놈 | **`NC_047796.1`** — *Enterococcus phage EFP01*, complete genome, **155,053 bp**, circular; `KY549443.1`과 동일(RefSeq provisional) |
| 분류·유래 | *Herelleviridae · Brockvirinae · Schiekvirus EFP01*; host *Enterococcus faecium* PFL01; 하수(sewage), Suwon, South Korea, 2014-12-15 |
| 뉴클레아제 CDS | **105,353..105,730 (+)** — 378 nt(375 nt coding + TGA stop) · locus `HOR47_gp109` / `EFP01_109` · GeneID 54978547 |
| 단백질 | **`YP_009788421.1`** 125 aa (SHA-256 `20a4e879…619c58`) — RefSeq "hypothetical protein"; UniProt **`A0A288TXW0`** "PD(D/E)XK endonuclease domain-containing protein"; proteome UP000224269 |
| tRNA 주석 | RefSeq EFP01 게놈에 **tRNA feature 0건** — 분할 tRNA는 원문도 적었듯 주변에서 재구성해야 함 |
| 도메인 주석 | Pfam **PF11645 (PDDEXK_5, PD-(D/E)XK endonuclease)** ×1 · InterPro **IPR021671** · **IPR011856** (tRNA endonuclease-like domain superfamily) · Gene3D 3.40.1350.10 · GO:0003676(nucleic acid binding, IEA) · InterPro `in_alphafold: false`, `structures: 0`, `similar_proteins: 489` |

```
>YP_009788421.1 hypothetical protein HOR47_gp109 [Enterococcus phage EFP01] (125 aa)
MLAFLEQGYNVLTPYGDCERYDFVADIKGNLVRIQVKTSKLARRGNGFNFSMRSSNRQNGAILHHRYTKEE
IDFFATYYQDKCYLVPVEECGAEKTLRLDPPENGQRYSMAEDYELEVMLKRYYG
```
(연속 서열: `MLAFLEQGYNVLTPYGDCERYDFVADIKGNLVRIQVKTSKLARRGNGFNFSMRSSNRQNGAILHHRYTKEEIDFFATYYQDKCYLVPVEECGAEKTLRLDPPENGQRYSMAEDYELEVMLKRYYG` — `data/YP_009788421.1.faa`, `inputs/CONJ202_sequences.fasta`, SHA-256 `20a4e879…619c58`)

### 3.2 분할 tRNA-Asn(GTT) 재구성 — 삽입물 463 nt, 성숙 tRNA 73 nt `[계산]` `[API실측]`

삽입 없는 근연 *Enterococcus* phage(예: `NC_129615.1` PEf771, `NC_129838.1` EFGrNG)와의 국소 정렬로 경계를 잡았다 — 두 게놈 모두 EFP01의 뉴클레아제 ORF가 있던 자리에 서열이 없고, 좌우 flank만 97–100% 일치한다(`NC_129615.1` 국소 정렬: 상류 77 nt 100%, 하류 155 nt 97%). 이를 기준으로:

| 구간 (EFP01 좌표, 1-based, +) | 길이 | 내용 |
| --- | ---: | --- |
| 105,242..105,277 | 36 | tRNA **5′ exon** (tRNA 위치 1–36; 3′ 말단 3 nt = anticodon **GTT**) |
| **105,278..105,740** | **463** | **삽입물** — 선도부 75 nt + 뉴클레아제 ORF 378 nt(105,353..105,730) + 꼬리 10 nt |
| 105,741..105,777 | 37 | tRNA **3′ exon** (tRNA 위치 37–73) |
| 합 | 536 | pre-tRNA 전사체 |

- **성숙 tRNA = 73 nt** (`NC_047796.1` 105,242..105,277 + 105,741..105,777):
  `TTCACCTATGATGAAACGGTATCATGACTGGCTGTTAACCAGTTCTTGTAGGTTCAAGTCCTGCTAGGTGAGT`
  - RNA: `UUCACCUAUGAUGAAACGGUAUCAUGACUGGCUGUUAACCAGUUCUUGUAGGUUCAAGUCCUGCUAGGUGAGU`
  - anticodon 34–36 = **GUU** → **tRNA-Asn(GTT)** · 3′ 말단 71–73 = `AGU` (discriminator U73; **CCA 비암호화**).
  - **독립 확인**: `NC_106557.1` (*Enterococcus phage vB_OCPT_CCS1*) `complement(48347..48419)` 주석 **tRNA-Asn(gtt), 73 nt** (Aragorn 1.2, GeneID 303558812)의 역상보가 이 73 nt와 **100% 일치**. BLASTn 76-nt 질의 결과 상위 30건(조회 상한) 전부 *Enterococcus* phage 게놈에 100% 매치.
  - RNAfold MFE **−22.1 kcal/mol**: `(((((((((((((......))))).((((((.......))))))...(((((.......))))))))))))).` — acceptor 1–8/65–72 (8 bp), D-arm 9–13/20–24, anticodon arm 26–31/39–44, variable 45–47, T-arm 48–52/60–64.
- **삽입물 8-bp stem 규칙 검증** (원문 Fig. 2a; G–U 포함):
  - anticodon 34–36 `GUU` ↔ 삽입물 마지막 3 nt 105,738–740 `AGC`: **3/3** (G34–C740, U35–G739 wobble, U36–A738) `[계산]`
  - 삽입물 첫 5 nt `TTTTC` (105,278–282) ↔ 삽입물 −8..−4 `TAGAA` (105,733–737): **4/5** (`TTTTC` vs 역향 `AAGAT`: T–A, T–A, T–G, T–A, C–T ✗) → **총 7/8** (원문 "343/417이 8쌍 중 ≥7쌍" 범주에 부합) `[계산]`
  - **RNAfold MFE(536 nt pre-tRNA) = −124.3 kcal/mol**에서도 anticodon 34–36 이 정확히 삽입물 499–497과 쌍(G–C, U–G, U–A), 33이 3′ exon 500과, 삽입물 37–39가 496–494와, 40–41이 90–89와 쌍 `[계산]`
  - 원문 중앙값 대비 EFP01 특징: 선도부 **75 nt**(원문 중앙값 ~29 nt), 꼬리 **10 nt**(~13 nt) — EFP01 삽입물이 상대적으로 긴 편.
- **참고**: 원문 "Inputs"는 417 clade 구성원을 ENA/JGI/NCBI/IMG·VR에서 얻고 "비교 대상"으로 EFP01을 들었다. EFP01 삽입물 자체가 417에 포함되는지는 페이지에 명시되어 있지 않지만, 서열 특징(위치 36/37, PF11645, 3/3 anticodon + 7/8 stem)은 clade 규칙과 일치한다. `[원문확인]` `[계산]`

### 3.3 뉴클레아제 도메인·촉매 잔기 — PF11645 HMM·정렬 `[계산]`

PF11645.16 HMM(138 match states, GA 26.1)으로 `YP_009788421.1` 스캔:

| 지표 | 값 |
| --- | ---: |
| 전장 hit 점수 | **98.0 bits** (bias 0.0), E = **2.47×10⁻³²** |
| 도메인 | score 97.8 · i-E **2.75×10⁻³²** · envelope **1–117** · 정렬 2–116 · HMM 16–137 |
| 해석 | EFP01 단백질은 138 HMM 열 중 **16–137**에만 정렬(HMM 1–15 열 결실) — 125 aa vs I-Ssp6803I 150 aa |

**I-Ssp6803I(2OST) 촉매 잔기와의 HMM 열 대응** (`Q57253` 150 aa 기준, Zhao et al. 2007 EMBO J):

| I-Ssp6803I (2OST) | HMM 열 (보존도) | EFP01 대응 | 비고 |
| --- | ---: | --- | --- |
| D8 (α1, 촉매) | 8 (D 12/13, E 1) | **없음**(열 1–15 결실) | EFP01 N-말단이 14–15 aa 짧음 |
| E11 (α1, 촉매) | 11 (E 11/13; 2OST는 E11Q 변이) | **없음** | 〃 |
| D36 (β2, Ca²⁺ 배위) | 36 (D 13/13) | **D22** | 핵심 금속 배위 |
| Q49 (β3, Ca²⁺ 배위 아마이드) | 49 (Q 13/13) | **Q35** | |
| K51 (β3, 일반 염기) | 51 (K 13/13) | **K37** | |
| D31 (보존 산성) | 31 (D 10/13 + E 2/13) | **D17** | |
| D40 (보존 산성) | 40 (D 9/13 + E 2/13) | **D26** | |

- HMM 열 양쪽 존재 115열에서 EFP01–I-Ssp6803I 정렬 identity **26.1%**(30/115) — 같은 Pfam 패밀리, 원거리 상동.
- **EFP01 촉매 후보 = D22 · Q35 · K37** (＋곁가지 D17 · D26). N-말단 α1의 D8/E11 상당 잔기는 정렬되지 않아, EFP01이 125-aa 짧은 형으로 α1의 산성 쌍을 달리 쓰거나 잃었을 가능성 — AF3 폴드·DNA 복합체에서 D17/D26 위치로 확인할 관찰거리.
- ⚠️ HMM 열 대응은 서열 기반 추정이며 실제 3D 배치는 AF3/구조로만 확인 가능.

### 3.4 참조 구조 2OST — I-Ssp6803I (PDB 직접 측정) `[API실측]` `[계산]`

| 항목 | 값 |
| --- | --- |
| PDB | **2OST** — "The structure of a bacterial homing endonuclease: I-Ssp6803I", X-RAY 3.1 Å, released 2007-03-20 (Zhao, Bonocora, Shub, Stoddard; EMBO J 2007, doi 10.1038/sj.emboj.7601672, PMID 17410205) |
| 단백질 | I-Ssp6803I (UniProt `Q57253`, 150 aa; PDB construct 151 aa: M0/G1 태그) · **tetramer** (chains A–D) |
| DNA | **27 bp duplex + 2-nt overhangs** — chain Y `GAGGCCTTCGGGCTCATAACCCGAAGGGA` (1–29), chain Z `TCTCCCTTCGGGTTATGAGCCCGAAGGCC` (30–58; Z가 2 nt 5′ 어긋나 27 bp만 쌍을 이룸; GC 62.1%) |
| 이온 | **Ca²⁺ 2개** (A501, B502) — 활성부위당 1개 |
| 결정 construct 변이 | E11Q(촉매 불활성화) · L16M · L21M · F55K (PDB validation report) |
| 촉매 잔기(문헌) | **D8 · E11 · D36 · Q49 · K51** — D36·Q49가 Ca²⁺ 배위, K51이 일반 염기; D8·E11은 α1 (E11Q·D8A 촉매 불활성) |

2OST chain A 활성부위 직접 거리(측정):

| 촉매 잔기 | 원자 | 상대 | 거리 (Å) |
| --- | --- | --- | ---: |
| Ca²⁺ A501 | CA | Y18 OP1 (DNA) | **2.40** |
| D36 | OD2 | Ca²⁺ A501 | 2.27 |
| Q49 | OE1 | Ca²⁺ A501 | 2.26 |
| V50 | O | Ca²⁺ A501 | 2.27 |
| D36 | OD1 | Y18 OP1 | **2.90** |
| Q49 | OE1 | Y18 OP1 | **3.23** |
| K51 | NZ | Y18 P | **6.65** |
| Q11(E11Q) | OE1 | Y18 OP1 | 6.73 |
| D8 | OD1 | Y18 P | 8.31 |

- **좌표 정합**: 2OST DNA top strand(Y)에서 tRNA-fMet anticodon `CAT`는 **15–17번**; Ca²⁺가 배위된 인산은 **Y18 OP1** = anticodon 바로 다음 결합(17–18) — 즉 **tRNA 위치 36/37 경계**다. 원문이 "endonuclease가 anticodon 근처 DNA를 자른다"고 한 부위가 바로 이 삽입물이 들어가는 자리와 같다. `[계산]`
- 2OST DNA는 게놈에 없는 **intron-excised allele** 합성 construct다: *Synechocystis* PCC 6803 게놈(`NC_000911.1`)에서 2OST의 29-mer 완전 일치는 0건이고, 127,561 부근(intron 보유 판본, tRNA-fMet 영역)에 12-mer 수준 부분 일치만 있다. `[계산]`
- 2009 JMB 활동 논문(Zhao, Pellenz, Stoddard; PMID 19038269): I-Ssp6803I는 **17 bp** 특이성, D8·E11·D36·Q49·K51 모두 촉매 필수; K51M·E11Q도 DNA 결합은 유지(Kd ~50–350 nM).

### 3.5 AFDB / PDB / 템플릿 순환성 점검 `[API실측]`

| 대상 | 상태 |
| --- | --- |
| `A0A288TXW0` in AFDB | **HTTP 404 → 모델 없음**; InterPro `in_alphafold: false` |
| PDB에서 PF11645 | RCSB 검색 `annotation_id = PF11645` → **2OST 단 1건** |
| AFDB의 PF11645 다른 구성원 | 일부 존재(예: `A0A0D8ZU93`, 163 aa, `AF-A0A0D8ZU93-F1` v6); T7 protein 5.3(`P03798`)·`A0A6M9Z3P4`은 모델 없음(404) |
| 참조 `Q57253` in AFDB | `AF-Q57253-F1` v6 존재(참조용) |
| **템플릿 순환 판정** | **대표 단백질은 AFDB 모델이 없어 AFDB 템플릿 순환은 해당 없음.** 다만 AF3가 PDB 2OST(I-Ssp6803I–DNA)나 다른 PF11645 AFDB 모델을 템플릿으로 잡을 수 있으므로, **본 입력 10종 전부 `useStructureTemplate: false`**(추론 시 템플릿 차단; 입력 MSA·학습 기억 유지)로 고정 |

### 3.6 원문 417 삽입물·read 통계 재현 가능성

- 메타게놈 417 삽입물의 개별 서열/accession은 페이지에 없다(원문은 "ENA, JGI, NCBI, assembled public reads"에서 얻었다고만 서술). 862 삽입물–619 클러스터–417 clade, 83%/7%, 87/100, 343/417, 8/417, 31/303, 102 fragment, 3,985 vs 4,327, 13.4 vs 14.5, 332/333, 1/31, 98/417, 74/75, 4/11,078 등은 **본 단계에서 독립 재현 불가 `[미확인]`**.
- 대신 **양성 대조 하나는 직접 확인**: 2OST의 촉매 Ca²⁺ 자리(17/18 인산)가 anticodon 바로 뒤이며, EFP01 삽입물의 8-bp stem이 anticodon을 포함해 형성된다는 점(§3.2)이 원문의 핵심 구조 가설과 정합.

---

## 4. 반증(Falsification) 표 — 원문 주장별 판정

| ID | 원문 주장 | 우리 검정 | 결과 | 판정 |
| --- | --- | --- | --- | --- |
| F1 | 5,813 split tRNA → 862 삽입물(619 클러스터) → 417 clade(median 480 nt), 33 anticodon, 36/37 삽입 | 데이터 비공개 | — | `[미확인]` |
| F2 | 삽입물 끝 3 nt–anticodon 쌍 83% vs 7%; held-out 87/100; 343/417 ≥7/8 | EFP01 사례: **3/3 (G–U 포함) · 7/8**; RNAfold MFE도 34–36↔499–497 성립 | 사례 부합 | **부분 지지(사례 1개)** `[계산]` |
| F3 | 8/417 BHB | 데이터 비공개 | — | `[미확인]` |
| F4 | RNA 환형 junction 31/303, 102 fragment, matched DNA 0 | 데이터 비공개(read) | — | `[미확인]` |
| F5 | Rfam 리보자임 무매치(13.4 vs 14.5), group I 3′G 332/333 vs 1/31 | 데이터 비공개 | — | `[미확인]` |
| F6 | tRNA 반쪽 재결합 미검출; insert-free allele 설명 74/75 | 데이터 비공개 | — | `[미확인]` |
| F7 | EFP01(`NC_047796.1`)에 PF11645 뉴클레아제 + 분할 tRNA | CDS 105,353..105,730 125 aa = PF11645 (98.0 bits); tRNA-Asn(GTT) 73 nt(CCS1 주석과 100% 일치); 삽입 463 nt at 36/37 | 지지 | **지지** `[API실측]` `[계산]` |
| F8 | 삽입물 3′ 끝이 anticodon과 쌍(H–stem) | G34–C740 · U35–G739(wobble) · U36–A738; 첫 5 nt 4/5; MFE −124.3에서 쌍 성립 | 지지 | **지지(사례)** `[계산]` |
| F9 | 삽입물이 PD-(D/E)XK homing endonuclease clade | PF11645 · HMM 98.0 bits · I-Ssp6803I 촉매 D36/Q49/K51↔D22/Q35/K37 보존 | 지지 | **지지** `[계산]` |
| F10 | 단백질이 실제로 RNA를 잘라 삽입물을 excise | in silico 구조 검증만 가능(AF3 미제출) | — | **미결(습식실험)** |
| F11 | 원문 한계: junction RT artifact 가능, 재결합 미증명, cutting-without-rejoining 경쟁 가설 | 원문 그대로 | 열린 문제 | **미결** |

---

## 5. 전략 판단 — AF3 예상 결정력 **4.5/5**

**강점**
1. 공개 12일째 **선행 감사 0팀**; 원문은 구조 예측을 전혀 하지 않아 **첫 구조 감사** 자리가 비어 있다.
2. 대표 서열·경계·anticodon·stem·도메인·촉매 잔기가 전부 실측 확보 — 125 aa + 73 nt tRNA + 463-nt 삽입물(536-nt pre-tRNA)로 **토큰이 작다**(198–661; 서버 한도 5,000 대비 여유).
3. 2OST(I-Ssp6803I–29 bp DNA, 3.1 Å)라는 같은 Pfam 패밀리의 **직접 참조 구조**와 촉매 거리 기준값이 있어 AF3 결과를 정량 비교할 수 있다.
4. AFDB 모델 없음(404) → 추론 시 템플릿 차단(`useStructureTemplate: false`; MSA·학습 기억 유지)이 자연스럽고, 입력 전부 이 설정으로 순환성 차단.

**약점 (냉정하게)**
1. **핵심 주장은 RNA 절단 활성** — AF3는 결합·배치의 구조적 타당성만 보여 줄 수 있고 가수분해 화학은 증명 불가.
2. 536-nt pre-tRNA의 AF3 RNA 접힘 신뢰도가 낮을 수 있어(대형 RNA) "결합 없음"과 "RNA 접힘 실패"를 구분하기 어렵다.
3. EFP01 단백질의 N-말단이 I-Ssp6803I보다 14–15 aa 짧고 α1 D8/E11 상당 잔기가 정렬되지 않아, 활성부위 해석에 불확실성이 있다(촉매 후보 D22/Q35/K37 + D17/D26).
4. 메타게놈 417 삽입물 서열이 비공개 — clade 수준 MSA·보존도 재계산은 Phase 2(공개 DB 회수) 몫.

**점수**: 스카우팅 5/5 → 본 해부에서 **4.5/5**로 조정. (+) 폴드·DNA 표적 기하(2OST 정합)·anticodon 결합·삽입물 stem 인식·anticodon 특이성 5가지를 직접 읽을 수 있음. (−) 절단 화학·536-nt RNA 접힘 신뢰도·α1 잔기 부재.

**남은 빈자리**
1. `YP_009788421.1`의 **첫 구조 모델**(apo 125 aa)과 2OST 정합 폴드.
2. **자기 tRNA 유전자 29-bp dsDNA** 복합체 — 절단면(17/18 = anticodon 36/37) 정합·D22/Q35/K37 거리.
3. **anticodon–삽입물 stem(8 bp)** 인식과 성숙 tRNA anticodon arm 결합.
4. Phase 2: 공개 DB(ENA/JGI/IMG·VR)에서 417 삽입물 회수 → clade MSA로 D22/Q35/K37·stem-짝 잔기 보존 계산.

---

## 6. Phase 2용 준비물 — AlphaFold Server v3 JSON 10종 (미제출)

`research/conjecture-202/inputs/` 참고 (`README_inputs.md`, `CONJ202_inputs_metadata.json`, `CONJ202_sequences.fasta`, `results/inputs_validation.json`).

| # | 파일 | seed | 체인 → 토큰 | template | 역할 |
| :-: | --- | ---: | --- | :-: | --- |
| 1 | **`af3_202_nuclease_tRNA73_native_notemplate.json`** ★ | 202001 | 125 aa + RNA 73 → **198** | `false` | 성숙 tRNA-Asn(GUU) anticodon arm/loop 결합 |
| 2 | `af3_202_nuclease_tRNA73_shuffled_notemplate.json` | 202002 | 125 + 73 → **198** | `false` | 조성 동일 셔플 음성 대조 (A17 C14 G18 U24; identity 24.7%, LCS 5) |
| 3 | `af3_202_nuclease_tRNA73_anticodonSwap_notemplate.json` | 202003 | 125 + 73 → **198** | `false` | anticodon 34–36 `GUU→UGU` (조성 동일, 2 nt 차) — anticodon 특이성 |
| 4 | **`af3_202_nuclease_pretRNA536_native_notemplate.json`** ★ | 202004 | 125 + RNA 536 → **661** | `false` | 전구체 pre-tRNA 536 nt(삽입물 포함) — 실제 기질 |
| 5 | `af3_202_nuclease_pretRNA536_shuffled_notemplate.json` | 202005 | 125 + 536 → **661** | `false` | ④ 조성 동일 셔플 (A190 C78 G106 U162; identity 27.6%, LCS 9) |
| 6 | **`af3_202_nuclease_dsDNA29_native_notemplate.json`** ★ | 202006 | 125 + 29 + 29 → **183** | `false` | 자기 tRNA 유전자 20–48번 29 bp dsDNA(양성 대조) |
| 7 | `af3_202_nuclease_dsDNA29_shuffled_notemplate.json` | 202007 | 125 + 29 + 29 → **183** | `false` | ⑥ 조성 동일 셔플(top A6 C6 G6 T11; bottom=revcomp; identity 24.1%, LCS 5) |
| 8 | `af3_202_nuclease_dsDNA29_2OSTref_notemplate.json` | 202008 | 125 + 29 + 29 → **183** | `false` | 2OST 참조 DNA 29 bp |
| 9 | `af3_202_nuclease_monomer_notemplate.json` | 202009 | 125 → **125** | `false` | apo 단량체 fold |
| 10 | `af3_202_nuclease_dsDNA29_native_MG_notemplate.json` | 202010 | 125 + 29 + 29 + MG 1 → **184** | `false` | ⑥ + Mg²⁺ 1개(금속 자리 탐침) |

**검증 결과** (`scripts/03_validate_inputs.py` → `results/inputs_validation.json`): 10/10 JSON 파싱 · `dialect: alphafoldserver` · `version: 3` · top-level list 1 job · `name` `[A-Za-z0-9_]+` · seed 10개 전부 고유 · 단백질 20종 표준 AA · RNA `ACGU` · DNA `ACGT` · 모든 `proteinChain` `useStructureTemplate: false` · DNA 두 가닥 revcomp 일치 · 조성 동일 셔플(길이·조성 100% 일치) · anticodon 치환(조성 일치, 34·35 2 nt) · `dsDNA29 native top = tRNA 유전자 20–48`(anticodon 15–17) · 2OST top = entity 1 · 오류 **0**.

**서열 (top strand 5′→3′)**
- 단백질 125 aa: `MLAFLEQGYNVLTPYGDCERYDFVADIKGNLVRIQVKTSKLARRGNGFNFSMRSSNRQNGAILHHRYTKEEIDFFATYYQDKCYLVPVEECGAEKTLRLDPPENGQRYSMAEDYELEVMLKRYYG`
- 성숙 tRNA 73 nt (RNA): `UUCACCUAUGAUGAAACGGUAUCAUGACUGGCUGUUAACCAGUUCUUGUAGGUUCAAGUCCUGCUAGGUGAGU`
- tRNA73 shuffled: `UUUUUCUGCGCUCGUUUACAUCGCGCGCAGGCCAAUUAAUGUAUUCUAUUGUUGGGCAAAGACGAGAGGUUAA`
- tRNA73 anticodonSwap: `UUCACCUAUGAUGAAACGGUAUCAUGACUGGCUUGUAACCAGUUCUUGUAGGUUCAAGUCCUGCUAGGUGAGU`
- pre-tRNA 536 nt: `inputs/af3_202_nuclease_pretRNA536_native_notemplate.json` (36 + 463 + 37)
- dsDNA29 native: top `TATCATGACTGGCTGTTAACCAGTTCTTG` / bottom `CAAGAACTGGTTAACAGCCAGTCATGATA`
- dsDNA29 shuffled: top `GACCGGTCATTATTCTCTGATGCTGTATA` / bottom `TATACAGCATCAGAGAATAATGACCGGTC`
- 2OST ref DNA: top `GAGGCCTTCGGGCTCATAACCCGAAGGGA` / bottom `TCCCTTCGGGTTATGAGCCCGAAGGCCTC`

**판독 포인트**
1. **202009(apo)**: 125 aa가 PD-(D/E)XK core(3-layer α/β/α) fold인지, N-말단 α1이 짧아진 형태인지, pLDDT.
2. **202006(DNA 양성 대조)**: 29-bp dsDNA가 촉매면 위에 놓이는가(ipTM·PAE). D22/Q35/K37 Cα·측쇄 → DNA 인산 최소 거리를 2OST 기준(D36 OD1–OP1 2.90 Å · Q49 OE1–OP1 3.23 Å · K51 NZ–P 6.65 Å · E11Q OE1–OP1 6.73 Å · D8 OD1–P 8.31 Å)과 비교. **절단면이 anticodon 직후(29-mer 17/18)**에 오는지 — 2OST Ca²⁺가 Y18 OP1에 배위된 기하와 정합?
3. **202006 vs 202007 vs 202008**: 셔플이 같은 포켓·좌표에 들어오면 서열 특이 결합 근거로 쓰지 않는다(자기반증). 202008은 효소 간 표적 창 정합 점검.
4. **202001 vs 202002/202003**: 단백질이 anticodon arm/loop에 앉는가; D22/Q35/K37이 anticodon 34–36 또는 그 인산 골격에 닿는가; 셔플·anticodon 치환 대비 붕괴 여부.
5. **202004 vs 202005**: 536-nt pre-tRNA에서 8-bp 삽입물 stem이 접히는가(RNA pLDDT), 단백질이 stem 또는 36/37 exon 경계에 앉는가. **RNA 접힘 실패와 결합 부재 구분 주의.**
6. **202010 vs 202006**: Mg²⁺가 D22·Q35·DNA 인산 근처(2OST Ca 자리)에 오는가.
7. AF3는 구조적 타당성만 — 절단·결합 활성은 습식실험 몫.

---

## 7. 확인한 사실 / 미확인 항목 / 정직한 한계 (분리 요약)

### 7.1 확인한 사실 (`[원문확인]` `[API실측]` `[계산]`)
1. #202 v3, `conjecture` (Open), released 2026-12-17T16:20:59Z, content_sha256 `16335696…`; 페이지·인덱스 md5/해시가 스카우팅 스냅샷과 동일.
2. 공개 인덱스 기준 선행 감사 **0팀** (DataCite/GitHub/Europe PMC/OpenAlex/Crossref/허브/웹; Zenodo API는 403으로 DataCite 대체).
3. EFP01 게놈 `NC_047796.1`(155,053 bp)에서 뉴클레아제 CDS **105,353..105,730 (+)**, `YP_009788421.1` = **125 aa**, UniProt `A0A288TXW0`, Pfam **PF11645**, InterPro IPR021671·IPR011856, Gene3D 3.40.1350.10.
4. 분할 tRNA-Asn(GTT): 5′ exon 105,242..105,277 (36 nt), 3′ exon 105,741..105,777 (37 nt), 삽입물 105,278..105,740 (463 nt = 75 leader + 378 ORF + 10 trailer), 성숙 tRNA **73 nt**, anticodon **34–36 GTT**; `NC_106557.1`의 주석 tRNA-Asn(gtt) 73 nt와 **100% 동일**; RNAfold MFE −22.1.
5. 삽입물 stem: anticodon ↔ 삽입물 끝 3 nt **3/3** (G–C, U–G, U–A), 첫 5 nt ↔ −8..−4 **4/5** → **7/8**; 536-nt MFE(−124.3)에서도 성립.
6. PF11645 HMM 98.0 bits, E 2.5×10⁻³²; I-Ssp6803I 촉매 D36/Q49/K51 ↔ EFP01 **D22/Q35/K37**; D31/D40 ↔ D17/D26; α1 D8/E11 대응 없음; 정렬 identity 26.1%.
7. 2OST: 3.1 Å, tetramer, 27-bp duplex + 2-nt 돌출 DNA(29-nt 가닥 Y/Z, GC 62.1%), Ca²⁺ 2개; Ca²⁺–Y18 OP1 2.40 Å·D36 OD1–OP1 2.90 Å·Q49 OE1–OP1 3.23 Å·K51 NZ–P 6.65 Å; DNA anticodon 15–17, 절단면 17/18(= tRNA 36/37).
8. AFDB `A0A288TXW0` **모델 없음**(404); PF11645 PDB 구조는 **2OST 하나**; 입력 전부 `useStructureTemplate: false`.
9. AF3 입력 **10종** 생성·검증(오류 0, 총 2,774 토큰, seed 202001–202010 고유); 조성 동일 셔플 3종(tRNA 73, pre-tRNA 536, dsDNA 29) 검증 통과.

### 7.2 미확인 항목 (`[미확인]`)
1. 원문 통계 전부: 5,813/862/619/417, median 480 nt, 33 anticodon, 8/417 BHB, 83%/7%, 87/100, 343/417, 31/303, 102 fragment, 19,939, 3,985/4,327, 140 run/21 삽입물/71 read, Rfam 13.4/14.5, 332/333, 1/31, 98/417, 138 set, 146 samples/502 cases/1,564, 139/146, 4/11,078, 74/75, 0.2% vs 2–31%, 4/31 stop codon. 데이터 비공개.
2. 메타게놈 417 삽입물의 개별 서열·accession — 페이지에 없음 → clade MSA·보존도 재계산 불가.
3. Zenodo 자체 검색(API 403), GitHub code search(인증), X/Bluesky, 미공개 프리프린트.
4. EFP01 삽입물이 417 clade에 정식 포함되는지 — 원문 명시 없음(서열 특징은 부합).
5. NCBI BLASTP(nr/swissprot) 결과 — 원격 큐 대기 지연으로 완료 못 함(HMM·UniProt·InterPro로 대체).
6. 단백질의 RNA 절단 활성·결합 — 습식실험 영역, AF3 미제출.

### 7.3 정직한 한계·자기반증
1. **경계 재구성의존**: 5′/3′ exon 경계는 근연 phage(PEf771·EFGrNG)와의 정렬로 잡았고, 성숙 tRNA 73 nt는 CCS1 주석과 100% 일치하며 stem 쌍 규칙(7/8)도 지지하지만, 105,278/105,740 경계 자체가 원문이 공개한 좌표는 아니다.
2. **stem 수치는 서열 규칙 계산**: 7/8은 쌍 규칙으로 계산했고 RNAfold MFE(−124.3)가 anticodon 34–36↔497–499·37–39↔494–496을 재현했으나, MFE는 2차구조 예측일 뿐이다.
3. **촉매 잔기 대응은 HMM 열 기반**: EFP01의 α1 D8/E11 대응 부재와 125-aa 짧은 N-말단은 AF3·구조로만 확정 가능. EFP01 촉매 후보는 D22·Q35·K37(+D17·D26)이라는 가설.
4. **삽입물–anticodon stem을 "splicing 역할"로 단정 금지**: 원문 스스로 "인접 위치도 비슷하게 쌍을 이뤄 stem 유지 선택일 수 있음", "31개 중 13개만 완전 쌍"이라고 적었다.
5. **536-nt RNA의 AF3 예측 한계**: 전구체 pre-tRNA는 토큰은 작지만(661) 대형 RNA 접힘 신뢰도가 낮을 수 있어, 음성 결과를 "결합 없음"으로 해석하면 안 된다.
6. **202003 anticodon 치환**은 GUU→UGU(34·35 2 nt; 조성 동일)으로 anticodon 특이성만 본다 — 전체 anticodon arm 서열 특이성은 아님.
7. **202008 2OST 참조 DNA**는 2OST 원 결정의 27 bp+2-nt 돌출 말단(Y/Z 29-nt 가닥, GC 62.1%)을 blunt 29 bp(GC 41.4%)로 단순화 — 결정구조 양성 대조가 아닌 이종 DNA 비교군.
8. 본 보고서는 **AF3를 제출·실행하지 않았으며** 외부 push·DOI 발행·계정 로그인을 하지 않았다.

---

## 8. 파일 · 출처 인덱스

### 산출 파일 (`research/conjecture-202/`)
- `phase1-audit-2026-12-28.md` — 이 보고서
- `inputs/README_inputs.md` · `inputs/CONJ202_inputs_metadata.json` · `inputs/CONJ202_sequences.fasta`
- `inputs/af3_202_nuclease_tRNA73_native_notemplate.json` · `..._tRNA73_shuffled_notemplate.json` · `..._tRNA73_anticodonSwap_notemplate.json`
- `inputs/af3_202_nuclease_pretRNA536_native_notemplate.json` · `..._pretRNA536_shuffled_notemplate.json`
- `inputs/af3_202_nuclease_dsDNA29_native_notemplate.json` · `..._dsDNA29_shuffled_notemplate.json` · `..._dsDNA29_2OSTref_notemplate.json` · `..._dsDNA29_native_MG_notemplate.json`
- `inputs/af3_202_nuclease_monomer_notemplate.json`
- `results/inputs_validation.json` — AF3 입력 10종 검증(오류 0)
- `results/verification_summary.json` — 게놈·tRNA·HMM·2OST·신규성·AF3 숫자 통합
- `results/novelty_ledger.json` · `results/pf11645_hmm_YP_009788421.json` · `results/pf11645_I-Ssp6803I_2OST.json` · `results/pf11645_YP_009788421.1.json`
- `scripts/01_novelty_audit.py` · `02_make_inputs.py` · `03_validate_inputs.py` · `04_summary.py`
- `data/` — `page-202-v3.live.json` · `conjecture-202.html` · `site-index.live.json` · `figure.svg` · `figures/` · `share.png`
  `NC_047796.1.gb` · `NC_047796.1.fna` · `YP_009788421.1.faa` · `uniprot_A0A288TXW0.json` · `interpro_PF11645.json` · `interpro_IPR011856.json` · `interpro_protein_A0A288TXW0.json` · `PF11645.hmm.txt` · `PF11645_seed.txt` · `PF11645_seed_hmmaln.sto`
  `rcsb_entry_2OST.json` · `rcsb_polymer_entity_2OST_1/2/3.json` · `2OST.pdb` · `2OST.cif` · `afdb_A0A288TXW0.json` · `afdb_Q57253.json` · `rcsb_PF11645_entries.json`
  `NC_129615.1.gb` (PEf771) · `NC_129838.1.gb` (EFGrNG) · `NC_102779.1.gb` (iF6) · `NC_106557.1.gb` (vB_OCPT_CCS1) · `NC_000911.1.fna` (Synechocystis) · `uniprot_pf11645_search.json` · `blast_*.txt` · `novelty/`

### 핵심 출처 링크
- 난제: https://conjectures.claude.com/genome-gazing/202 · 페이지 API `https://conjectures.claude.com/data/c/202/v3/page.json`
- EFP01 게놈: https://www.ncbi.nlm.nih.gov/nuccore/NC_047796.1 · 뉴클레아제 `YP_009788421.1` · UniProt https://www.uniprot.org/uniprotkb/A0A288TXW0
- tRNA-Asn(gtt) 주석: https://www.ncbi.nlm.nih.gov/nuccore/NC_106557.1 (complement 48347..48419)
- 참조 구조: https://www.rcsb.org/structure/2OST · I-Ssp6803I `Q57253` · AFDB `AF-Q57253-F1`
- 문헌: Zhao et al. 2007 EMBO J `10.1038/sj.emboj.7601672` (PMC1864971) · Zhao, Pellenz & Stoddard 2009 JMB `10.1016/j.jmb.2008.10.096` (PMID 19038269) · Bonocora & Shub 2001 Mol Microbiol `10.1046/j.1365-2958.2001.02318.x` · Nakagawa et al. 2026 mSystems `10.1128/msystems.01536-25` · Orlowski et al. 2007 Bioinformatics `10.1093/bioinformatics/btm007`
- Pfam/InterPro: https://www.ebi.ac.uk/interpro/entry/pfam/PF11645/ · IPR021671 · IPR011856
- 그랜트 미러: https://atomgrants.com/grant/anthropic-phage-trna-protein-excision-conjecture

*작성: 2026-12-28 12:11 KST · Gilboda, Ph.D. · 길보다 1인 연구실 Phase 1 (로컬 전용, 외부 제출 없음)*
