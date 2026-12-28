#!/usr/bin/env python3
# 업데이트: 2026-12-28 23:15 KST
"""06_build_ko_pdf.py — Claude Conjecture #202 (phage tRNA-insert PD-(D/E)XK nuclease) 독립 감사논문
국문 PDF 빌더 (ReportLab). 결과는 publish/conj202-trna-endonuclease-audit/MANUSCRIPT_KO.pdf.

입력: data/verified_numbers.json (수치는 전부 이 JSON에서 포맷), figures/fig1–fig4 (*.png).
폰트: reports/assets/fonts/Noto*KR*.ttf.
"""
import os
import json

from reportlab.lib.pagesizes import A4
from reportlab.lib.colors import HexColor, white
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.enums import TA_LEFT, TA_JUSTIFY, TA_RIGHT
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib.fonts import addMapping
from reportlab.platypus import (BaseDocTemplate, PageTemplate, Frame, Paragraph, Spacer, PageBreak,
                                CondPageBreak, Table, TableStyle, Image, KeepTogether, Flowable,
                                NextPageTemplate)

UPDATE_TS = os.environ.get("CONJ202_UPDATE_TS") or "2026-12-28 23:15 KST"
VERSION = "v1.2.0"
V1_DOI = "10.5281/zenodo.25705364"
V1_CONCEPT_DOI = "10.5281/zenodo.25705363"
DATADATE = "2026-12-28"

HERE = os.path.dirname(os.path.abspath(__file__))
PKG = os.path.dirname(HERE)
ROOT = os.path.dirname(os.path.dirname(PKG))
FONT_DIR = os.path.join(ROOT, "reports", "assets", "fonts")
CHART_DIR = os.path.join(PKG, "figures")
DATA_PATH = os.path.join(PKG, "data", "verified_numbers.json")
OUT_PDF = os.path.join(PKG, "MANUSCRIPT_KO.pdf")

# ---- robust font fallback (v1.2.0): search several directories, fall back per weight,
# and abort loudly if no Korean-capable TTF is found (never silently use a Latin-only font).
FONT_CANDIDATE_DIRS = [
    os.environ.get("CONJ202_FONT_DIR", ""),
    os.path.join(PKG, "assets", "fonts"),
    os.path.join(ROOT, "reports", "assets", "fonts"),
    "/usr/share/fonts/pickle-hwp",
    "/usr/share/fonts/truetype/noto",
    "/usr/share/fonts/opentype/noto",
    os.path.expanduser("~/.fonts"),
    os.path.expanduser("~/.local/share/fonts"),
]
FONT_FILES = {
    "NotoSansKR": ["NotoSansKR-Regular.ttf", "NotoSansCJKkr-Regular.ttf"],
    "NotoSansKR-Medium": ["NotoSansKR-Medium.ttf", "NotoSansKR-Regular.ttf", "NotoSansCJKkr-Regular.ttf"],
    "NotoSansKR-Bold": ["NotoSansKR-Bold.ttf", "NotoSansKR-Medium.ttf", "NotoSansKR-Regular.ttf", "NotoSansCJKkr-Regular.ttf"],
    "NotoSerifKR-Regular": ["NotoSerifKR-Regular.ttf", "NotoSerifCJKkr-Regular.ttf"],
    "NotoSerifKR-SemiBold": ["NotoSerifKR-SemiBold.ttf", "NotoSerifKR-Bold.ttf", "NotoSerifKR-Regular.ttf", "NotoSerifCJKkr-Regular.ttf"],
    "NotoSerifKR-Bold": ["NotoSerifKR-Bold.ttf", "NotoSerifKR-SemiBold.ttf", "NotoSerifKR-Regular.ttf", "NotoSerifCJKkr-Regular.ttf"],
    "NotoSerifKR-Black": ["NotoSerifKR-Black.ttf", "NotoSerifKR-Bold.ttf", "NotoSerifKR-Regular.ttf", "NotoSerifCJKkr-Regular.ttf"],
}
FONT_FALLBACK_CHAIN = {
    "NotoSansKR-Medium": ["NotoSansKR", "NotoSansKR-Bold"],
    "NotoSansKR-Bold": ["NotoSansKR-Medium", "NotoSansKR"],
    "NotoSerifKR-SemiBold": ["NotoSerifKR-Bold", "NotoSerifKR-Regular"],
    "NotoSerifKR-Bold": ["NotoSerifKR-SemiBold", "NotoSerifKR-Regular"],
    "NotoSerifKR-Black": ["NotoSerifKR-Bold", "NotoSerifKR-Regular"],
}


def resolve_fonts():
    found = {}
    for logical, candidates in FONT_FILES.items():
        chosen = None
        for cdir in FONT_CANDIDATE_DIRS:
            if not cdir or not os.path.isdir(cdir):
                continue
            for fn in candidates:
                p = os.path.join(cdir, fn)
                if os.path.isfile(p) and os.path.getsize(p) > 0:
                    chosen = p
                    break
            if chosen:
                break
        found[logical] = chosen
    if not found.get("NotoSansKR") or not found.get("NotoSerifKR-Regular"):
        raise RuntimeError(
            "Korean fonts not found. Set CONJ202_FONT_DIR or install NotoSansKR/NotoSerifKR TTFs in: "
            + ", ".join(d for d in FONT_CANDIDATE_DIRS if d))
    for name, chain in FONT_FALLBACK_CHAIN.items():
        if not found.get(name):
            for c in chain:
                if found.get(c):
                    found[name] = found[c]
                    break
    return found


FONT_PATHS = resolve_fonts()
for name, path in FONT_PATHS.items():
    pdfmetrics.registerFont(TTFont(name, path))
addMapping("NotoSansKR", 0, 0, "NotoSansKR")
addMapping("NotoSansKR", 1, 0, "NotoSansKR-Bold")
addMapping("NotoSansKR", 0, 1, "NotoSansKR")
addMapping("NotoSansKR", 1, 1, "NotoSansKR-Bold")
addMapping("NotoSerifKR", 0, 0, "NotoSerifKR-Regular")
addMapping("NotoSerifKR", 1, 0, "NotoSerifKR-Bold")

NAVY = HexColor("#1B2A41")
NAVY_SOFT = HexColor("#2C4360")
SLATE = HexColor("#54657A")
INK = HexColor("#1F2937")
MUTED = HexColor("#6B7A8C")
LIGHT = HexColor("#8A97A8")
RULE = HexColor("#CBD3DD")
RULE_LIGHT = HexColor("#E1E6EC")
PANEL = HexColor("#F4F7FA")
GOLD = HexColor("#C8A45C")
GOLD_DARK = HexColor("#8A6A2C")
GREEN = HexColor("#2B6654")
RED_DARK = HexColor("#8E4139")
TERRA = HexColor("#B05A3C")
TERRA_DARK = HexColor("#8D452C")
TEAL = HexColor("#1F6F8B")

W, H = A4
LM = 46
RM = 46
CONTENT_W = W - LM - RM

# ------------------------------------------------------------------ data
D = json.load(open(DATA_PATH))
RGM = D["ranges_means"]
FAC = D["factorial_2x2"]
CL = D["clash_analysis"]
CMP = D["comparisons"]
MODELS = D["models"]


def R(cond, key, fmt="{:.2f}"):
    r = RGM[cond]["ranges"].get(key)
    if r is None:
        return "—"
    return f"{fmt.format(r[0])}–{fmt.format(r[1])}"


def M(cond, key, fmt="{:.2f}"):
    v = RGM[cond]["means"].get(key)
    if v is None:
        return "—"
    return fmt.format(v)


def esc(s):
    return str(s).replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


# ------------------------------------------------------------------ styles
S = {}
S["body"] = ParagraphStyle("body", fontName="NotoSansKR", fontSize=8.35, leading=13.05,
                           textColor=INK, alignment=TA_JUSTIFY, wordWrap="CJK", spaceAfter=3.4)
S["abstract"] = ParagraphStyle("abstract", fontName="NotoSansKR", fontSize=8.15, leading=12.7,
                               textColor=INK, alignment=TA_JUSTIFY, wordWrap="CJK", spaceAfter=3.4)
S["kw"] = ParagraphStyle("kw", fontName="NotoSansKR", fontSize=7.55, leading=11.3,
                         textColor=NAVY_SOFT, alignment=TA_LEFT, wordWrap="CJK")
S["ref"] = ParagraphStyle("ref", fontName="NotoSansKR", fontSize=6.2, leading=8.4,
                          textColor=INK, alignment=TA_LEFT, wordWrap="CJK", leftIndent=15,
                          firstLineIndent=-15, spaceAfter=1.3)
S["caption"] = ParagraphStyle("caption", fontName="NotoSansKR", fontSize=7.2, leading=10.0,
                              textColor=INK, wordWrap="CJK", alignment=TA_LEFT, spaceAfter=4)
S["note"] = ParagraphStyle("note", fontName="NotoSansKR", fontSize=6.4, leading=8.9,
                           textColor=MUTED, wordWrap="CJK", alignment=TA_LEFT, spaceAfter=6, spaceBefore=2.5)
S["figcap"] = ParagraphStyle("figcap", fontName="NotoSansKR", fontSize=7.15, leading=10.0,
                             textColor=INK, wordWrap="CJK", alignment=TA_LEFT, spaceBefore=2.5, spaceAfter=5)
S["h1"] = ParagraphStyle("H1", fontName="NotoSerifKR-Bold", fontSize=16.0, leading=21.0,
                         textColor=NAVY, wordWrap="CJK", spaceBefore=0, spaceAfter=2, alignment=TA_LEFT)
S["h1plain"] = ParagraphStyle("H1plain", fontName="NotoSerifKR-Bold", fontSize=16.0, leading=21.0,
                              textColor=NAVY, wordWrap="CJK", spaceBefore=0, spaceAfter=2, alignment=TA_LEFT)
S["h2"] = ParagraphStyle("H2", fontName="NotoSerifKR-Bold", fontSize=11.6, leading=15.8,
                         textColor=NAVY, wordWrap="CJK", spaceBefore=5.5, spaceAfter=2.1, alignment=TA_LEFT,
                         keepWithNext=1)
S["cell"] = ParagraphStyle("cell", fontName="NotoSansKR", fontSize=6.9, leading=9.55,
                           textColor=INK, wordWrap="CJK", alignment=TA_LEFT)
S["cellr"] = ParagraphStyle("cellr", parent=S["cell"], alignment=TA_RIGHT)
S["cellh"] = ParagraphStyle("cellh", fontName="NotoSansKR-Bold", fontSize=6.9, leading=9.55,
                            textColor=white, wordWrap="CJK", alignment=TA_LEFT)
S["cellf"] = ParagraphStyle("cellf", fontName="NotoSansKR-Bold", fontSize=6.9, leading=9.55,
                            textColor=NAVY, wordWrap="CJK", alignment=TA_LEFT)
S["callout_t"] = ParagraphStyle("callout_t", fontName="NotoSansKR-Bold", fontSize=7.9, leading=10.8,
                                textColor=NAVY, alignment=TA_LEFT, spaceAfter=1.5)
S["callout_b"] = ParagraphStyle("callout_b", fontName="NotoSansKR", fontSize=7.35, leading=11.1,
                                textColor=INK, alignment=TA_JUSTIFY, wordWrap="CJK")


class Rule(Flowable):
    def __init__(self, width, thickness=1.0, color=GOLD, space_before=4, space_after=6, align="left"):
        Flowable.__init__(self)
        self.width = width
        self.thickness = thickness
        self.color = color
        self.sb = space_before
        self.sa = space_after
        self.align = align
        self.height = thickness + space_before + space_after

    def draw(self):
        c = self.canv
        c.saveState()
        c.setFillColor(self.color)
        y = self.sa
        if self.align == "left":
            x = 0
        elif self.align == "center":
            x = (CONTENT_W - self.width) / 2.0
        else:
            x = CONTENT_W - self.width
        c.rect(x, y, self.width, self.thickness, fill=1, stroke=0)
        c.restoreState()


def P(text, style="body"):
    return Paragraph(text, S[style])


def h1(num, title, need=330):
    return [CondPageBreak(need),
            Paragraph(f'<font name="NotoSansKR-Bold" size="8" color="#C8A45C">{num}</font>',
                      ParagraphStyle("h1num", fontName="NotoSansKR-Bold", fontSize=8.5, leading=11,
                                     textColor=GOLD, spaceAfter=1)),
            Paragraph(title, S["h1"]),
            Rule(64, 2.2, NAVY, 2, 10, "left")]


def h2(text):
    return [CondPageBreak(260), Paragraph(f'<font color="#C8A45C">▍</font> {text}', S["h2"])]


def make_table(data, widths, header=True, first_bold=True, font_size=7.4, leading=10.5,
               aligns=None, zebra=True, header_bg=NAVY, top_pad=1.8, bottom_pad=1.8, pad_lr=3.6):
    rows = []
    for i, row in enumerate(data):
        rr = []
        for j, val in enumerate(row):
            if isinstance(val, Paragraph):
                rr.append(val)
                continue
            if header and i == 0:
                st = S["cellh"]
            elif j == 0 and first_bold:
                st = S["cellf"]
            elif aligns and j < len(aligns) and aligns[j] == "r":
                st = S["cellr"]
            else:
                st = S["cell"]
            st = ParagraphStyle(st.name + "_x", parent=st, fontSize=font_size, leading=leading)
            rr.append(Paragraph(str(val), st))
        rows.append(rr)
    t = Table(rows, colWidths=widths, repeatRows=1 if header else 0, hAlign="LEFT")
    cmds = [
        ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
        ("LEFTPADDING", (0, 0), (-1, -1), pad_lr),
        ("RIGHTPADDING", (0, 0), (-1, -1), pad_lr),
        ("TOPPADDING", (0, 0), (-1, -1), top_pad),
        ("BOTTOMPADDING", (0, 0), (-1, -1), bottom_pad),
        ("LINEBELOW", (0, 0), (-1, -1), 0.4, HexColor("#DCE2E9")),
        ("LINEABOVE", (0, 0), (-1, 0), 0.9, NAVY),
        ("LINEBELOW", (0, -1), (-1, -1), 0.9, NAVY),
        ("BACKGROUND", (0, 0), (-1, 0), header_bg),
        ("TEXTCOLOR", (0, 0), (-1, 0), white),
    ]
    if zebra and len(rows) > 2:
        for r in range(1, len(rows)):
            if r % 2 == 0:
                cmds.append(("BACKGROUND", (0, r), (-1, r), HexColor("#F5F7FA")))
    if header:
        cmds.append(("LINEBELOW", (0, 0), (-1, 0), 0.9, NAVY))
    t.setStyle(TableStyle(cmds))
    return t


def table_block(num, title, table, note=None):
    items = [Spacer(1, 2),
             Paragraph(f'<font color="#1B2A41"><b>표 {num}.</b></font>  {title}', S["caption"]),
             table]
    items.append(Paragraph(note, S["note"]) if note else Spacer(1, 8))
    return KeepTogether(items)


def table_split(num, title, table, note=None):
    items = [Spacer(1, 2),
             Paragraph(f'<font color="#1B2A41"><b>표 {num}.</b></font>  {title}', S["caption"]),
             table]
    items.append(Paragraph(note, S["note"]) if note else Spacer(1, 6))
    return items


def figure_block(num, fname, caption, width=None):
    width = width or CONTENT_W
    path = os.path.join(CHART_DIR, fname)
    img = Image(path)
    ratio = img.imageHeight / img.imageWidth
    img.drawWidth = width
    img.drawHeight = width * ratio
    img.hAlign = "CENTER"
    return KeepTogether([
        Spacer(1, 4), img,
        Paragraph(f'<font color="#1B2A41"><b>그림 {num}.</b></font>  {caption} · 파일: <code>figures/{fname}</code>', S["figcap"]),
    ])


TITLE_KO = "Claude Conjecture #202 독립 컴퓨테이션 감사 — phage tRNA 삽입물 PD-(D/E)XK 뉴클레아제의 AF3 35모델 (v1.2.0 교정 개정, 로컬 전용)"


def draw_cover(c, doc):
    c.saveState()
    c.setFillColor(HexColor("#FBFAF7"))
    c.rect(0, 0, W, H, fill=1, stroke=0)
    c.setFillColor(NAVY)
    c.rect(0, H - 10, W, 12, fill=1, stroke=0)
    c.rect(0, 0, 7, H, fill=1, stroke=0)

    c.setFillColor(NAVY)
    c.setFont("NotoSansKR-Bold", 8.4)
    c.drawString(LM + 4, H - 70, "RESEARCH PAPER · PREPRINT", charSpace=2.0)
    c.setFillColor(SLATE)
    c.setFont("NotoSansKR", 7.2)
    c.drawRightString(W - LM, H - 70, f"데이터 기준일 {DATADATE} (KST) · {VERSION} 로컬 개정(미투고) · v1.0.0 DOI {V1_DOI}")
    c.setStrokeColor(RULE)
    c.setLineWidth(0.7)
    c.line(LM + 4, H - 84, W - LM, H - 84)

    c.setFillColor(NAVY)
    c.roundRect(LM + 4, H - 126, 500, 22, 2, fill=1, stroke=0)
    c.setFillColor(white)
    c.setFont("NotoSansKR-Bold", 6.6)
    c.drawCentredString(LM + 4 + 250, H - 119.5,
                        "CLAUDE CONJECTURE #202  ·  PHAGE tRNA-INSERT PD-(D/E)XK NUCLEASE  ·  AF3 7 CONDITIONS × 5 MODELS = 35  ·  SINGLE SEED/CONDITION")

    c.setFillColor(NAVY)
    c.setFont("NotoSerifKR-Black", 22.4)
    c.drawString(LM + 2, H - 188, "Claude Conjecture #202")
    c.setFont("NotoSerifKR-Black", 19.4)
    c.drawString(LM + 2, H - 224, "독립 컴퓨테이션 감사 — phage tRNA 삽입물")
    c.drawString(LM + 2, H - 256, "PD-(D/E)XK 뉴클레아제의 AF3 35모델")
    c.setFillColor(SLATE)
    c.setFont("NotoSansKR-Medium", 7.0)
    c.drawString(LM + 4, H - 280,
                 "YP_009788421.1 (125 aa) × tRNA73·pre-tRNA536(RNA) vs 29 bp dsDNA(정상·셔플 × Mg2+ 2×2 + 2OSTref) · 조건당 단일 seed(실질 n=1)")
    c.setFillColor(TERRA_DARK)
    c.setFont("NotoSansKR-Medium", 6.3)
    c.drawString(LM + 4, H - 297,
                 "— “RNA 2종: 신뢰할 상호작용 예측 없음(비등가 비교) · AF3는 인터페이스 지표에서 29 bp 서열 특이성 미재현(셔플 우세) · 2OSTref 무신뢰 · 2OST형 Mg2+ 브리지 10/10”")
    c.setFillColor(MUTED)
    c.setFont("NotoSansKR", 6.4)
    c.drawString(LM + 4, H - 314,
                 "체인 검증(35/35): A = 단백질 (125 aa) · RNA 작업 B = 73 nt / 536 nt RNA · DNA 작업 B/C = 위/아래 29 nt 가닥 · Mg2+ 작업 B = MG, C/D = DNA (AF3 체인 재배치 적발)")
    c.setFillColor(GOLD)
    c.rect(LM + 4, H - 332, 54, 2.4, fill=1, stroke=0)

    c.setFillColor(NAVY)
    c.setFont("NotoSansKR-Bold", 8.0)
    c.drawString(LM + 4, H - 352, "핵심 수치 — AF3 7조건 × 5모델 = 35모델 (전수 재계산)", charSpace=0.6)

    px, py, pw, ph = LM + 4, H - 508, W - 2 * LM - 8, 124
    c.setFillColor(white)
    c.setStrokeColor(RULE_LIGHT)
    c.setLineWidth(0.7)
    c.roundRect(px, py, pw, ph, 3, fill=1, stroke=1)
    stats = [
        ("ipTM · RNA 기질 (tRNA73 / pre-tRNA536)", "0.09–0.15 · 0.10–0.27",
         "PAE 19.2–20.9 · 16.8–26.8 Å (중앙 31.1–31.6)\nRNA pLDDT 52.8–55.1 · 22.7–23.8 (비등가 비교)", SLATE),
        ("ipTM · 무 Mg2+: 정상 vs 셔플", "0.31–0.38 vs 0.64–0.70",
         "PAE 7.8–8.7 vs 2.3–2.5 Å\n탐색적 기술분리 5/5(단일 seed)", TEAL),
        ("Mg2+ 브리지 · N+Mg / S+Mg", "5/5 · 5/5",
         "Mg–D22 2.19–2.38 · Q35 2.11–2.20\nMg–DNA 인산 2.96–3.56 Å", GREEN),
        ("ipTM · +Mg2+: 정상 vs 셔플", "0.50–0.60 vs 0.74–0.77",
         "PAE 3.6–4.6 vs 1.7–1.8 Å\n탐색적 기술분리 5/5(단일 seed)", TERRA),
    ]
    colw = pw / 4.0
    for i, (nm, val, sub, col) in enumerate(stats):
        cx = px + colw * i
        if i > 0:
            c.setStrokeColor(RULE_LIGHT)
            c.line(cx, py + 12, cx, py + ph - 12)
        c.setFillColor(col)
        c.setFont("NotoSansKR-Bold", 5.9)
        c.drawString(cx + 7, py + ph - 20, nm)
        c.setFillColor(NAVY)
        c.setFont("NotoSerifKR-Bold", 9.6 if len(val) > 16 else 12.0)
        c.drawString(cx + 6, py + ph - 49, val)
        c.setFillColor(MUTED)
        c.setFont("NotoSansKR", 4.5)
        for k, line in enumerate(sub.split("\n")):
            c.drawString(cx + 7, py + ph - 66 - k * 8.5, line)
        c.setFillColor(col)
        c.rect(cx + 7, py + 14, 28, 1.8, fill=1, stroke=0)

    c.setFillColor(GOLD)
    c.rect(LM + 4, H - 588, 2.2, 44, fill=1, stroke=0)
    c.setFillColor(HexColor("#33465C"))
    c.setFont("NotoSerifKR-Regular", 7.2)
    c.drawString(LM + 18, H - 548,
                 "“탐색적 기술통계로, AF3는 인터페이스 예측 신뢰도 지표에서 조성 동일 셔플 29-mer를 정상 tRNA 유전자 29-mer보다")
    c.drawString(LM + 18, H - 561,
                 "높게 평가해 제안된 서열 특이성을 재현하지 못했다(25/25 교차쌍) — 다만 Mg2+에서 염기 접촉·최소 거리는 정상 우세(25/25).")
    c.drawString(LM + 18, H - 574,
                 "RNA 기질 배제·DNA 기질·절단 위치·촉매 기전은 근거 부족, 2OSTref(이종 비교군)도 무신뢰 접촉, 29 bp 특이성 미지지.”  — Ⅳ장")
    c.setFillColor(SLATE)
    c.setFont("NotoSansKR", 6.4)
    c.drawString(LM + 18, H - 588, "본 논문 Ⅳ장 논의 요지")

    c.setFillColor(NAVY)
    c.setFont("NotoSansKR-Bold", 8.0)
    c.drawString(LM + 4, H - 604, "가설 판정 한눈에", charSpace=0.6)
    vx, vy, vw, vh = LM + 4, H - 670, W - 2 * LM - 8, 56
    c.setFillColor(PANEL)
    c.setStrokeColor(RULE_LIGHT)
    c.roundRect(vx, vy, vw, vh, 2, fill=1, stroke=1)
    verdicts = [
        ("RNA 기질 (tRNA73 · pre-tRNA536)", "상호작용 예측 없음 · 비등가", "ipTM 0.09–0.15 · 0.10–0.27\nRNA pLDDT 52.8–55.1 · 22.7–23.8", SLATE),
        ("2OST형 Mg2+-인산 브리지", "10/10 지지", "Mg–D22/Q35/V36 O 2.1–2.5 Å\n인산 임계 ≤3.8 Å 10/10 · ≤3.2 Å 6/10", GREEN),
        ("29 bp 서열 특이성", "미지지 · AF3 미재현", "ipTM·PAE 셔플 25/25 교차쌍\n염기 접촉 +Mg 정상 25/25 우세", TERRA),
        ("has_clash=0.0(전역 플래그)", "임계치 이하 국소 겹침", "29/35 <2.0 Å · 19/35 <1.5 Å\n117쌍 · 최소 0.59 Å", RED_DARK),
    ]
    vw4 = vw / 4.0
    for i, (h, deg, verdict, col) in enumerate(verdicts):
        cx = vx + vw4 * i
        if i > 0:
            c.setStrokeColor(RULE_LIGHT)
            c.line(cx, vy + 8, cx, vy + vh - 8)
        c.setFillColor(col)
        c.setFont("NotoSansKR-Bold", 6.4)
        c.drawString(cx + 8, vy + vh - 14, h)
        c.setFillColor(NAVY)
        c.setFont("NotoSansKR-Medium", 6.2)
        c.drawString(cx + 8, vy + vh - 27, deg)
        c.setFillColor(col)
        c.setFont("NotoSansKR-Bold", 5.0)
        for k, line in enumerate(verdict.split("\n")):
            c.drawString(cx + 8, vy + 17 - k * 7.2, line)

    c.setStrokeColor(RULE)
    c.setLineWidth(0.7)
    c.line(LM + 4, 172, W - LM, 172)
    meta = [
        ("데이터 기준일", "2026-12-28 (KST)", LM + 4),
        ("작성일", "2026-12-28", LM + 104),
        ("업데이트", UPDATE_TS, LM + 176),
        ("버전", VERSION, LM + 340),
        ("작성", "Gilboda (@gilboda1), Ph.D.", LM + 394),
    ]
    for lab, val, x in meta:
        c.setFillColor(MUTED)
        c.setFont("NotoSansKR-Bold", 6.2)
        c.drawString(x, 152, lab)
        c.setFillColor(GOLD_DARK if lab == "업데이트" else NAVY)
        c.setFont("NotoSansKR-Bold" if lab == "업데이트" else "NotoSansKR-Medium", 6.8 if lab != "작성" else 6.0)
        c.drawString(x, 135, val)
    c.setFillColor(MUTED)
    c.setFont("NotoSansKR-Bold", 6.6)
    c.drawString(LM + 4, 106, "문서 성격 · 자원 유형")
    c.setFillColor(NAVY)
    c.setFont("NotoSansKR-Medium", 7.2)
    c.drawString(LM + 4, 89, f"로컬 프리프린트 {VERSION} 교정 개정(Preprint, 미투고) — 컴퓨테이션 · 동료심사 전 · 습식 실험 없음 · Gilboda (@gilboda1), Ph.D.")
    c.setFillColor(GOLD_DARK)
    c.setFont("NotoSansKR-Bold", 5.9)
    c.drawString(LM + 4, 72,
                 f"업데이트: {UPDATE_TS}  ·  버전 {VERSION}  ·  ORCID 0009-0007-7658-6561  ·  선행 감사 0팀(검색 공개 인덱스)  ·  GitHub main=v1.1.0 · v1.0.0 DOI {V1_DOI}")
    c.setStrokeColor(RULE_LIGHT)
    c.line(LM + 4, 56, W - LM, 56)
    c.setFillColor(LIGHT)
    c.setFont("NotoSansKR", 5.9)
    c.drawString(LM + 4, 40,
                 "모든 수치는 scripts/01_analyze_af3_35models.py로 원시 AF3 출력에서 재계산 · AF3 출력은 Output Terms 적용 (좌표 재배포 없음)")
    c.drawRightString(W - LM, 40, "2026 © Gilboda")
    c.restoreState()


def _header_footer(c, doc):
    if doc.page == 1:
        return
    c.saveState()
    c.setFillColor(MUTED)
    c.setFont("NotoSansKR", 6.2)
    c.drawString(LM, H - 46, "Claude Conjecture #202 독립 감사 · phage tRNA 삽입물 PD-(D/E)XK 뉴클레아제 · AF3 7조건 35모델")
    c.drawRightString(W - RM, H - 46, f"PREPRINT · 업데이트 {UPDATE_TS}")
    c.setStrokeColor(RULE_LIGHT)
    c.setLineWidth(0.6)
    c.line(LM, H - 54, W - RM, H - 54)
    c.line(LM, 46, W - RM, 46)
    c.setFillColor(LIGHT)
    c.setFont("NotoSansKR", 5.9)
    c.drawString(LM, 33,
                 f"업데이트: {UPDATE_TS}  ·  {VERSION} 로컬 개정(미투고)  ·  v1.0.0 DOI {V1_DOI}  ·  AF3 Terms 적용  ·  의료 조언 아님")
    c.setFillColor(SLATE)
    c.setFont("NotoSansKR-Bold", 7.7)
    c.drawRightString(W - RM, 32.5, f"{doc.page:02d}")
    c.restoreState()


class PaperDoc(BaseDocTemplate):
    def __init__(self, filename, **kw):
        BaseDocTemplate.__init__(self, filename, pagesize=A4,
                                 leftMargin=LM, rightMargin=RM, topMargin=68, bottomMargin=62,
                                 title=TITLE_KO,
                                 author="Gilboda (@gilboda1), Ph.D.",
                                 subject="Claude Conjecture #202 독립 감사 — phage tRNA-insert PD-(D/E)XK nuclease, AF3 7 conditions x 5 models = 35 models",
                                 keywords="Claude Conjecture 202; tRNA splicing; PF11645; PD-(D/E)XK; YP_009788421.1; EFP01; 2OST; AlphaFold 3; Mg2+; shuffle control",
                                 creator="Gilboda (@gilboda1), Ph.D.")
        frame_cover = Frame(LM, 56, CONTENT_W, H - 112, id="cover", leftPadding=0, rightPadding=0,
                            topPadding=0, bottomPadding=0)
        frame_body = Frame(LM, 56, CONTENT_W, H - 56 - 56, id="body", leftPadding=0, rightPadding=0,
                           topPadding=0, bottomPadding=0)
        self.addPageTemplates([
            PageTemplate(id="cover", frames=[frame_cover], onPage=draw_cover),
            PageTemplate(id="body", frames=[frame_body], onPage=_header_footer),
        ])


# ------------------------------------------------------------------ content
def build_story():
    st = []
    st.append(NextPageTemplate("body"))
    st.append(Spacer(1, 1))
    st.append(PageBreak())

    # ================= abstract + doc info =================
    st.append(Paragraph('<font name="NotoSansKR-Bold" size="8" color="#8C6A2C">ABSTRACT · 초록</font>',
                        ParagraphStyle("ab_label", fontName="NotoSansKR-Bold", fontSize=8.5, leading=11,
                                       textColor=GOLD_DARK, spaceAfter=2)))
    st.append(Paragraph("초록", S["h1plain"]))
    st.append(Rule(64, 2.2, NAVY, 2, 9, "left"))
    st.append(P(
        "<b>단일 seed 주의(v1.2.0 · 초록 최상단; v1.1.0 도입).</b> 일곱 조건은 각각 <b>단일 seed</b>로 제출했고, 작업당 5개 diffusion sample은 의사반복"
        "(<b>조건당 실질 n = 1</b>)이므로 <b>조건 효과와 seed 효과를 분리할 수 없다</b>. 따라서 이 논문의 모든 5/5·25/25·35/35 계수와 범위 분리는 "
        "<b>탐색적 기술통계(exploratory descriptive separation)</b>일 뿐 추론적 증거가 아니며, 순열 p값을 주장하지 않는다.", "abstract"))
    st.append(P(
        "<b>배경.</b> Claude Conjecture #202(버전 3, 2026-12-17T16:20:59Z; <code>conjectures.claude.com/genome-gazing/202</code>; "
        "<code>content_sha256 16335696…ac7d8</code>; status conjecture/Open)는 «박테리오파지 tRNA 전사체의 일부 삽입물이 리보자임이 아니라 단백질에 의해 절제될 수 있다»고 묻는다[1]. "
        "1단계 감사[9]는 대표 사례인 EFP01을 재구성했다: <i>Enterococcus phage</i> EFP01 게놈 <code>NC_047796.1</code>(155,053 bp)이 "
        "분할 tRNA-Asn(GTT) 유전자의 36/37번 위치에 들어간 <b>463 nt 삽입물</b> 안에 <b>125 aa PD-(D/E)XK 뉴클레아제 <code>YP_009788421.1</code></b>"
        "(UniProt <code>A0A288TXW0</code>; Pfam PF11645, 98.0 bits, E 2.5×10<super>-32</super>)를 인코딩한다. "
        "성숙 tRNA 73 nt는 <code>NC_106557.1</code>의 tRNA-Asn(gtt) 주석과 100% 동일하고, 삽입물 끝은 안티코돈과 7/8로 쌍을 이루며, "
        "D22/Q35/K37은 PDB <code>2OST</code> I-Ssp6803I의 촉매 D36/Q49/K51에 대응한다. 2026-12-28 공개 인덱스 검색에서 #202 선행 독립 감사는 <b>0팀</b>이었다"
        "(범위 한정 인덱스 진술; 우선권 주장 아님).", "abstract"))
    st.append(P(
        "<b>방법.</b> AlphaFold Server v3 복합체 작업 <b>7조건 × 5모델 = 35모델</b>, 전부 <code>useStructureTemplate: false</code>"
        "(<b>추론 시 템플릿 차단 — 입력 MSA와 모델 학습 기억(학습 파라미터)은 유지</b>; 구조 템플릿 미제공): "
        "성숙 tRNA-Asn(GUU) 73 nt RNA(seed <b>202001</b>), 인트론 포함 pre-tRNA-Asn(GTT) 536 nt RNA(36 + 463 + 37; seed <b>202004</b>), "
        "정상 29 bp dsDNA(tRNA 유전자 20–48; seed <b>202006</b>), 조성 동일 셔플 29 bp dsDNA(seed <b>202007</b>), "
        "정상 + Mg<super>2+</super>(seed <b>202010</b>), 셔플 + Mg<super>2+</super>(seed <b>202011</b>), "
        "이종(heterologous) 2OST 참조 29 bp dsDNA(I-Ssp6803I Y 가닥, blunt 29-mer; seed <b>202008</b> — 2OST 결정 DNA는 2-nt 돌출 말단의 27-bp 듀플렉스·GC 62.1%, 입력은 blunt 29 bp·GC 41.4%로 양성 대조가 아닌 이종 비교군). "
        "<code>templates/</code> 디렉터리 <b>0개</b>, 35/35 mmCIF에서 <code>_ma_template</code> 행 <b>0줄</b>. "
        "체인 동일성은 모델마다 mmCIF 서열과 full-data 토큰·원자 수로 assert했다: <b>A = 125 aa 단백질</b>; RNA 작업 <b>B = 73 nt 또는 536 nt RNA</b>; "
        "DNA 작업 <b>B/C = 위/아래 29 nt 가닥</b>; Mg<super>2+</super> 작업은 AF3가 <b>체인을 재배치</b>해 입력 순서(단백질, DNA-top, DNA-bottom, MG)와 달리 "
        "<b>A = 단백질, B = MG(1원자), C = DNA-top, D = DNA-bottom</b>이 되었다. 모든 지표는 mmCIF 좌표·full-data JSON·summary confidences에서 재계산했다. "
        "세 핵산 구성물은 길이·구조·예측 난도가 크게 다르다 — <b>tRNA73(73 nt)·pre-tRNA536(536 nt)은 RNA이고 비교 대상은 29 bp dsDNA이므로 서로 등가 비교가 아니다</b>.", "abstract"))
    st.append(P(
        "<b>결과.</b> (1) <b>RNA 기질 두 조건 모두 신뢰할 만한 단백질–RNA 상호작용은 예측되지 않는다; RNA 대 dsDNA 비교는 비등가다.</b> "
        "성숙 tRNA73은 ipTM <b>0.09–0.15</b>, PAE 최소 단백질→RNA <b>19.2–20.9 Å</b>(RNA→단백질 19.9–21.9 Å), 단백질 pLDDT 61.5–64.5, RNA pLDDT 52.8–55.1. "
        "인트론 포함 pre-tRNA536은 ipTM <b>0.10–0.27</b>, pTM 0.23–0.25, PAE 최소 단백질→RNA <b>16.8–26.8 Å</b>(중앙값 <b>31.1–31.6 Å</b>), <b>RNA pLDDT 22.7–23.8</b>로 "
        "기질 자체의 예측 신뢰도가 매우 낮으므로 이 작업은 <b>RNA 기질 배제의 증거로 쓰지 않는다</b>. 두 RNA 조건 모두 기하 접촉은 있지만(tRNA73 124–196쌍; pre-tRNA536 179–311쌍) "
        "인터페이스 예측 신뢰도가 없으며, pre-tRNA536의 촉매 근접(0.92 Å, m1)도 상호작용 증거로 읽을 수 없다. "
        "(2) <b>2×2 팩토리얼 dsDNA(탐색적 기술통계).</b> 인터페이스 예측 신뢰도 지표에서는 조성 동일 셔플이 두 Mg<super>2+</super> 상태 모두에서 정상 서열보다 높다: "
        "ipTM <b>0.64–0.70 vs 0.31–0.38</b>(−Mg<super>2+</super>)과 <b>0.74–0.77 vs 0.50–0.60</b>(+Mg<super>2+</super>) (각 25/25 교차쌍), PAE 단백질→DNA <b>2.3–2.5 vs 7.8–8.7 Å</b>·<b>1.7–1.8 vs 3.6–4.6 Å</b>(양방향 각 25/25), "
        "chain-pair ipTM 단백질–DNA 0.61–0.67 vs 0.28–0.33·0.72–0.76 vs 0.44–0.55(각 25/25), DNA pLDDT 72.5–75.7 vs 51.7–52.9·86.9–89.0 vs 79.5–85.3(각 25/25). "
        "<b>모든 지표에서 일관되지는 않는다.</b> +Mg<super>2+</super>에서 정상이 <b>염기 전용 접촉 &lt;4 Å 25/25</b>(평균 120.2 vs 102.6)와 <b>최소 원자 거리 25/25</b>(평균 2.03 vs 1.51 Å)에서 앞서고, "
        "단백질 pLDDT는 −Mg<super>2+</super> 25/25이나 +Mg<super>2+</super> 22/25이며, 총 접촉 &lt;4 Å은 혼재(13/25·15/25, 각 1 동점)이고, −Mg<super>2+</super> 염기 접촉은 21/25이다. "
        "Mg<super>2+</super>를 넣으면 두 계 모두 예측 신뢰도가 상승하고(정상 0.31–0.38 → 0.50–0.60; 셔플 0.64–0.70 → 0.74–0.77; ipTM 상호작용 +0.098), "
        "<b>2OST형 금속–인산 국소 기하가 5/5 + 5/5 모델에서 보인다</b>(정의: Mg<super>2+</super>가 D22/Q35/K37 또는 V36 O 원자에서 ≤2.6 Å, DNA 인산 원자에서 ≤3.8 Å): Mg<super>2+</super>–D22 OD2 <b>2.19–2.38 Å</b>, –Q35 2.11–2.20 Å, "
        "–V36 주사슬 O 2.25–2.46 Å(K37은 4.50–4.70 Å로 떨어짐), Mg<super>2+</super>–DNA 인산 <b>2.96–3.56 Å</b>. "
        "다만 인산 쪽 임계치는 견고하지 않다 — 브리지 기준 충족은 ≤3.8 Å 10/10, ≤3.5 Å 9/10, ≤3.2 Å 6/10, ≤3.0 Å 1/10 — 이므로 촉매 배위를 확립하지 못한다. "
        "배위된 인산은 정상 D16(위 14/15 단계, tRNA 33/34) 5/5, 셔플 D8(위 22/23, tRNA 41/42) 5/5로, 모델링된 36/37 경계(2OST Ca<super>2+</super> 자리; 경계 인산 = 위 18 P 또는 아래 13 P, 10/10 Mg 모델에서 위 18 P가 더 가까움)가 아니다. "
        "Mg<super>2+</super>–경계 인산 14.3–14.8 Å(정상+Mg)·19.4–19.8 Å(셔플+Mg), 촉매 삼원체–경계 인산 12.7–13.8 Å(정상) vs 15.8–16.2 Å(셔플)이다. "
        "7조건 ipTM 순서는 <b>셔플+Mg &gt; 셔플 &gt; 정상+Mg &gt; 정상 &gt; 2OSTref ≈ pre-tRNA536 &gt; tRNA73</b>이다. "
        "<b>2OST 참조 DNA(이종 비교군, R, seed 202008)</b>는 신뢰할 만한 도킹이 예측되지 않는다: ipTM <b>0.13–0.26</b>, pTM 0.58–0.67, PAE 최소 11.4–29.8 Å, DNA pLDDT 39.9–47.2; "
        "m3–m4는 접촉 0·최소 거리 <b>40.4–52.6 Å</b>로 완전 이탈하며 m0–m2만 Arg44가 DC6 OP2와 0.77–1.21 Å로 국소 중첩(2–5쌍 &lt;2 Å; ipTM 0.23–0.26)이다. "
        "이 조건은 <b>이종 DNA 비교군이며 결정구조 양성 대조가 아니다</b>: 2OST 결정 DNA는 2-nt 돌출 말단의 27-bp 듀플렉스(GC 62.1%)이고 입력은 Y 가닥의 blunt 29-bp 듀플렉스(GC 41.4%)다. "
        "(3) <b><code>has_clash = 0.0</code>이 35/35 모델이지만 29/35 모델에 2.0 Å 미만 중원자 접촉이 있다</b>(19/35 &lt;1.5 Å; 2.0 Å 미만 117원자쌍 — 인산 81·당 15·염기 21, 티민 C7 메틸 9쌍 포함 —, 그중 39쌍 &lt;1.5 Å; 최소 0.59 Å). "
        "이들은 <b>전역 충돌 임계치 이하의 국소 중첩</b>이다. 공개된 AF3 구현에서 충돌은 고분자(단백질/RNA/DNA) 원자쌍이 <b>1.1 Å</b> 이내(같은 체인 인접 잔기 제외)이고, 한 체인의 충돌 원자가 <b>100개 초과 또는 체인 원자의 50% 초과</b>일 때만 플래그가 선다. "
        "<code>ranking_score</code>는 공식 합성식 <code>0.8·ipTM + 0.2·pTM + 0.5·fraction_disordered − 100·has_clash</code>이며, 저장된 2자리 ipTM/pTM으로 재계산하면 <b>정확 일치 6/35, 2자리 일치 28/35, 불일치 7/35</b>(평균 |잔차| 0.003143, 최대 0.008 — N+Mg m4: 계산 0.548 → 0.55 vs 저장 0.54)로 2자리 입력·출력 반올림으로 설명된다. ipTM과 같은 순서를 주지 않는다"
        "(2OSTref 0.22–0.34 vs tRNA73 0.16–0.21; pTM 0.58–0.67 vs 0.44–0.47이 기여) — <b>공식 산식상 예상되는 순위–계면 지표 불일치이며 알고리즘 결함이 아니다</b>.", "abstract"))
    st.append(P(
        "<b>결론.</b> AF3는 RNA 기질 — 성숙 73-nt tRNA와 인트론 포함 536-nt pre-tRNA — 모두에서 <b>신뢰할 만한 상호작용을 예측하지 않는다</b>. "
        "그러나 RNA 구성물은 29-bp dsDNA와 길이·구조 복잡성·예측 난도가 크게 달라 <b>등가 비교가 아니며</b>, 이것만으로 RNA 기질 배제를 주장할 수 없다(<b>RNA 기질 배제 — 근거 부족</b>). "
        "2OST형 Mg<super>2+</super>–D22/Q35/V36 O–DNA 인산 국소 기하는 ≤2.6 Å/≤3.8 Å 정의에서 <b>10/10 Mg<super>2+</super> 모델에 보이나</b>, 인산 쪽 임계치는 견고하지 않아(≤3.2 Å 6/10) 촉매 배위를 확립하지 못한다. "
        "그러나 <b>AF3는 인터페이스 예측 신뢰도 지표에서 제안된 29-bp 서열 특이성을 재현하지 못했다</b>: 조성 동일 셔플이 Mg<super>2+</super> 유무 모두에서 ipTM·chain-pair ipTM·PAE에서 정상 서열보다 높고(각 25/25 교차쌍; 탐색적 기술 분리), 8 bp 이동한 다른 인산에 앉는다 — "
        "다만 모든 지표에서 일관되지는 않다(+Mg<super>2+</super>에서 염기 전용 접촉 25/25·최소 거리 25/25는 정상 우세, 총 접촉 &lt;4 Å 13/25·15/25 각 1 동점). "
        "이종 2OST 참조 DNA(양성 대조가 아닌 비교군)도 신뢰할 만한 도킹을 보이지 않는다. 조성 동일 셔플 대조가 없다면 shuffled+Mg의 ipTM 0.74–0.77·PAE 1.7–1.8 Å은 고신뢰 표적 인식으로 오독될 수 있다. "
        "정확한 주장은 <b>«탐색적 기술통계로, AF3는 Mg<super>2+</super> 유무 모두에서 조성 동일 셔플 29-mer에 정상 tRNA 유전자 29-mer보다 높은 인터페이스 예측 신뢰도를 주며(모든 지표는 아님 — +Mg<super>2+</super>에서 염기 접촉·최소 거리는 정상 우세), 제안된 정상 대비 셔플 선호를 재현하지 못한다; "
        "RNA 기질 배제, DNA 기질의 정체, 절단 위치, 촉매 기전은 모두 근거 부족이며 29 bp 서열 특이성도 지지되지 않는다»</b>까지다. 습식 실험·절단 화학 없음.", "abstract"))
    st.append(Spacer(1, 2))
    st.append(P(
        "<b>키워드:</b> Claude Conjecture #202 · phage tRNA 스플라이싱 · PD-(D/E)XK 엔도뉴클레아제 · PF11645 · PDDEXK_5 · YP_009788421.1 · EFP01 · "
        "2OST I-Ssp6803I · AlphaFold 3 · AlphaFold Server · 추론 시 템플릿 차단(MSA·학습 기억 유지) · 단일 seed 의사반복 · 탐색적 기술통계 · Mg<super>2+</super> · 조성 동일 셔플 대조 · 구조 감사", "kw"))
    st.append(Spacer(1, 8))

    docinfo = [
        ["항목", "값"],
        ["제목", "Claude Conjecture #202 독립 컴퓨테이션 감사 — phage tRNA 삽입물 PD-(D/E)XK 뉴클레아제: tRNA73·pre-tRNA536(RNA) vs 29 bp dsDNA × Mg<super>2+</super> 2×2 + 2OSTref, AF3 7조건 35모델(추론 시 템플릿 차단; MSA·학습 기억 유지)"],
        ["저자 · ORCID", "Gilboda (@gilboda1), Ph.D. · ORCID 0009-0007-7658-6561"],
        ["버전 · 자원 유형", f"{VERSION} · <b>교정 개정(Correction revision, 로컬 전용, 미투고)</b> · <b>프리프린트(Preprint)</b> — 컴퓨테이션 기반, 동료심사 전, 습식 실험 없음 · 로컬 git 저장소 <code>publish/conj202-trna-endonuclease-audit/</code>"],
        ["DOI", "v1.0.0 공개판: <code>10.5281/zenodo.25705364</code>(Version DOI) · <code>10.5281/zenodo.25705363</code>(Concept DOI) · <b>v1.1.0(GitHub main 커밋 <code>67e792f1…</code>에 반영)·v1.2.0(로컬)에는 DOI 없음</b>(새 Release·tag·Zenodo 없음)"],
        ["상태", "v1.0.0 공개 프리프린트(GitHub Release v1.0.0 id 500355961; Zenodo record 25705364) · <b>v1.1.0은 2026-12-28 GitHub main(커밋 67e792f1…)에 반영됨</b> · <b>v1.2.0 로컬 교정 개정 — 미push(Release·tag·Zenodo 변경 없음)</b>"],
        ["<b>업데이트</b>", f"<b>업데이트: {UPDATE_TS}</b>"],
        ["데이터 기준일", "2026-12-28 (KST): Phase 1 공개 스냅샷(11:45–12:17 KST) + AF3 7작업 출력 저장(12:29–13:10 KST); AF3 작업 재실행 없음 — v1.1.0은 문구, v1.2.0은 파생 지표 정의·문구 교정"],
        ["난제", "Claude Conjecture <b>#202</b> · 버전 3 (2026-12-17T16:20:59Z) · <b>conjecture (Open)</b> · <code>content_sha256 16335696…ac7d8</code> · 관련 83, 113, 29, 138"],
        ["대표 단백질", "<code>YP_009788421.1</code> (UniProt <code>A0A288TXW0</code>) 125 aa, <i>Enterococcus phage</i> EFP01, <code>HOR47_gp109</code> · Pfam PF11645 (PDDEXK_5) · InterPro IPR021671, IPR011856"],
        ["AF3 입력", "제출 7작업 JSON(v3, dialect <code>alphafoldserver</code>, 전부 <code>useStructureTemplate: false</code> = 추론 시 템플릿 차단, MSA·학습 기억 유지): tRNA73 정상(<b>202001</b>), pre-tRNA536 정상(<b>202004</b>), dsDNA29 정상(<b>202006</b>), dsDNA29 셔플(<b>202007</b>), 정상+Mg(<b>202010</b>), 셔플+Mg(<b>202011</b>), 2OST 참조 DNA(<b>202008</b>) — 각 5모델(조건당 단일 seed) = <b>35모델</b>"],
        ["템플릿", "<b>7개 출력 폴더 모두 <code>templates/</code> 없음; 35/35 mmCIF에서 <code>_ma_template</code> 행 0</b> — 추론 시 템플릿 차단이며 입력 MSA·학습 기억은 유지"],
        ["체인 귀속 (모델별 검증)", "<b>A = 단백질(125 aa) · RNA 작업 B = RNA(73 nt 또는 536 nt) · DNA 작업 B/C = 위/아래 DNA(29 nt; 2OSTref 포함) · Mg<super>2+</super> 작업 B = MG(1원자), C = DNA-top, D = DNA-bottom</b> — Mg<super>2+</super> 작업 2건은 입력 순서와 달리 <b>체인 재배치</b>"],
        ["라이선스", "문서·표·그림 CC BY 4.0 (<code>LICENSE</code>, <code>LICENSE-DATA</code>) · AF3 파생 지표는 AlphaFold Server Output Terms of Use(<code>terms_of_use.md</code>)"],
        ["정직성 고지", "조건당 단일 seed(5 diffusion sample = 의사반복; 실질 n = 1; 조건·seed 효과 분리 불가; 모든 5/5·25/25 계수는 탐색적 기술통계). 검색 공개 인덱스에서 #202 선행 감사 0팀(우선권 주장 아님); 습식 실험 없음; RNA 기질(tRNA73·pre-tRNA536) — 신뢰할 상호작용 예측 없음, 비등가 비교(RNA 기질 배제: 근거 부족); DNA 기질·절단 위치·촉매 기전: 근거 부족; 2OSTref는 이종 DNA 비교군(27 bp+2-nt 돌출, GC 62.1% vs 입력 29 bp blunt, 41.4%)으로 양성 대조 아님 — 무신뢰 도킹; AF3는 인터페이스 지표에서 제안된 29 bp 서열 특이성을 재현하지 못함(ipTM·pair ipTM·PAE 셔플 25/25 교차쌍, +Mg<super>2+</super> 염기 접촉 0/25·최소 거리 0/25는 정상 우세); Mg<super>2+</super> 브리지 기준(≤2.6/≤3.8 Å) 10/10이나 인산 임계치 의존(≤3.2 Å 6/10); <code>has_clash = 0.0</code>은 전역 플래그(고분자 원자 1.1 Å 이내 충돌, >100 원자 또는 체인 50% 초과 시 표시; 29/35 모델에 국소 겹침)"],
    ]
    st.append(table_block(1, "문서 정보", make_table(docinfo, [82, 421], font_size=6.8, leading=9.0)))

    verhist = [
        ["버전", "작성일 · 업데이트", "내용"],
        ["<b>v1.0.0</b>", "2026-12-28<br/><b>업데이트: 2026-12-28 13:42 KST</b>",
         "초기 빌드(이후 GitHub Release v1.0.0 id 500355961·태그 <code>f6c20965</code>, Zenodo record 25705364로 공개 — v1.0.0 Version DOI 10.5281/zenodo.25705364; Concept DOI 10.5281/zenodo.25705363). "
         "Phase 1 재검증(YP_009788421.1 125 aa, PF11645 98.0 bits, 분할 tRNA-Asn(GTT) 73 nt + 463-nt 삽입, stem 7/8, 촉매 대응 D22/Q35/K37 ↔ 2OST D36/Q49/K51, AFDB 404, 선행 감사 0팀). "
         "<b>AF3 7조건 × 5모델 = 35모델</b>(tRNA73 202001; pre-tRNA536 202004; dsDNA29 정상 202006; 셔플 202007; 정상+Mg 202010; 셔플+Mg 202011; 2OSTref 202008) — 전부 <code>useStructureTemplate: false</code>, "
         "<code>_ma_template</code> 0행; 출력 mmCIF·토큰 수로 체인 귀속 확인(Mg<super>2+</super> 작업의 B=MG, C/D=DNA 재배치 적발 포함). "
         "전 지표 원시 출력에서 재계산 → <code>data/verified_numbers.json</code>. 그림 1–4(300 dpi PNG+PDF), 35모델 전체 표(부록 A), 판정표(부록 B), 용어(부록 C), 국문 PDF."],
        ["<b>v1.1.0</b>", "2026-12-28<br/><b>업데이트: 2026-12-28 22:05 KST</b>",
         "<b>Major Revision — 구축 후 2026-12-28 GitHub main에 커밋 <code>67e792f17d4d6084addb0a32d3698668477ceebd</code>으로 반영(Release·tag·Zenodo 없음; AF3 수치·모델 JSON·그림 변경 없음).</b> 2026-12-28 ChatGPT + Gemini 독립 피어리뷰 교정 반영: "
         "(1) 초록 최상단에 조건당 단일 seed(5 diffusion sample = 실질 n=1/조건; 조건·seed 효과 분리 불가) 명시, 모든 5/5·25/25·35/35 분리·비교를 탐색적 기술통계(exploratory descriptive separation)로 격하(순열 p값 주장 제거); "
         "(2) RNA vs DNA 비등가 비교 한계 명확화(tRNA73 73 nt·pre-tRNA536 536 nt·29 bp dsDNA는 길이·구조 복잡성·예측 난도가 달라 직접 등가 비교 불가), pre-tRNA536의 RNA pLDDT 22.7–23.8을 ‘RNA 비결합 증거’로 쓰지 않고 ‘RNA 기질 배제 — 근거 부족 / DNA 기질·절단 위치·촉매 기전 확정 — 근거 부족’으로 절제, 셔플이 정상보다 높은 ipTM은 ‘AF3가 제안된 서열 특이성을 재현하지 못했다’는 감사 결론으로 제한; "
         "(3) <code>has_clash = 0.0</code>을 AF3 공식 전역 충돌 플래그(한 체인 50% 초과 또는 100개 초과 충돌 원자)로 정의하고 29/35 모델 겹침을 ‘전역 임계치 이하 국소 중첩(local overlaps below global clash thresholds)’으로 통일(불일치로 보이는 표현 전면 삭제), <code>ranking_score</code> 공식 산식 <code>0.8·ipTM + 0.2·pTM + 0.5·fraction_disordered − 100·has_clash</code> 명시 및 순위–계면 지표 불일치를 공식 산식상 예상되는 결과(알고리즘 결함 아님)로 표기; "
         "(4) 과잉 용어 전면 치환(인터페이스 예측 신뢰도 / 신뢰할 만한 상호작용 예측 없음 / 예측 신뢰도 상승 / 예측 신뢰도 하락) 및 <code>useStructureTemplate: false</code>를 ‘추론 시 템플릿 차단(MSA·학습 기억 유지)’으로 명시. 국문 PDF 재빌드."],
        ["<b>v1.2.0</b>", f"2026-12-28<br/><b>업데이트: {UPDATE_TS}</b>",
         "<b>교정 개정(Correction revision) — 로컬 전용(미push; 새 Release·tag·Zenodo 없음; 동일 원시 AF3 출력, 작업 재실행 없음).</b> 2026-12-28 22:35 KST 독립 수리·통계 감사(67e792f) 전면 교정: "
         "(F1) 36/37 경계 인산을 <b>위 18 P 또는 아래 13 P</b>로 정정(5′-인산 방향; v1.1.0의 아래 12 P는 한 뉴클레오타이드 어긋남) — 25/25 DNA 모델(10/10 Mg<super>2+</super> 모델)에서 더 가까운 경계 인산은 위 18 P로 보고 거리 불변; "
         "(F2) ‘셔플이 모든 지표에서 정상 우세’ 주장 <b>철회</b> — 정확한 25교차쌍 계수 명시(ipTM 25/25·25/25, 단백질–DNA pair ipTM 25/25·25/25, 단백질 pLDDT 25/25·22/25, 총 접촉 &lt;4 Å 13/25·15/25 각 1 동점, 염기 전용 접촉 &lt;4 Å 21/25·<b>0/25</b> — +Mg<super>2+</super>에서 정상 25/25 우세 평균 120.2 vs 102.6, 최소 원자 거리 19/25·0/25), ‘서열 무관 인산-앵커 dsDNA 도킹 양식’ 문구 철회; "
         "(M1) <code>ranking_score</code> 재현 검사를 ‘35/35 반올림까지’에서 <b>정확 6/35, 2자리 일치 28/35, 불일치 7/35</b>(평균 |잔차| 0.003143, 최대 0.008 N+Mg m4: 계산 0.548→0.55 vs 저장 0.54)로 정정; "
         "(M2) AF3 공식 <code>has_clash</code> 정의 — 고분자(단백질/RNA/DNA) 원자쌍 <b>1.1 Å</b> 이내(같은 체인 인접 잔기 제외), <b>&gt;100 원자 또는 체인 원자 &gt;50%</b> 충돌 시 플래그; 검증 수치 불변(has_clash=0 35/35, &lt;2.0 Å 29/35·117쌍, &lt;1.5 Å 19/35·39쌍, 최소 0.59 Å); "
         "(M3) 티민 <b>C7 메틸</b>을 당→염기로 재분류(9쌍): 인산 81, <b>당 24→15</b>, <b>염기 12→21</b>, 합 117, fig3 재생성; "
         "(M4) 접촉 빈도 임계치를 <b>반올림 전</b> 거리로 적용: 셔플 res108 &lt;4 Å <b>40%→60%</b>, res98 &lt;2 Å <b>0%→20%</b>, fig4 재생성; "
         "(M5) Mg<super>2+</super> 브리지 정의를 단백질 쪽 <b>≤2.6 Å</b>으로 정합(v1.1.0 코드는 3.0 Å 껍질 임계 상속)하고 인산 쪽 임계 민감도 제시(<b>≤3.8 Å 10/10, ≤3.5 Å 9/10, ≤3.2 Å 6/10, ≤3.0 Å 1/10</b>; 촉매 배위 확립 아님); "
         "(8항) Phase 1 DNA 조성 오타 A7 C6 G8 T8 → <b>A6 C6 G6 T11</b>; 2OSTref를 <b>이종 DNA 비교군</b>으로 재규정(결정구조 양성 대조 아님; Z 가닥 2-nt 어긋나 27 bp+2-nt 돌출, GC 62.1% vs 입력 29 bp blunt 41.4%); 참고문헌 교정(참고 [2] 제목, [4] 완전 인용, [6]은 Lorenz et al. 2011 ViennaRNA Package 2.0으로 교체 — v1.1.0 [6]의 DOI 10.1093/bioinformatics/btm007은 I-Ssp6803I 논문 Orlowski et al. 2007으로 [11]에 수록; [12] AF3 코드); 그림 1–2 문구(“stronger interface”·“template-free”·“bound”·“bridge forms”·“binds”) 제거 및 그림 1–4 재생성·재삽입; 06/07 글꼴 폴백·빈 글꼴 디렉터리 오통과 제거; 08 하드코딩 과잉 해석 문구 제거; v1.1.0 GitHub main 반영 메타데이터 정합; 계획된 후속 작업 <b>N+Mg / S+Mg 교차-seed 바꿔치기 — PENDING, NOT YET RUN</b>."],
        ["—", f"<b>{UPDATE_TS}</b>",
         "문서 최종 업데이트 시각 — 표지·문서정보표(표 1)·모든 페이지 머리글/꼬리글·본 버전 이력에 동일 기재. ORCID 0009-0007-7658-6561."],
    ]
    st.append(table_block(2, "버전 이력", make_table(verhist, [40, 102, 361], font_size=6.8, leading=9.0)))

    # ================= Ⅰ. 서론 =================
    st.extend(h1("Ⅰ", "서론"))
    st.extend(h2("1.1 난제 #202와 원문이 주장하는 것"))
    st.append(P(
        "Claude Conjecture #202(Anthropic, 버전 3, 2026-12-17T16:20:59Z; <code>conjectures.claude.com/genome-gazing/202</code>; status conjecture/Open; "
        "<code>content_sha256 16335696b592fbdb365ad7c9e4766ed5691da0277eb1d8e89615fc8d849ec7d8</code>)는 "
        "«박테리오파지 tRNA 전사체의 일부 삽입물이 리보자임이 아니라 단백질에 의해 절제될 수 있다»고 제안한다[1]. 카드는 "
        "«단백질 기반 tRNA 스플라이싱이 고세균·진핵생물을 넘어 세균의 바이러스로 확장될 수 있다»고 적는다. "
        "원문 페이지의 근거는 관찰·유전체 통계다: 메타게놈 split tRNA 검색(분할 tRNA 5,813 → 삽입물 862 → 417 clade, 중앙값 480 nt, 33 안티코돈, 36/37 위치), "
        "삽입물 끝 3 nt의 안티코돈 쌍 83% vs 7%, RNA-seq 환형 junction 31/303, Rfam 리보자임 무매치, 재결합 tRNA 반쪽의 희소성. "
        "원문은 AlphaFold·PDB 구조·구조 예측을 전혀 사용하지 않았고, 구조적 참조는 homing endonuclease I-Ssp6803I(PDB <code>2OST</code>) 인용뿐이다[2,3].", "body"))
    st.append(P(
        "<b>대표 사례 EFP01.</b> <i>Enterococcus phage</i> EFP01 게놈 <code>NC_047796.1</code>(155,053 bp)의 105,353..105,730(+)이 125-aa PD-(D/E)XK 엔도뉴클레아제 "
        "<code>YP_009788421.1</code>(Pfam PF11645)를 인코딩하고, 이 유전자는 분할 tRNA-Asn(GTT) 유전자의 36/37번 위치에 들어간 <b>463 nt 삽입물</b> 안에 있다. "
        "성숙 tRNA는 73 nt이며 <code>NC_106557.1</code>의 tRNA-Asn(gtt) 주석과 100% 동일하다(1단계 감사[9]). "
        "구조적으로 열린 두 질문은 다음과 같다: (i) 단백질이 <b>성숙 73-nt tRNA(RNA)</b> 또는 <b>인트론을 포함한 536-nt pre-tRNA(RNA)</b>와 상호작용하는가? "
        "(ii) tRNA 유전자에 해당하는 <b>29-bp dsDNA</b>를 2OST형 금속–인산 촉매 기하로 서열 특이적으로 도킹하는가?", "body"))
    st.extend(h2("1.2 이 감사의 범위 — 7조건 35모델(2×2 팩토리얼 + RNA 기질 조건 2종 + 2OST 참조 DNA)"))
    st.append(P(
        "이 작업은 Phase 2 컴퓨테이션 시험이다. AlphaFold Server(AF3)[7] 복합체 작업을 <b>7조건 × 5모델 = 35모델</b> 돌렸고, 모든 작업에 <code>useStructureTemplate: false</code>"
        "(추론 시 템플릿 차단만 — 입력 MSA와 모델 학습 기억은 유지)를 적용했으며, "
        "모든 수치를 출력 mmCIF 좌표·full-data JSON·summary confidences에서 이 패키지의 스크립트로 재계산했다. 설계는 dsDNA 부분에 대한 <b>2×2 팩토리얼</b>"
        "(정상 vs 조성 동일 셔플 × Mg<super>2+</super> 없음/있음)에 <b>RNA 기질 조건 2종</b>(성숙 tRNA 73 nt, 인트론 포함 pre-tRNA 536 nt)과 "
        "<b>이종(heterologous) 2OST 참조 29-bp dsDNA 비교군</b>(I-Ssp6803I Y 가닥; EFP01 뉴클레아제 125 aa vs I-Ssp6803I 150 aa, 2OST 결정 DNA는 2-nt 돌출 말단의 27-bp 듀플렉스·GC 62.1% vs 입력 blunt 29 bp·GC 41.4% — 결정구조 양성 대조가 아님)을 더한 것이다. "
        "<b>일곱 조건은 각각 단일 seed</b>로 제출했다(5 diffusion sample은 의사반복, 조건당 실질 n=1이며 독립 반복이 아니다). "
        "RNA 구성물(73 nt, 536 nt)은 29 bp dsDNA와 길이·구조 복잡성·예측 난도가 크게 달라 <b>등가 비교 대상이 아니다</b> — RNA 결과는 RNA 가설의 탐색적 점검이지 dsDNA 조건의 동등 대조군이 아니다.", "body"))
    st.append(P(
        "<b>선행 감사(범위 한정).</b> 2026-12-28 11:50–12:05 KST에 공개 인덱스(DataCite — Zenodo DOI 포함; GitHub 저장소·이슈; Europe PMC; OpenAlex; Crossref; "
        "커뮤니티 리더보드 2곳; 웹 검색)를 검색했고, <b>#202 선행 독립 감사는 0팀</b>이었다(Zenodo 자체 API는 HTTP 403이라 DataCite로 대체). "
        "관련 레코드는 PF11645/I-Ssp6803I/EFP01에 관한 기존 문헌뿐이다. 우선권 주장이 아니다.", "body"))

    # ================= Ⅱ. 방법 =================
    st.extend(h1("Ⅱ", "방법"))
    st.extend(h2("2.1 Phase 1 — 공개 기록 재검증(패키지 스냅샷)"))
    st.append(P(
        "Phase 1(전문: <code>docs/phase1-audit-2026-12-28.md</code>; 기계판독 스냅샷: <code>data/phase1/verification_summary.json</code>)은 "
        "NCBI RefSeq/GenBank(<code>NC_047796.1</code>, <code>NC_106557.1</code>, <code>NC_129615.1</code>, <code>NC_129838.1</code>, <code>NC_102779.1</code>, <code>NC_000911.1</code>), "
        "UniProt(<code>A0A288TXW0</code>), InterPro/Pfam(<code>PF11645</code>, IPR021671, IPR011856), RCSB PDB(<code>2OST</code>), "
        "AlphaFold DB(<code>A0A288TXW0</code>, <code>Q57253</code>)를 조회하고 로컬 서열·RNAfold·HMM 분석을 수행했다. "
        "3.1절의 모든 수치는 그 JSON에서 읽은 것이며 손으로 옮겨 적지 않았다.", "body"))
    st.extend(h2("2.2 AlphaFold Server 작업, 입력, 추론 시 템플릿 차단 검증, 체인 동일성"))
    st.append(P(
        "AlphaFold Server(dialect <code>alphafoldserver</code>, version 3)에 복합체 작업 7건을 제출했다(작업당 단백질 체인 1개, <code>useStructureTemplate: false</code>, 모델 5개). "
        "<b><code>useStructureTemplate: false</code>의 의미:</b> <b>추론 시 템플릿 사용만 차단</b>한다 — 입력 MSA와 모델의 학습 기억(학습 파라미터)은 그대로 유지되며, 실험 구조나 AFDB 구조가 템플릿으로 제공되지는 않는다. "
        "패키지 <code>inputs/</code> JSON 7종은 각 실행의 <code>job_request.json</code>과 파싱 동등성이 7/7 동일하다(<code>data/verified_numbers.json → input_checks</code>).", "body"))
    t_jobs = [
        ["키", "작업 이름 · seed", "입력 → 출력 체인 (mmCIF 검증)", "서열 · 특징", "모델"],
        ["<b>T</b>", "<code>CONJ202_nuclease_tRNA73_native</code> · <b>202001</b>", "단백질 + RNA 73 nt → <b>A=단백질 · B=RNA</b>", "성숙 tRNA-Asn(GUU) 73 nt RNA · 198 토큰", "5"],
        ["<b>P</b>", "<code>CONJ202_nuclease_pretRNA536_native</code> · <b>202004</b>", "단백질 + RNA 536 nt → <b>A=단백질 · B=RNA</b>", "인트론 포함 pre-tRNA-Asn(GTT) 536 nt(36+463+37) · 661 토큰", "5"],
        ["<b>N</b>", "<code>CONJ202_nuclease_dsDNA29_native</code> · <b>202006</b>", "단백질 + DNA 위/아래 → <b>A=단백질 · B=위 · C=아래</b>", "정상 29 bp(tRNA 유전자 20–48; 안티코돈 15–17 GTT) · 183 토큰", "5"],
        ["<b>S</b>", "<code>CONJ202_nuclease_dsDNA29_shuffled</code> · <b>202007</b>", "단백질 + DNA 위/아래 → <b>A=단백질 · B=위 · C=아래</b>", "조성 동일 셔플 29 bp · 183 토큰", "5"],
        ["<b>N+Mg</b>", "<code>CONJ202_nuclease_dsDNA29_native_MG</code> · <b>202010</b>", "단백질+DNA 위/아래+MG → <b>A=단백질 · B=MG · C=위 · D=아래</b> (재배치)", "정상 29 bp + Mg<super>2+</super> 1개 · 184 토큰", "5"],
        ["<b>S+Mg</b>", "<code>CONJ202_nuclease_dsDNA29_shuffled_MG</code> · <b>202011</b>", "단백질+DNA 위/아래+MG → <b>A=단백질 · B=MG · C=위 · D=아래</b> (재배치)", "셔플 29 bp + Mg<super>2+</super> 1개 · 184 토큰", "5"],
        ["<b>R</b>", "<code>CONJ202_nuclease_dsDNA29_2OSTref</code> · <b>202008</b>", "단백질 + DNA 위/아래 → <b>A=단백질 · B=위 · C=아래</b>", "2OST 참조 29 bp(I-Ssp6803I 표적 DNA, blunt 29-mer) · 183 토큰", "5"],
    ]
    st.append(table_block(3, "AF3 7조건 입력과 출력 체인(각 5모델 = 35모델; 조건당 단일 seed) · 전부 <code>useStructureTemplate: false</code>(추론 시 템플릿 차단; MSA·학습 기억 유지)",
                          make_table(t_jobs, [30, 128, 188, 122, 35], font_size=5.9, leading=7.9)))
    st.append(P(
        "<b>서열.</b> 단백질(125 aa): <code>MLAFLEQGYNVLTPYGDCERYDFVADIKGNLVRIQVKTSKLARRGNGFNFSMRSSNRQNGAILHHRYTKEEIDFFATYYQDKCYLVPVEECGAEKTLRLDPPENGQRYSMAEDYELEVMLKRYYG</code>. "
        "성숙 tRNA(73 nt RNA): <code>UUCACCUAUGAUGAAACGGUAUCAUGACUGGCUGUUAACCAGUUCUUGUAGGUUCAAGUCCUGCUAGGUGAGU</code>. "
        "pre-tRNA536은 같은 36-nt 5′ exon + 463-nt 삽입물(75 leader + 378 ORF + 10 trailer) + 37-nt 3′ exon = 536 nt이며 <code>inputs/af3_202_nuclease_pretRNA536_native_notemplate.json</code>에 있다. "
        "정상 29-bp dsDNA(위 = tRNA 유전자 20–48, 안티코돈 15–17 GTT): <code>TATCATGACTGGCTGTTAACCAGTTCTTG</code> / 아래 <code>CAAGAACTGGTTAACAGCCAGTCATGATA</code>. "
        "조성 동일 셔플 29-bp dsDNA: 위 <code>GACCGGTCATTATTCTCTGATGCTGTATA</code> / 아래 <code>TATACAGCATCAGAGAATAATGACCGGTC</code>. "
        "2OST 참조 29-bp dsDNA(Y 가닥; 조성 A7 C8 G10 T4, GC 62.1%): 위 <code>GAGGCCTTCGGGCTCATAACCCGAAGGGA</code> / 아래 <code>TCCCTTCGGGTTATGAGCCCGAAGGCCTC</code>. 2OST 결정에서 Z 가닥은 2 nt 어긋나 있어 2-nt 돌출 말단의 27-bp 듀플렉스를 이루며, 여기서는 blunt 29-bp 듀플렉스로 단순화했다. 정상/셔플 29-mer 조성은 A6 C6 G6 T11(GC 41.4%)이다.", "body"))
    st.append(P(
        "<b>템플릿 차단 검증(추론 시).</b> 제출 7/7 작업 요청 모두 <code>useStructureTemplate: false</code>; 출력 폴더 7개 모두 <code>templates/</code> 디렉터리 없음; "
        "35개 모델 mmCIF 전부에서 문자열 <code>_ma_template</code> <b>0회</b>(스크립트가 행 단위로 확인). 이는 추론 시 템플릿 차단만 검증하며 입력 MSA·학습 기억은 유지된다.", "body"))
    t_chain = [
        ["역할", "출력 체인(mmCIF)", "검증 근거(35/35 모델)", "토큰 · 원자", "판정"],
        ["단백질", "A", "CA 원자 서열 = YP_009788421.1 (125 aa)과 정확히 일치", "125 · 1031", "통과"],
        ["RNA (T)", "B", "P 원자 서열 = 입력 73-nt RNA와 일치(A/C/G/U)", "73 · 1549", "통과"],
        ["RNA (P)", "B", "P 원자 서열 = 입력 536-nt pre-tRNA와 일치(A/C/G/U)", "536 · 11419", "통과"],
        ["DNA 위", "B (N,S,R) · C (N+Mg,S+Mg)", "P 원자 서열 = 입력 위 가닥 29 nt와 일치", "29 · 593 (R 600)", "통과"],
        ["DNA 아래", "C (N,S,R) · D (N+Mg,S+Mg)", "P 원자 서열 = 입력 아래 가닥 29 nt(역상보)와 일치", "29 · 598 (R 591)", "통과"],
        ["Mg", "B (N+Mg,S+Mg)", "MG 원자 1개만 존재(원소 MG)", "1 · 1", "통과"],
    ]
    st.append(table_block(4, "체인 귀속 검증 — 출력 mmCIF 서열과 full-data 토큰·원자 수로 확인(35/35 모델)",
                          make_table(t_chain, [54, 106, 222, 66, 55], font_size=6.4, leading=8.4)))
    st.append(P(
        "<b>체인 재배치 적발.</b> Mg<super>2+</super> 작업 2건(seed 202010, 202011)에서 제출 순서는 단백질, DNA-top, DNA-bottom, MG(4 엔티티)이지만 "
        "출력 mmCIF는 <b>A = 단백질, B = MG, C = DNA-top, D = DNA-bottom</b>이다. RNA 작업 2건은 A=단백질, B=RNA; 비-Mg DNA 작업(N, S, R 2OSTref)은 A=단백질, B=DNA-top, C=DNA-bottom 그대로다. "
        "모든 역할 기반 지표(단백질–DNA, Mg–DNA, Mg–단백질)는 입력 순서를 가정하지 않고 이 검증된 역할 지도로 계산했다.", "body"))
    st.extend(h2("2.3 지표·접촉 정의·통계"))
    st.append(P(
        "모든 지표는 <code>scripts/01_analyze_af3_35models.py</code>가 NumPy로 로컬 AF3 출력에서 재계산해 <code>data/verified_numbers.json</code>에 저장한다. "
        "• <b>AF3 신뢰도:</b> summary_confidences의 ipTM, pTM, ranking_score, <code>has_clash</code>, <code>fraction_disordered</code>, chain_iptm, chain-pair ipTM, "
        "chain-pair PAE 최솟값. "
        "• <b><code>ranking_score</code>:</b> 공식 합성식 <code>0.8·ipTM + 0.2·pTM + 0.5·fraction_disordered − 100·has_clash</code>이며, 저장된 2자리 ipTM/pTM으로 재계산하면 <b>정확 일치 6/35, 2자리 일치 28/35, 불일치 7/35</b>(평균 |잔차| 0.003143, 최대 0.008 — N+Mg m4: 계산 0.548 → 0.55 vs 저장 0.54)로 2자리 입력·출력 반올림으로 설명된다. pTM이 가중치 0.2로 들어가고 구성물마다 달라지므로 "
        "<b>ranking_score가 ipTM과 같은 순서를 주지 않을 수 있다</b> — 이러한 순위–계면 지표 불일치는 공식 산식상 예상되는 결과이며 알고리즘 결함이 아니다. "
        "• <b><code>has_clash</code>:</b> 공개된 AlphaFold 3 코드[12]의 <b>전역</b> 충돌 플래그다. 고분자(단백질/RNA/DNA) 원자로 필터한 뒤 <b>1.1 Å</b> 이내 고분자 원자쌍(같은 체인 인접 잔기는 제외)을 충돌로 보고, 한 체인의 충돌 원자가 <b>100개 초과</b>이거나 체인 원자의 <b>50% 초과</b>일 때만 표시된다. "
        "따라서 <code>has_clash = 0.0</code>은 <b>전역 충돌 임계치 이하의 국소 중첩(local overlaps below global clash thresholds)</b>을 배제하지 못한다(mmCIF에서 단백질–핵산 중원자쌍 &lt;2.0 Å 및 &lt;1.5 Å로 재계산). "
        "PAE 최솟값은 full-data PAE 행렬(토큰 A × NA)에서도 다시 계산해 summary와 교차 확인하고(35모델 모두 0.15 Å 이내), "
        "<b>PAE 중앙값</b>(A×NA 행렬 전체의 중앙값)도 함께 보고한다. "
        "• <b>pLDDT:</b> mmCIF B-factor에서 체인별 원자 평균(all-atom, Cα)과 잔기별 평균. "
        "• <b>거리·접촉:</b> mmCIF 중원자(수소 없음) 유클리드 거리. «접촉 &lt;4.0 Å»은 단백질–핵산 중원자쌍; «겹침»은 &lt;2.0 Å과 &lt;1.5 Å 쌍; 모델별 최소 원자 거리를 기록. "
        "염기 전용 접촉은 당-인산 골격 원자(<code>P, OP1–OP3, O5′, C5′, C4′, O4′, C3′, O3′, C2′, O2′, C1′</code>)를 제외한다. 잔기별 접촉 빈도는 <b>반올림 전</b> 최소 거리로 임계치와 비교한다(v1.2.0 수정: v1.1.0은 2자리 반올림 최소값에 임계치를 적용해 셔플 res108 3.9975 Å을 4.00으로, res98 1.9967 Å을 2.00으로 오분류). 겹침 원자쌍의 원자 분류는 인산(P/OP1–OP3)·당(프라임 표시 원자)·염기(티민 C7 메틸 포함)이며, v1.2.0에서 C7 메틸 9쌍을 당→염기로 재분류했다(117쌍: 인산 81, 당 15, 염기 21). "
        "• <b>촉매 기하:</b> D22, Q35, K37(및 보조 산성 D17, D26)에서 핵산 원자·인산 원자(<code>P, OP1–OP3</code>)·36/37 경계 인산(<b>위 뉴클레오타이드 18 P 또는 아래 13 P</b> — 5′-인산 방향: 위 18 P는 위 17|18 단계의 5′ 인산이고, 역평행 아래 가닥(아래 q는 위 30−q와 쌍)의 아래 13 P가 같은 단계에 속함; v1.2.0에서 v1.1.0의 아래 12 P를 한 뉴클레오타이드 정정; 25/25 DNA 모델·10/10 Mg<super>2+</super> 모델에서 더 가까운 경계 인산은 위 18 P)까지 최소 거리. "
        "DNA 뉴클레오타이드는 29-bp 위 가닥 좌표(위 1–29 = tRNA 20–48; 아래 q는 위 30−q와 쌍)와 tRNA 번호(위 p → tRNA p+19)로 변환한다. "
        "• <b>Mg<super>2+</super> 기하:</b> Mg에서 단백질 중원자(&lt;3.0 Å 배위 껍질, 서술용), 가장 가까운 DNA 인산, DNA 임의 원자, 염기 원자, 36/37 경계 인산(위 18 P 또는 아래 13 P)까지. "
        "«브리지»는 D22/Q35/K37 또는 V36 O 단백질 원자가 Mg에서 <b>≤2.6 Å</b>이고 DNA 인산 원자가 Mg에서 <b>≤3.8 Å</b>인 경우로 정의한다(2OST Ca–리간드 2.26–2.40 Å). v1.2.0은 단백질 쪽을 직접 ≤2.6 Å으로 평가하고(v1.1.0 코드는 3.0 Å 껍질 임계를 상속), 인산 쪽 임계 민감도(≤3.8 Å 10/10, ≤3.5 Å 9/10, ≤3.2 Å 6/10, ≤3.0 Å 1/10)를 보고한다. "
        "• <b>통계:</b> 조건당 5모델은 <b>조건당 단일 seed에서 나온 diffusion sample — 의사반복이며 조건당 실질 n = 1</b>이다. <b>조건 효과와 seed 효과는 분리할 수 없다</b>. "
        "두 조건(5 vs 5) 비교는 범위·평균·방향성 25교차쌍 수(5/5, 25/25)를 <b>탐색적 기술 분리(exploratory descriptive separation)</b>로만 보고한다. "
        "p값은 붙이지 않는다 — 정확 순열확률(1/252)은 교환가능한 독립 반복을 전제하는데, 단일 seed diffusion sample은 독립 반복이 아니다. "
        "• <b>1단계</b> 수치는 여기서 재계산하지 않고 <code>data/phase1/verification_summary.json</code> 스냅샷에서 가져온다.", "body"))

    # ================= Ⅲ. 결과 =================
    st.extend(h1("Ⅲ", "결과"))
    st.extend(h2("3.1 Phase 1 — 공개 기록이 확립하는 것(요약)"))
    t_p1 = [
        ["항목", "검증된 값"],
        ["난제 #202", "버전 3 · 2026-12-17T16:20:59Z · status conjecture (Open) · 페이지 content_sha256 <code>16335696…ac7d8</code> · 사이트 인덱스 revision 1797962665"],
        ["게놈", "<code>NC_047796.1</code>(<i>Enterococcus phage</i> EFP01), 155,053 bp; 숙주 <i>Enterococcus faecium</i> PFL01"],
        ["엔도뉴클레아제 CDS", "<code>105,353..105,730 (+)</code>, 378 nt; locus <code>HOR47_gp109</code>; 단백질 <code>YP_009788421.1</code> <b>125 aa</b> (SHA-256 <code>20a4e879…619c58</code>)"],
        ["도메인", "Pfam <b>PF11645 (PDDEXK_5)</b> 98.0 bits, E 2.5×10<super>-32</super>(domain i-E 2.8×10<super>-32</super>, envelope 1–117, 정렬 2–116, HMM 열 16–137); InterPro IPR021671·IPR011856; Gene3D 3.40.1350.10"],
        ["분할 tRNA-Asn(GTT)", "5′ exon 105,242..105,277 (36 nt) + 삽입물 <b>105,278..105,740 (463 nt</b> = 75 leader + 378 ORF + 10 trailer) + 3′ exon 105,741..105,777 (37 nt) = <b>536-nt pre-tRNA</b>"],
        ["성숙 tRNA", "<b>73 nt</b>, 안티코돈 34–36 <code>GTT</code>; <code>NC_106557.1</code> tRNA-Asn(gtt) 주석(<code>complement(48347..48419)</code>)과 100% 동일; MFE −22.1 kcal/mol; pre-tRNA(536 nt) MFE −124.3 kcal/mol"],
        ["삽입물–안티코돈 stem", "안티코돈 34–36 ↔ 삽입물 끝 3 nt <code>AGC</code> <b>3/3</b>(G–U wobble 포함); 삽입물 첫 5 nt <code>TTTTC</code> ↔ −8..−4 <code>TAGAA</code> <b>4/5</b> → <b>7/8</b>"],
        ["2OST 촉매 대응", "I-Ssp6803I <b>D36/Q49/K51 → D22/Q35/K37</b>; D31/D40 → D17/D26; N-말단 α1 D8/E11은 대응 없음(125 vs 150 aa; HMM 열 115개에서 동일성 26.1%)"],
        ["2OST 참조(체인 A)", "3.1 Å X-ray 사량체 + 27-bp 듀플렉스(2-nt 돌출 말단, 체인 Y/Z 각 29 nt·Z가 2 nt 어긋남, GC 62.1%) + Ca<super>2+</super> 2개; Ca<super>2+</super>–Y18 OP1 <b>2.40 Å</b>; D36 OD2–Ca 2.27; Q49 OE1–Ca 2.26; V50 O–Ca 2.27; D36 OD1–OP1 <b>2.90</b>; Q49 OE1–OP1 <b>3.23</b>; K51 NZ–P 6.65; D8 OD1–P 8.31 Å; Ca<super>2+</super>는 17/18 인산 = tRNA <b>36/37</b> 경계에 배위"],
        ["템플릿 순환", "AFDB <code>A0A288TXW0</code> <b>HTTP 404</b>(모델 없음); PF11645 PDB 구조는 2OST 단 하나 → 모든 입력 <code>useStructureTemplate: false</code>"],
        ["선행 감사", "검색된 공개 인덱스에서 <b>0팀</b>(2026-12-28 12:05 KST); Zenodo API HTTP 403 → DataCite 대체; 우선권 주장 아님"],
        ["Phase 1 AF3 입력 검증", "JSON 10종 준비(2,774 토큰, 오류 0); <b>이 패키지에서 7종 제출·분석</b>(202001, 202004, 202006, 202007, 202008, 202010, 202011)"],
    ]
    st.append(table_block(5, "Phase 1 핵심 사실 (출처: data/phase1/verification_summary.json · Phase 1 감사 보고서[9])",
                          make_table(t_p1, [88, 415], font_size=6.4, leading=8.6)))

    st.extend(h2("3.2 추론 시 템플릿 차단 검증과 체인 매핑"))
    st.append(P(
        "• 7/7 제출 작업 요청에서 <code>useStructureTemplate: false</code>(추론 시 템플릿 차단만; MSA·학습 기억 유지); <b><code>templates/</code> 디렉터리 0개</b>; <b>35/35 mmCIF에서 <code>_ma_template</code> 행 0</b>.\n"
        "• 체인 매핑은 35/35 모델에서 검증(서열·토큰 수·원자 수): 단백질 A = 125 aa; RNA 작업 B = 73 nt(tRNA73) 또는 536 nt(pre-tRNA536); DNA 작업 B/C = 위/아래 29 nt(2OSTref 포함); "
        "<b>Mg<super>2+</super> 작업 A = 단백질, B = MG, C = DNA-top, D = DNA-bottom</b>. 두 Mg<super>2+</super> 작업만 입력 순서와 다른 <b>체인 재배치</b>(단백질, DNA-top, DNA-bottom, MG → 단백질, MG, DNA-top, DNA-bottom)가 있었고, "
        "이는 입력 순서를 가정하지 않고 출력 기반 assert로 잡았다.\n"
        "• full-data PAE 행렬 최솟값은 35모델 전부에서 summary_confidences의 <code>chain_pair_pae_min</code>과 0.15 Å 이내로 일치한다.", "body"))

    st.extend(h2("3.3 RNA 기질 — 성숙 tRNA73은 신뢰할 상호작용 예측 없음; pre-tRNA536은 RNA 배제 증거로 사용 불가 (그림 1, 그림 4)"))
    t_rna = [
        ["지표 (5모델)", "tRNA73 정상 (RNA) · 202001", "pre-tRNA536 정상 (RNA) · 202004"],
        ["ipTM", f"<b>{R('trna73_native', 'iptm')}</b> (평균 {M('trna73_native', 'iptm', '{:.3f}')})", f"<b>{R('pretrna536_native', 'iptm')}</b> (평균 {M('pretrna536_native', 'iptm', '{:.3f}')})"],
        ["pTM", R("trna73_native", "ptm"), R("pretrna536_native", "ptm")],
        ["chain-pair ipTM 단백질–RNA", R("trna73_native", "pair_iptm_A_RNA"), R("pretrna536_native", "pair_iptm_A_RNA")],
        ["PAE 최소 단백질→RNA / RNA→단백질", f"<b>{R('trna73_native', 'pae_min_A_to_NA', '{:.1f}')} Å</b> / {R('trna73_native', 'pae_min_NA_to_A', '{:.1f}')} Å",
         f"<b>{R('pretrna536_native', 'pae_min_A_to_NA', '{:.1f}')} Å</b> / {R('pretrna536_native', 'pae_min_NA_to_A', '{:.1f}')} Å"],
        ["PAE 중앙값 단백질→RNA / RNA→단백질", "— (73-nt 소형 RNA)", f"<b>{R('pretrna536_native', 'pae_median_A_to_NA', '{:.1f}')} Å</b> / {R('pretrna536_native', 'pae_median_NA_to_A', '{:.1f}')} Å"],
        ["단백질 pLDDT all-atom (Cα)", f"{R('trna73_native', 'plddt_A_all', '{:.1f}')} ({R('trna73_native', 'plddt_A_CA', '{:.1f}')})", f"{R('pretrna536_native', 'plddt_A_all', '{:.1f}')} ({R('pretrna536_native', 'plddt_A_CA', '{:.1f}')})"],
        ["RNA pLDDT", R("trna73_native", "plddt_NA", "{:.1f}"), f"<b>{R('pretrna536_native', 'plddt_NA', '{:.1f}')}</b>"],
        ["접촉 &lt;4 Å (원자쌍)", f"{R('trna73_native', 'contacts_lt4', '{:.0f}')} (16–22잔기; 12–17 뉴클레오타이드)", f"{R('pretrna536_native', 'contacts_lt4', '{:.0f}')} (21–34잔기; 21–25 뉴클레오타이드)"],
        ["접촉 &lt;2 Å (겹침)", f"<b>{R('trna73_native', 'contacts_lt2', '{:.0f}')}쌍, 5/5 모델</b>; 최소 {R('trna73_native', 'min_atom_dist')} Å",
         f"<b>{R('pretrna536_native', 'contacts_lt2', '{:.0f}')}쌍, 5/5 모델</b>; 최소 <b>{R('pretrna536_native', 'min_atom_dist')} Å</b>"],
        ["염기 전용 접촉 &lt;4 Å", "10–42쌍 (3–6 뉴클레오타이드)", f"{R('pretrna536_native', 'base_contacts_lt4', '{:.0f}')}쌍 (7–16 뉴클레오타이드)"],
        ["촉매 삼원체 → RNA 최소 거리", f"{R('trna73_native', 'catalytic_triad_min_DNA')} Å (평균 {M('trna73_native', 'catalytic_triad_min_DNA')})",
         f"<b>{R('pretrna536_native', 'catalytic_triad_min_DNA')} Å</b> (평균 {M('pretrna536_native', 'catalytic_triad_min_DNA')})"],
        ["→ D22 / Q35 / K37 최소 거리", f"{R('trna73_native', 'catalytic_min_D22')} / {R('trna73_native', 'catalytic_min_Q35')} / {R('trna73_native', 'catalytic_min_K37')} Å",
         f"{R('pretrna536_native', 'catalytic_min_D22')} / {R('pretrna536_native', 'catalytic_min_Q35')} / {R('pretrna536_native', 'catalytic_min_K37')} Å"],
    ]
    st.append(table_block(6, "RNA 기질 2조건 요약 — 성숙 tRNA73(seed 202001) vs 인트론 포함 pre-tRNA536(seed 202004). 주의: RNA 기질(73 nt·536 nt)과 29 bp dsDNA 비교군은 길이·구조·예측 난도가 달라 등가 비교가 아니다.",
                          make_table(t_rna, [130, 186, 187], font_size=6.1, leading=8.2)))
    st.append(P(
        "<b>성숙 tRNA73: 신뢰할 만한 상호작용 예측 없음.</b> 인터페이스 예측 신뢰도는 바닥이다(ipTM 0.09–0.15; PAE 양방향 ~20 Å). 단백질 폴드 자체도 이 작업에서는 낮은 신뢰도로 예측된다"
        "(평균 pLDDT 61.5–64.5 vs DNA 4조건 83.7–91.7 — 서로 다른 크기의 기질 클래스). AF3는 그럼에도 단백질을 RNA에 기하학적으로 접촉시켰고(5/5 모델에서 2 Å 미만 국소 중첩 포함) "
        "이는 지지된 인터페이스가 아니라 신뢰 없는 배치다. 73-nt RNA와 29-bp dsDNA는 길이·구조 복잡성이 달라 이 결과는 dsDNA 조건과 직접 비교할 수 없다.\n"
        "<b>pre-tRNA536: 기질 예측 신뢰도가 매우 낮음(RNA pLDDT 22.7–23.8); 신뢰할 상호작용 예측 없음 — RNA 기질 배제의 증거로 사용 불가.</b> "
        "ipTM 0.10–0.27(평균 0.188), pTM 0.23–0.25로 역시 신뢰 구간 아래이며, "
        "PAE 최소 16.8–26.8 Å보다 결정적으로 <b>PAE 중앙값 31.1–31.6 Å</b>이 전체 정렬을 말해 준다 — 단백질–RNA 상대 배치가 사실상 무정보이고, "
        "<b>RNA pLDDT 22.7–23.8</b>로 기질 자체의 접힘이 AF3에서 신뢰성 있게 예측되지 않았다(Figure 4A: 단백질 pLDDT도 68.1–70.4로 DNA 조건보다 낮다). "
        "그럼에도 촉매 삼원체가 RNA 인산 근처에 오는 모델이 있다(최소 0.92 Å; m1에서 <b>K37 NZ–B456 A OP1 0.92 Å</b>, m0 A93 N–B410 A OP1 1.22 Å 등; "
        "겹침 &lt;2 Å 2–15쌍, 최소 0.74–1.67 Å, 그런데 <code>has_clash = 0.0</code>). 기하 접촉이 심지어 1 Å 미만으로 겹쳐도, "
        "인터페이스 신뢰도(ipTM ≤0.27)와 기질 예측 신뢰도 부족(pLDDT 23, PAE 중앙값 31 Å) 때문에 <b>상호작용 증거로 쓸 수 없다</b>. "
        "큰 RNA의 접힘 실패와 상호작용 부재를 구분할 수 없다는 것이 pre-tRNA536 시험의 한계이므로, 이 작업은 RNA 기질 배제의 증거로 쓰지 않는다(«RNA 기질 배제 — 근거 부족»).", "body"))

    st.extend(h2("3.4 2OST 참조 DNA(이종 DNA 비교군) — 신뢰할 만한 도킹이 예측되지 않는다 (그림 1, 그림 3)"))
    t_r = [
        ["지표 (5모델)", "2OST 참조 29-bp dsDNA (blunt 29-mer) · seed 202008"],
        ["ipTM / pTM", f"<b>{R('dsdna29_2ostref', 'iptm')}</b> (평균 {M('dsdna29_2ostref', 'iptm', '{:.3f}')}) / {R('dsdna29_2ostref', 'ptm')}"],
        ["chain-pair ipTM 단백질–DNA (평균) / DNA 이중가닥", f"{R('dsdna29_2ostref', 'pair_iptm_A_NA_mean')} / {R('dsdna29_2ostref', 'pair_iptm_NA_duplex')}"],
        ["PAE 최소 / 중앙값 단백질→DNA", f"<b>{R('dsdna29_2ostref', 'pae_min_A_to_NA', '{:.1f}')} Å</b> / {R('dsdna29_2ostref', 'pae_median_A_to_NA', '{:.1f}')} Å"],
        ["단백질 pLDDT all-atom (Cα)", f"{R('dsdna29_2ostref', 'plddt_A_all', '{:.1f}')} ({R('dsdna29_2ostref', 'plddt_A_CA', '{:.1f}')})"],
        ["DNA pLDDT", R("dsdna29_2ostref", "plddt_NA", "{:.1f}")],
        ["접촉 &lt;4 Å (원자쌍)", f"{R('dsdna29_2ostref', 'contacts_lt4', '{:.0f}')} — m0 152, m1 121, m2 144, <b>m3 0, m4 0</b>"],
        ["겹침 &lt;2 Å / 최소 원자 거리", f"{R('dsdna29_2ostref', 'contacts_lt2', '{:.0f}')}쌍 (m0–m2만) / <b>{R('dsdna29_2ostref', 'min_atom_dist')} Å</b> (m0 0.77, m1 1.21, m2 1.16; <b>m3 52.56, m4 40.37 = 완전 이탈</b>)"],
        ["촉매 삼원체 → DNA 최소 거리", f"{R('dsdna29_2ostref', 'catalytic_triad_min_DNA')} Å (m0–m2 3.17–4.15; m3 74.82, m4 59.39 아예 멂)"],
        ["has_clash (전역 플래그)", "0.0 (5/5)"],
    ]
    st.append(table_block(7, "2OST 참조 DNA 조건(이종 비교군, seed 202008) 요약 — 점수·접촉·이탈",
                          make_table(t_r, [150, 353], font_size=6.6, leading=8.8)))
    st.append(P(
        "<b>2OST 참조 DNA: 신뢰할 만한 도킹 예측 없음.</b> 2OST(I-Ssp6803I)가 자르는 표적 DNA 29-mer에 대해 EFP01 뉴클레아제는 ipTM <b>0.13–0.26</b>(평균 0.196), "
        "pTM 0.58–0.67, PAE 최소 11.4–29.8 Å·중앙값 23.0–31.5 Å, DNA pLDDT <b>39.9–47.2</b>로 신뢰 구간 아래다. "
        "모델별로 이질적이다: <b>m3–m4는 접촉 0쌍, 최소 원자 거리 40.37·52.56 Å로 완전 이탈</b>(ipTM 0.13, pLDDT 단백질 77.1–77.6)이고, "
        "<b>m0–m2</b>는 ipTM 0.23–0.26, PAE 최소 11.4–12.4 Å로 약하게 접촉하지만 <b>Arg44 NH1/CZ/NH2가 위 B6 DC의 OP2/P와 0.77–1.21 Å로 국소 중첩</b>되는 "
        "무신뢰 접촉(2–5쌍 &lt;2 Å; <code>has_clash = 0.0</code>)이다. 촉매 삼원체는 m0–m2에서 DNA에 3.17–4.15 Å로 접촉하지만 인터페이스 신뢰도(ipTM 0.23–0.26, PAE 중앙값 23.0–24.1 Å)가 없고 36/37 경계 인산까지는 13.9–15.1 Å 떨어져 있다. "
        "AF3는 2OST 표적 DNA에 대한 EFP01 뉴클레아제의 도킹을 신뢰성 있게 예측하지 않는다(2OST 표적 DNA도 신뢰할 만한 도킹을 보이지 않는다). "
        "<b>이 조건은 이종 DNA 비교군이며 결정구조 양성 대조가 아니다.</b> EFP01 뉴클레아제(125 aa)는 150-aa I-Ssp6803I와 HMM 열 115개에서 동일성 26.1%이고, 2OST 결정 DNA는 입력과 다르다: "
        "결정의 듀플렉스는 2-nt 돌출 말단의 27 bp(체인 Y·Z 각 29 nt, Z가 2 nt 어긋남)이고 GC 62.1%이며, 입력은 Y 가닥의 blunt 29-bp 듀플렉스로 GC 41.4%(정상 tRNA 유전자 29-mer와 같은 GC)이다. "
        "따라서 이 가닥의 결과는 효소 자신의 결정학적 자리가 아니라 이종 표적을 비교한 것이다.", "body"))

    st.extend(h2("3.5 2×2 팩토리얼 29-bp dsDNA: 인터페이스 지표에서 셔플이 더 높은 예측 신뢰도(탐색적, 일부 지표는 정상 우세) (그림 1)"))
    t_2x2 = [
        ["지표 (5모델씩)", "<b>N</b> 정상 · 202006", "<b>S</b> 셔플 · 202007", "<b>N+Mg</b> 정상+Mg<super>2+</super> · 202010", "<b>S+Mg</b> 셔플+Mg<super>2+</super> · 202011"],
        ["ipTM", f"<b>{R('dsdna29_native', 'iptm')}</b> ({M('dsdna29_native', 'iptm', '{:.3f}')})", f"<b>{R('dsdna29_shuffled', 'iptm')}</b> ({M('dsdna29_shuffled', 'iptm', '{:.3f}')})",
         f"<b>{R('dsdna29_native_mg', 'iptm')}</b> ({M('dsdna29_native_mg', 'iptm', '{:.3f}')})", f"<b>{R('dsdna29_shuffled_mg', 'iptm')}</b> ({M('dsdna29_shuffled_mg', 'iptm', '{:.3f}')})"],
        ["pTM", R("dsdna29_native", "ptm"), R("dsdna29_shuffled", "ptm"), R("dsdna29_native_mg", "ptm"), R("dsdna29_shuffled_mg", "ptm")],
        ["chain-pair ipTM 단백질–DNA (평균)", f"{R('dsdna29_native', 'pair_iptm_A_NA_mean')} ({M('dsdna29_native', 'pair_iptm_A_NA_mean', '{:.3f}')})",
         f"{R('dsdna29_shuffled', 'pair_iptm_A_NA_mean')} ({M('dsdna29_shuffled', 'pair_iptm_A_NA_mean', '{:.3f}')})",
         f"{R('dsdna29_native_mg', 'pair_iptm_A_NA_mean')} ({M('dsdna29_native_mg', 'pair_iptm_A_NA_mean', '{:.3f}')})",
         f"{R('dsdna29_shuffled_mg', 'pair_iptm_A_NA_mean')} ({M('dsdna29_shuffled_mg', 'pair_iptm_A_NA_mean', '{:.3f}')})"],
        ["chain-pair ipTM DNA 이중가닥", R("dsdna29_native", "pair_iptm_NA_duplex"), R("dsdna29_shuffled", "pair_iptm_NA_duplex"), R("dsdna29_native_mg", "pair_iptm_NA_duplex"), R("dsdna29_shuffled_mg", "pair_iptm_NA_duplex")],
        ["PAE 최소 단백질→DNA", f"<b>{R('dsdna29_native', 'pae_min_A_to_NA', '{:.1f}')} Å</b> ({M('dsdna29_native', 'pae_min_A_to_NA', '{:.2f}')})", f"<b>{R('dsdna29_shuffled', 'pae_min_A_to_NA', '{:.1f}')} Å</b> ({M('dsdna29_shuffled', 'pae_min_A_to_NA', '{:.2f}')})",
         f"<b>{R('dsdna29_native_mg', 'pae_min_A_to_NA', '{:.1f}')} Å</b> ({M('dsdna29_native_mg', 'pae_min_A_to_NA', '{:.2f}')})", f"<b>{R('dsdna29_shuffled_mg', 'pae_min_A_to_NA', '{:.1f}')} Å</b> ({M('dsdna29_shuffled_mg', 'pae_min_A_to_NA', '{:.2f}')})"],
        ["PAE 중앙값 단백질→DNA", R("dsdna29_native", "pae_median_A_to_NA", "{:.1f}"), R("dsdna29_shuffled", "pae_median_A_to_NA", "{:.1f}"), R("dsdna29_native_mg", "pae_median_A_to_NA", "{:.1f}"), R("dsdna29_shuffled_mg", "pae_median_A_to_NA", "{:.1f}")],
        ["PAE 최소 DNA→단백질", R("dsdna29_native", "pae_min_NA_to_A", "{:.1f}"), R("dsdna29_shuffled", "pae_min_NA_to_A", "{:.1f}"), R("dsdna29_native_mg", "pae_min_NA_to_A", "{:.1f}"), R("dsdna29_shuffled_mg", "pae_min_NA_to_A", "{:.1f}")],
        ["단백질 pLDDT all-atom (Cα)", f"{R('dsdna29_native', 'plddt_A_all', '{:.1f}')} ({R('dsdna29_native', 'plddt_A_CA', '{:.1f}')})", f"{R('dsdna29_shuffled', 'plddt_A_all', '{:.1f}')} ({R('dsdna29_shuffled', 'plddt_A_CA', '{:.1f}')})",
         f"{R('dsdna29_native_mg', 'plddt_A_all', '{:.1f}')} ({R('dsdna29_native_mg', 'plddt_A_CA', '{:.1f}')})", f"{R('dsdna29_shuffled_mg', 'plddt_A_all', '{:.1f}')} ({R('dsdna29_shuffled_mg', 'plddt_A_CA', '{:.1f}')})"],
        ["DNA pLDDT", R("dsdna29_native", "plddt_NA", "{:.1f}"), R("dsdna29_shuffled", "plddt_NA", "{:.1f}"), R("dsdna29_native_mg", "plddt_NA", "{:.1f}"), R("dsdna29_shuffled_mg", "plddt_NA", "{:.1f}")],
        ["Mg<super>2+</super> pLDDT", "—", "—", R("dsdna29_native_mg", "plddt_MG", "{:.1f}"), R("dsdna29_shuffled_mg", "plddt_MG", "{:.1f}")],
        ["접촉 &lt;4 Å", R("dsdna29_native", "contacts_lt4", "{:.0f}"), R("dsdna29_shuffled", "contacts_lt4", "{:.0f}"), R("dsdna29_native_mg", "contacts_lt4", "{:.0f}"), R("dsdna29_shuffled_mg", "contacts_lt4", "{:.0f}")],
        ["접촉 &lt;2 Å", R("dsdna29_native", "contacts_lt2", "{:.0f}"), R("dsdna29_shuffled", "contacts_lt2", "{:.0f}"), R("dsdna29_native_mg", "contacts_lt2", "{:.0f}"), R("dsdna29_shuffled_mg", "contacts_lt2", "{:.0f}")],
        ["최소 원자 거리 (Å)", f"<b>{R('dsdna29_native', 'min_atom_dist')}</b>", R("dsdna29_shuffled", "min_atom_dist"), R("dsdna29_native_mg", "min_atom_dist"), R("dsdna29_shuffled_mg", "min_atom_dist")],
        ["염기 전용 접촉 &lt;4 Å", R("dsdna29_native", "base_contacts_lt4", "{:.0f}"), R("dsdna29_shuffled", "base_contacts_lt4", "{:.0f}"), R("dsdna29_native_mg", "base_contacts_lt4", "{:.0f}"), R("dsdna29_shuffled_mg", "base_contacts_lt4", "{:.0f}")],
        ["촉매 삼원체 → DNA 최소 (Å)", R("dsdna29_native", "catalytic_triad_min_DNA"), R("dsdna29_shuffled", "catalytic_triad_min_DNA"), R("dsdna29_native_mg", "catalytic_triad_min_DNA"), R("dsdna29_shuffled_mg", "catalytic_triad_min_DNA")],
        ["촉매 삼원체 → 36/37 경계 P (Å)", R("dsdna29_native", "junction_cat_triad_distance"), R("dsdna29_shuffled", "junction_cat_triad_distance"), R("dsdna29_native_mg", "junction_cat_triad_distance"), R("dsdna29_shuffled_mg", "junction_cat_triad_distance")],
    ]
    st.append(table_block(8, "2×2 팩토리얼 dsDNA 4조건 요약(각 5모델 범위; 평균은 ipTM·PAE·chain-pair ipTM에 병기). 조건당 단일 seed: 모든 범위·5/5 계수는 탐색적 기술통계",
                          make_table(t_2x2, [128, 93, 93, 95, 94], font_size=6.0, leading=8.1)))
    st.append(P(
        "<b>탐색적 기술 분리만(5 vs 5 단일 seed 의사반복; 조건당 실질 n = 1; 추론적 p값 없음).</b>\n"
        "• <b>Mg<super>2+</super> 없음: 인터페이스 예측 신뢰도 지표에서는 S가 모든 교차쌍에서 N을 앞선다</b> — ipTM 25/25(0.64–0.70 vs 0.31–0.38), pTM 25/25, ranking_score 25/25, chain-pair ipTM 단백질–DNA 25/25(평균 0.631 vs 0.296), "
        "PAE 단백질→DNA·DNA→단백질 25/25(2.3–2.5 vs 7.8–8.7 Å; 중앙값 5.8–6.7 vs 18.7–20.4 Å), 단백질 pLDDT 25/25, DNA pLDDT 25/25, 촉매 삼원체→DNA 최소 25/25. "
        "<b>‘모든 지표’는 아니다</b>: 염기 전용 접촉 &lt;4 Å 21/25(평균 85.2 vs 62.0), 총 접촉 &lt;4 Å 13/25(1 동점; 평균 163.4 vs 154.6), 접촉 &lt;2 Å 9/25(5 동점), 최소 원자 거리 19/25(S 1.62 vs N 1.15 Å; 셔플이 더 가까운 경우가 더 많음).\n"
        "• <b>Mg<super>2+</super> 있음: S+Mg가 N+Mg보다 높음</b> — ipTM·pTM·ranking_score·chain-pair ipTM 단백질–DNA·PAE 양방향·DNA pLDDT 모두 25/25, 단백질 pLDDT 22/25(Cα 23/25), 촉매 삼원체→DNA 최소 18/25. "
        "<b>정상+Mg<super>2+</super>는 염기 전용 접촉 &lt;4 Å 25/25(평균 120.2 vs 102.6)와 최소 원자 거리 25/25(평균 2.03 vs 1.51 Å; 즉 더 적은 근접 겹침)에서 앞선다</b>; 총 접촉 &lt;4 Å는 혼재 15/25(1 동점; 평균 219.6 vs 221.6).\n"
        "• <b>Mg<super>2+</super> 효과(상태 비교):</b> 정상 0.31–0.38 → 0.50–0.60(탐색적 기술 분리 5/5; 평균 ipTM +0.200; PAE 8.38 → 4.22 Å; DNA pLDDT 52.3 → 81.9; 접촉 &lt;4 Å 154.6 → 219.6); "
        "셔플 0.64–0.70 → 0.74–0.77(탐색적 기술 분리 5/5; 평균 ipTM +0.102; PAE 2.36 → 1.74 Å; DNA pLDDT 73.8 → 88.2). "
        "2×2 상호작용(차이의 차이)은 <b>ipTM +0.098</b>(Mg<super>2+</super>가 약한 정상 계의 예측 신뢰도를 더 올림)이지만, 순서 <b>S+Mg &gt; S &gt; N+Mg &gt; N</b>이 ipTM과 PAE에서 유지된다.\n"
        "• <b>조성 동일 셔플 대조가 결정적이다.</b> 셔플 29-mer는 정상 29-mer와 길이·염기 조성이 같다. shuffled+Mg의 높아 보이는 수치(ipTM 0.74–0.77, PAE 1.7–1.8 Å)를 "
        "«표적 인식»으로 순진하게 읽으면 <b>고신뢰 착시</b>가 된다 — 인터페이스 예측 신뢰도는 표적 인식이 아니다.\n"
        "• <b>모든 5/5·25/25 계수는 탐색적 기술통계다.</b> 조건당 5모델은 한 seed를 공유하는 diffusion sample이며 교환가능한 독립 반복이 아니다 — <b>순열 p값(예: 1/252)을 붙이지 않는다</b>.\n"
        "• <b>7조건 ipTM 순서(평균):</b> 셔플+Mg 0.762 (0.74–0.77) &gt; 셔플 0.660 (0.64–0.70) &gt; 정상+Mg 0.540 (0.50–0.60) &gt; 정상 0.340 (0.31–0.38) &gt; "
        "2OSTref 0.196 (0.13–0.26) ≈ pre-tRNA536 0.188 (0.10–0.27) &gt; tRNA73 0.114 (0.09–0.15). "
        "상위 4개 DNA 조건과 하위 3조건 사이는 모든 쌍에서 범위가 비겹침(예: 정상 0.31–0.38 vs 2OSTref 0.13–0.26; 정상 vs pre-tRNA536 0.10–0.27) — 탐색적 기술통계이며 RNA 대 dsDNA 비교는 비등가다.", "body"))
    st.append(figure_block(1, "fig1_factorial_iptm_pae.png",
                           "AF3 #202 — 7조건 × 5모델(35모델): tRNA73·pre-tRNA536(RNA) vs 29 bp dsDNA ± Mg<super>2+</super>, 정상 vs 조성 동일 셔플 + 2OST 참조 DNA. "
                           "(A) 전체 ipTM(점 = 모델, 굵은 선 = 평균, 범위 표기), (B) PAE 최소 단백질→핵산, (C) PAE 최소 핵산→단백질, "
                           "(D) 2×2 팩토리얼 상호작용(dsDNA29 4조건): ipTM은 두 Mg 상태 모두에서 셔플이 25/25 교차쌍으로 높고(탐색적) Mg<super>2+</super>는 정상을 +0.200, 셔플을 +0.102 올린다; 모든 지표에서 균일하지 않다(+Mg<super>2+</super>에서 염기 접촉 &lt;4 Å·최소 원자 거리는 정상 25/25 우세 — 3.5절). "
                           "조건당 한 seed(의사반복; 탐색적 기술통계만). 출처: data/verified_numbers.json.", width=CONTENT_W))

    st.extend(h2("3.6 Mg<super>2+</super> 배위 기하와 DNA 레지스터 (그림 2)"))
    t_mg = [
        ["Mg<super>2+</super> 거리 (Å), 각 5모델", "<b>N+Mg</b> (202010)", "<b>S+Mg</b> (202011)", "2OST Ca<super>2+</super> 참조(체인 A)"],
        ["Mg–D22 OD2", f"<b>{R('dsdna29_native_mg', 'mg_D22')}</b>", f"<b>{R('dsdna29_shuffled_mg', 'mg_D22')}</b>", "D36 OD2–Ca 2.27"],
        ["Mg–Q35 OE1/NE2", f"<b>{R('dsdna29_native_mg', 'mg_Q35')}</b>", f"<b>{R('dsdna29_shuffled_mg', 'mg_Q35')}</b>", "Q49 OE1–Ca 2.26"],
        ["Mg–V36 주사슬 O", R("dsdna29_native_mg", "mg_V36_O"), R("dsdna29_shuffled_mg", "mg_V36_O"), "V50 O–Ca 2.27"],
        ["Mg–K37 (최근접 원자)", R("dsdna29_native_mg", "mg_K37"), R("dsdna29_shuffled_mg", "mg_K37"), "K51 NZ–P 6.65 (K51은 Ca 리간드 아님)"],
        ["Mg–D17", R("dsdna29_native_mg", "mg_D17"), R("dsdna29_shuffled_mg", "mg_D17"), "D31 (Ca 리간드 아님)"],
        ["Mg–D26", R("dsdna29_native_mg", "mg_D26"), R("dsdna29_shuffled_mg", "mg_D26"), "D40 (Ca 리간드 아님)"],
        ["<b>Mg–최근접 DNA 인산</b>", f"<b>{R('dsdna29_native_mg', 'mg_DNA_phosphate')}</b>", f"<b>{R('dsdna29_shuffled_mg', 'mg_DNA_phosphate')}</b>", "Ca–Y18 OP1 2.40; D36 OD1–OP1 2.90; Q49 OE1–OP1 3.23"],
        ["Mg–최근접 DNA 염기", R("dsdna29_native_mg", "mg_DNA_base"), R("dsdna29_shuffled_mg", "mg_DNA_base"), "—"],
        ["<b>Mg–36/37 경계 인산</b>", f"<b>{R('dsdna29_native_mg', 'mg_to_junction_phosphate')}</b>", f"<b>{R('dsdna29_shuffled_mg', 'mg_to_junction_phosphate')}</b>", "Ca가 17/18 인산에 배위(2.40)"],
        ["브리지(Mg–단백질 ≤2.6 Å, Mg–인산 ≤3.8 Å)", f"<b>{RGM['dsdna29_native_mg']['bridge_count']}/5</b>", f"<b>{RGM['dsdna29_shuffled_mg']['bridge_count']}/5</b>", "—"],
        ["묶인 인산(5/5 동일)", "<b>D16 OP1/OP2</b> — 위 14 (14/15 단계, tRNA <b>33/34</b>)", "<b>D8 OP1</b> — 위 22 (22/23 단계, tRNA <b>41/42</b>)", "Y18 OP1 — 경계 17/18, tRNA 36/37"],
        ["촉매 접촉: D22 OD1 / Q35–DNA OP", "D22 2.69–3.08; Q35 2.90–3.15", "D22 2.83–3.12; Q35 2.89–3.21", "D36 OD1–OP1 2.90; Q49 OE1–OP1 3.23"],
    ]
    st.append(table_block(9, "Mg<super>2+</super> 배위 기하 — N+Mg(정상) vs S+Mg(셔플) vs 2OST 참조",
                          make_table(t_mg, [132, 112, 112, 147], font_size=6.2, leading=8.2)))
    st.append(P(
        "<b>국소 기하는 재현되지만, 절단면은 아니다.</b> Mg<super>2+</super>의 1차 배위 껍질은 두 Mg<super>2+</super> 조건에서 거의 같다: "
        "D22 OD2와 Q35(및 V36 주사슬 카보닐 O — 2OST V50 O에 대응)가 Mg<super>2+</super>를 2.1–2.5 Å에서 배위하고, Mg<super>2+</super>는 DNA 인산 위 3.0–3.6 Å에 놓인다; "
        "일반 염기 대응 K37은 4.5–4.7 Å로 떨어져 있다. 브리지 정의(단백질 쪽 ≤2.6 Å, DNA 인산 쪽 ≤3.8 Å)에서 <b>10/10 Mg<super>2+</super> 모델이 기준을 충족한다(국소 기하만).</b> "
        "다만 인산 쪽 임계치는 견고하지 않다: <b>≤3.8 Å 10/10, ≤3.5 Å 9/10, ≤3.2 Å 6/10, ≤3.0 Å 1/10</b>(v1.2.0 민감도 분석)이므로 촉매 배위를 확립하지 못한다. "
        "배위된 인산은 모델링된 절단면(36/37 = 5′-인산 방향에서 위 18 P 또는 아래 13 P; v1.2.0에서 아래 좌표를 12 P→13 P로 정정, 10/10 Mg 모델에서 더 가까운 경계 인산은 위 18 P)이 아니다: 정상+Mg 5/5는 D16 인산(위 14/15 단계 = tRNA 33/34, 안티코돈 바로 5′), "
        "셔플+Mg 5/5는 D8 인산(위 22/23 단계 = tRNA 41/42)이다. Mg<super>2+</super>는 36/37 경계 인산에서 14.3–14.8 Å(정상+Mg), 19.4–19.8 Å(셔플+Mg) 떨어져 있다. "
        "Mg<super>2+</super> 없이도 촉매 삼원체는 정상에서 같은 레지스터(C16/C17; 위 14), 셔플에서 다른 레지스터(C8/C9; 위 22)에 앉아, "
        "36/37 경계 인산까지 각각 12.7–13.8 Å vs 15.8–16.2 Å(평균 13.08 vs 15.94 Å; Mg 조건 13.29 vs 14.84 Å)이다. "
        "따라서 포켓은 절단면이 아니라 <b>어떤</b> 인산에 앉으며, 서열이 뒤섞이면 <b>8 bp</b> 이동한다. 절단 위치와 촉매 기전은 AF3 단독으로는 <b>근거 부족</b>이다.", "body"))
    st.append(figure_block(2, "fig2_mg_coordination.png",
                           "AF3 #202 — Mg<super>2+</super> 배위 기하(10모델, 정상 vs 셔플 29 bp dsDNA + Mg<super>2+</super>; 7조건 35모델 세트의 부분). "
                           "(A) Mg<super>2+</super> 1차 껍질: D22/Q35/V36 O 직접, K37은 4.5–4.7 Å 이탈(점선 = 2OST Ca<super>2+</super>–리간드 2.26–2.27 Å), "
                           "(B) Mg<super>2+</super>–최근접 DNA 인산(정상+Mg는 D16 OP1/OP2·위 14·tRNA 33; 셔플+Mg는 D8 OP1·위 22·tRNA 41), "
                           "(C) 브리지 산점도(단백질 ≤2.6 Å·인산 ≤3.8 Å 영역에 10/10 모델; 별 = 2OST Ca<super>2+</super> 자리), "
                           "(D) 29-bp 듀플렉스 레지스터 — 촉매 포켓에 가장 가까운 DNA 인산(정상 위 14/15 vs 셔플 위 22/23)과 2OST 절단면(17/18, tRNA 36/37). 인산 쪽 임계 민감도(단백질 ≤2.6 Å 고정): ≤3.8 Å 10/10, ≤3.5 Å 9/10, ≤3.2 Å 6/10, ≤3.0 Å 1/10. 출처: data/verified_numbers.json.", width=CONTENT_W))

    st.extend(h2("3.7 <code>has_clash = 0.0</code>(전역 플래그) vs 전역 충돌 임계치 이하의 국소 중원자 겹침 (그림 3)"))
    t_cl = [
        ["조건", "has_clash = 0", "최소 거리 &lt;2.0 Å 모델", "겹침 &lt;2 Å 쌍(합)", "최소 거리 범위 (Å)", "2 Å 미만 쌍 범위"],
        ["T tRNA73 (RNA)", "5/5", "5/5", "38", "0.59–1.71", "5–11"],
        ["P pre-tRNA536 (RNA)", "5/5", "5/5", "34", "0.74–1.67", "2–15"],
        ["N dsDNA29 정상", "5/5", "5/5", "11", "0.61–1.61", "1–4"],
        ["S dsDNA29 셔플", "5/5", "4/5", "10", "1.07–2.30", "0–3"],
        ["N+Mg 정상+Mg<super>2+</super>", "5/5", "2/5", "3", "1.91–2.16", "0–2"],
        ["S+Mg 셔플+Mg<super>2+</super>", "5/5", "5/5", "11", "1.34–1.60", "1–4"],
        ["R 2OSTref dsDNA", "5/5", "3/5", "10", "0.77–52.56", "0–5 (m3–m4 0쌍·40.4–52.6 Å 이탈)"],
        ["<b>합계 (35모델)</b>", "<b>35/35</b>", "<b>29/35</b>", "<b>117</b>", "<b>0.59–52.56</b>", "19/35 모델 &lt;1.5 Å (39쌍)"],
    ]
    st.append(table_block(10, "<code>has_clash</code> 전역 플래그와 재계산 국소 중원자 겹침(단백질–핵산) — 35모델 전수",
                          make_table(t_cl, [92, 55, 76, 68, 86, 126], font_size=6.3, leading=8.5)))
    st.append(P(
        "• AF3 <code>summary_confidences.has_clash</code>는 <b>35/35 모델 0.0</b>(<code>fraction_disordered</code>도 0.0)이다. "
        "<b>공개 AF3 코드[12]에서 <code>has_clash</code>는 전역(체인별) 충돌 플래그다: 고분자(단백질/RNA/DNA) 원자로 필터한 뒤 1.1 Å 이내 고분자 원자쌍(같은 체인 인접 잔기 제외)을 충돌로 보고, 한 체인의 충돌 원자가 100개 초과이거나 체인 원자의 50% 초과일 때만 표시된다.</b> "
        "아래 국소 겹침은 이 전역 임계치보다 훨씬 작으므로 35/35 모델의 <code>has_clash = 0.0</code>과 29/35 모델의 2.0 Å 미만 국소 겹침은 서로 양립한다 — <b>전역 충돌 임계치 이하의 국소 중첩</b>이다.\n"
        "• mmCIF 중원자 좌표로 재계산하면 <b>29/35 모델에 2.0 Å 미만 원자쌍</b>(총 117쌍), <b>19/35 모델에 1.5 Å 미만 쌍</b>(39쌍), 전체 최소 <b>0.59 Å</b>이 있다. "
        "조건별로 tRNA73 5/5·38쌍(0.59–1.71 Å); <b>pre-tRNA536 5/5·34쌍(0.74–1.67 Å; m1 K37 NZ–B456 A OP1 0.92 Å, m3 Asn59 O–B446 A OP2 0.74 Å 등)</b>; "
        "정상 5/5·11쌍(0.61–1.61 Å; Arg44 NH1/CZ/NE–위 B6 DT OP2가 주도); 셔플 4/5·10쌍(1.07–2.30 Å); 정상+Mg 2/5·3쌍(1.91–2.16 Å); 셔플+Mg 5/5·11쌍(1.34–1.60 Å); "
        "<b>2OSTref 3/5·10쌍</b>(m0–m2: 0.77–1.21 Å, Arg44 NH1/CZ/NH2–위 B6 DC OP2/P; <b>m3–m4: 0쌍, 최소 52.56·40.37 Å로 완전 이탈</b>).\n"
        "• 겹침 다발 잔기(117쌍 전체): <b>Arg44 (30)</b>, Arg53 (8), Arg66 (8), Asn59 (8), Gln106 (7), Arg57 (7), Arg43 (6), Ala93 (5), Gly92 (4), Arg107 (3), Glu94 (3). "
        "117쌍 중 81쌍이 인산 O/P, 15쌍이 당(프라임 원자 O2′/O3′), 21쌍이 염기 원자(티민 C7 메틸 9쌍 포함 — v1.2.0에서 당→염기로 재분류)와 관련된다.\n"
        "• 따라서 <code>has_clash</code> 플래그는 이 국소 겹침을 포착하지 못한다; 정적 AF3 인터페이스를 «겹침 없음»으로 문자 그대로 읽지 않도록 명시한다.", "body"))
    st.append(figure_block(3, "fig3_clash_mismatch.png",
                           "AF3 #202 — 35모델 모두 <code>has_clash = 0.0</code>(전역 플래그) vs 전역 임계치 이하의 재계산 국소 중원자 겹침(&lt;2.0 Å). "
                           "(A) 모델별 최소 단백질–핵산 거리(로그; × = &lt;2.0 Å, ○ = ≥2.0 Å; 29/35 &lt;2.0 Å, 19/35 &lt;1.5 Å; 2OSTref m3–m4는 40.4–52.6 Å 이탈), "
                           "(B) 모델별 2.0 Å 미만 원자쌍 수(어두운 = &lt;1.5 Å, 밝은 = 1.5–2.0 Å; 합 117), "
                           "(C) 조건별 has_clash=0 모델 수 vs 최소 거리 &lt;2.0 Å 모델 수와 총 쌍 수, "
                           "(D) 겹침 다발 단백질 잔기(상위 11). 출처: data/verified_numbers.json.", width=CONTENT_W))

    st.extend(h2("3.8 잔기별 pLDDT·접촉 프로파일 (그림 4)"))
    st.append(P(
        "• 단백질 pLDDT는 RNA 두 작업에서 낮다: tRNA73 평균 61.5–64.5(Cα 65.7–68.8), pre-tRNA536 68.1–70.4(Cα 72.7–75.2). DNA 작업은 더 높다"
        "(정상 83.7–84.4; 셔플 88.5–89.2; 정상+Mg 90.6–91.7; 셔플+Mg 91.3–92.2; 2OSTref 75.9–78.2 — 중간).\n"
        "• 접촉 발자국(그림 4B–C)은 DNA 작업에서 17–22, 35–67, 92–108 구간이 지배적이고, 촉매 부위 D22/Q35/K37 주변이 DNA 20모델 모두에서 인산에 접촉한다. "
        "2OSTref는 m0–m2만 접촉(121–152쌍)하고 m3–m4는 접촉 0이다. RNA 작업의 접촉은 더 넓지만 무신뢰다"
        "(tRNA73 합집합 40–108, 5/5 모델에서 염기 접촉 10–42쌍; pre-tRNA536의 RNA pLDDT는 22.7–23.8로 잔기 수준 신뢰도가 없다).\n"
        "• 촉매/산성 잔기 거리(그림 4D): D22/Q35/K37은 2×2 DNA 20모델 모두에서 DNA에서 2.69–4.30 Å(전부 인산 접촉)이고 D26은 17.5–19.1 Å로 멀다. "
        "tRNA73에서 촉매 삼원체는 RNA에서 4.73–11.92 Å(평균 8.62 Å), pre-tRNA536에서는 0.92–3.36 Å(평균 2.38 Å; m1 K37 NZ–B456 A OP1 0.92 Å)이지만 "
        "RNA 기질 예측 신뢰도 부족(pLDDT 23)과 인터페이스(ipTM ≤0.27, PAE 중앙값 31 Å)가 신뢰 불가라 상호작용 증거가 아니다. "
        "2OSTref에서는 m0–m2만 3.17–4.15 Å(K37 최근접)이고 m3–m4는 74.82·59.39 Å로 완전 이탈이다.\n"
        "• 그림 4C 접촉 빈도 히트맵은 이제 <b>반올림 전</b> 잔기별 최소 거리에 4 Å 임계치를 적용한다(v1.2.0 수정): 셔플 조건 res108 빈도 0.40→0.60(&lt;4 Å), res98의 &lt;2 Å 빈도 0.00→0.20.", "body"))
    st.append(figure_block(4, "fig4_residue_plddt_contacts.png",
                           "AF3 #202 — YP_009788421.1의 잔기별 pLDDT와 핵산 접촉(7조건 35모델). "
                           "(A) 단백질 pLDDT 프로파일(평균, 최소–최대 띠; 점선 = 촉매 D22/Q35/K37·보조 D17/D26), "
                           "(B) 잔기별 핵산까지 최소 거리(5모델 평균, 로그; 점선 4 Å), "
                           "(C) 접촉 빈도 히트맵(7조건 × 125잔기; 5모델 중 &lt;4 Å 접촉 비율), "
                           "(D) 촉매·보조 잔기의 핵산까지 최소 거리(로그). 출처: data/verified_numbers.json (residue_profiles, models).", width=CONTENT_W))

    # ================= Ⅳ. 논의 =================
    st.extend(h1("Ⅳ", "논의 — AF3가 신뢰도 있게 예측하는 것과 그렇지 않은 것"))
    st.append(P(
        "<b>1. RNA 기질(tRNA73·pre-tRNA536): 신뢰할 상호작용 예측 없음; 비등가 비교.</b> 125-aa 뉴클레아제는 성숙 73-nt tRNA와 신뢰할 만한 인터페이스를 만들지 않는다"
        "(ipTM 0.09–0.15; PAE 19.2–20.9 Å; 단백질 pLDDT 61.5–64.5). 인트론 포함 536-nt pre-tRNA도 신뢰도 값은 같다: ipTM 0.10–0.27, pTM 0.23–0.25, "
        "PAE 최소 16.8–26.8 Å·중앙값 31.1–31.6 Å, <b>RNA pLDDT 22.7–23.8</b> — 기질 자체의 예측 신뢰도가 매우 낮다. 536-nt RNA 접힘 자체가 신뢰성 있게 예측되지 않았으므로 "
        "촉매 삼원체 근접(0.92–3.36 Å, m1 K37 NZ–B456 A OP1 0.92 Å)과 기하 접촉(179–311쌍, 2 Å 미만 2–15쌍)은 상호작용 증거가 될 수 없다. "
        "또한 tRNA73(73 nt)·pre-tRNA536(536 nt)과 29-bp dsDNA는 길이·구조 복잡성·예측 난도가 크게 달라 <b>신뢰도 지표를 직접 등가 비교할 수 없다</b>. "
        "따라서 RNA 작업을 RNA 기질 배제의 증거로 읽지 않는다: <b>RNA 기질 배제 — 근거 부족</b>.", "body"))
    st.append(P(
        "<b>2. dsDNA 도킹: 더 높은 인터페이스 예측 신뢰도와 2OST형 금속–인산 국소 기하.</b> DNA 20모델 전부가 촉매 삼원체를 DNA 인산 위(2.69–4.30 Å)에 놓고, "
        "Mg<super>2+</super> 1개를 더하면 두 서열 배경 모두에서 예측 신뢰도가 상승하며 브리지 기준(단백질 쪽 ≤2.6 Å, DNA 인산 쪽 ≤3.8 Å)이 5/5 + 5/5 모델에서 충족된다: Mg<super>2+</super>는 D22 OD2·Q35 OE1/NE2·"
        "V36 O에서 2.1–2.5 Å 이내(2OST Ca<super>2+</super>–D36/Q49/V50: 2.26–2.27 Å)이고 DNA 인산에서 2.96–3.56 Å 이내이다(2OST Ca<super>2+</super>–Y18 OP1: 2.40 Å). "
        "인산 쪽 임계치는 견고하지 않다(≤3.5 Å 9/10, ≤3.2 Å 6/10, ≤3.0 Å 1/10). 이는 국소 기하만이며 촉매 배위를 확립하지 못하고, DNA 기질의 정체·절단 위치·촉매 기전은 <b>근거 부족</b>이다.", "body"))
    st.append(P(
        "<b>3. AF3는 인터페이스 예측 신뢰도 지표에서 제안된 29-bp 서열 특이성을 재현하지 못했다(모든 지표에서 균일하지는 않음).</b> 조성 동일 셔플 29-mer는 Mg<super>2+</super> 없이 25/25 교차쌍에서 "
        "(ipTM 0.64–0.70 vs 0.31–0.38; PAE 2.3–2.5 vs 7.8–8.7 Å), Mg<super>2+</super>와 함께도 25/25 교차쌍에서(0.74–0.77 vs 0.50–0.60; "
        "PAE 1.7–1.8 vs 3.6–4.6 Å) 정상 tRNA 유전자 29-mer보다 높은 ipTM·chain-pair ipTM, 더 낮은 PAE를 보였다(단일 seed 표본의 탐색적 기술 분리). "
        "다만 모든 지표에서 균일하지는 않다: +Mg<super>2+</super>에서 정상 29-mer는 염기 전용 접촉 &lt;4 Å 25/25(평균 120.2 vs 102.6)와 최소 원자 거리 25/25(2.03 vs 1.51 Å)에서 앞서고, 총 접촉 &lt;4 Å은 혼재(무 Mg 13/25, +Mg 15/25, 각 1 동점)이다. "
        "도킹 레지스터는 정상의 위 14/15 인산(tRNA 33/34)에서 셔플의 위 22/23 인산(tRNA 41/42)으로 이동한다. "
        "이는 <b>예측기 출력에 대한 감사 결론 — AF3가 제안된 서열 특이성을 재현하지 못했다 — 이며, 효소가 생화학적으로 서열 특이성이 없다는 발견이 아니다</b>. "
        "<b>이종 2OST 참조 DNA 비교군</b>(결정 27 bp+2-nt 돌출·GC 62.1%; 입력 Y 가닥 blunt 29 bp·GC 41.4%)은 신뢰할 만한 도킹을 보이지 않는다: ipTM 0.13–0.26, PAE 11.4–29.8 Å, DNA pLDDT 39.9–47.2로 "
        "m3–m4 완전 이탈(40.4–52.6 Å), m0–m2도 Arg44–DC6 OP2 0.77–1.21 Å 국소 중첩뿐이다. "
        "7조건 ipTM 순서: <b>셔플+Mg &gt; 셔플 &gt; 정상+Mg &gt; 정상 &gt; 2OSTref ≈ pre-tRNA536 &gt; tRNA73</b>.", "body"))
    st.append(P(
        "<b>4. 모델링된 절단면은 금속 자리가 아니다.</b> 2OST에서 Ca<super>2+</super>는 17/18 단계의 Y18 OP1 인산(tRNA 36/37)에 배위된다. "
        "AF3 정상+Mg 모델에서 Mg<super>2+</super>는 그 경계 인산(정정된 위 18 P / 아래 13 P 정의에서 10/10 Mg 모델 모두 더 가까운 경계 인산은 위 18 P)에서 14.3–14.8 Å, 촉매 삼원체는 12.7–13.8 Å 떨어져 있고, 금속은 tRNA 33/34 인산에 있다. "
        "따라서 AF3 단독으로는 절단면 36/37 인산에서의 정확한 활성부위 레지스터를 확립하지 못한다; <b>절단 위치와 촉매 기전 — 근거 부족</b>.", "body"))
    st.append(P(
        "<b>5. «<code>has_clash = 0.0</code>»은 전역 충돌 플래그이지 겹침 없음 증명서가 아니다.</b> 29/35 모델에 2.0 Å 미만 중원자쌍(19/35 &lt;1.5 Å; 117쌍; 최소 0.59 Å)이 있고, "
        "대부분 Arg44/Arg53/Arg66/Asn59/Gln106/Arg57 곁사슬이 인산·당 원자와 부딪힌다. 2OSTref m0–m2도 Arg44가 DC6 OP2에 0.77–1.21 Å로 국소 중첩한다. "
        "이들은 <b>전역 충돌 임계치 이하의 국소 중첩</b>이므로 플래그 값과 양립한다(공개 AF3 구현에서 충돌은 고분자 원자쌍 1.1 Å 이내이고, 한 체인의 충돌 원자 &gt;100개 또는 체인 원자 &gt;50%일 때만 플래그)[12]. 이 정적 모델의 해석에는 이 주의가 따라야 한다.", "body"))
    st.append(P(
        "<b>6. 주장을 진전시킬 것:</b> pre-tRNA536 RNA 접힘을 신뢰할 수 있는 입력(예: 삽입물 일부 절단 또는 더 짧은 stem-loop 기질), 안티코돈 치환 RNA/DNA 대조, "
        "I-Ssp6803I보다 짧은 N-말단 α1(대응 없음)을 포함한 모델링; 그리고 결정적으로 DNA 결합·Mg<super>2+</super> 의존성·절단 자리·tRNA 스플라이싱의 생화학 검정. "
        "AF3는 인터페이스 예측 신뢰도를 주며(측정된 결합 세기 아님), 절단 화학도 주지 않는다. "
        "<b>계획된 후속 작업(PENDING, NOT YET RUN):</b> N+Mg와 S+Mg의 교차-seed 바꿔치기(두 Mg<super>2+</super> 조건을 seed 202010 ↔ 202011로 맞바꿔 재실행)로 Mg<super>2+</super> 상태 차이의 seed 의존성을 시험; v1.2.0 시점에 미제출·미실행.", "body"))

    # ================= Ⅴ. 한계 =================
    st.extend(h1("Ⅴ", "한계와 정직한 범위"))
    st.append(P(
        "1. <b>습식 실험·화학 없음.</b> AF3 점수(ipTM/pTM/PAE/pLDDT)는 인터페이스 예측 신뢰도 추정이지 측정된 결합 세기가 아니다; 절단·스플라이싱·결합 검정은 하지 않았다.\n"
        "2. <b>조건당 단일 seed — 5모델은 한 seed</b>(202001, 202004, 202006, 202007, 202008, 202010, 202011)를 공유하는 diffusion sample, 즉 의사반복(<b>조건당 실질 n = 1</b>)이며 <b>조건 효과와 seed 효과를 분리할 수 없다</b>. 모든 5/5·25/25·35/35 계수와 범위 분리는 <b>탐색적 기술통계일 뿐</b>이며 순열 p값을 붙이지 않는다(정확 확률 1/252는 교환가능한 독립 반복을 전제).\n"
        "3. <b>7조건만 시험</b>했다: RNA 2종(성숙 tRNA73, pre-tRNA536), dsDNA 29-bp 4조건(정상·조성 동일 셔플 × Mg<super>2+</super> 유무), 2OST 참조 dsDNA 1종. "
        "안티코돈 치환 RNA/DNA, 단량체, 다른 seed는 Phase 1에서 준비만 했고 이 35모델 패키지에는 포함되지 않는다.\n"
        "4. <b>pre-tRNA536은 기질 예측 신뢰도가 매우 낮다</b>(RNA pLDDT 22.7–23.8, PAE 중앙값 31.1–31.6 Å). 이 작업은 «상호작용 없음»과 «RNA 접힘 실패»를 구분하지 못하므로 RNA 기질 배제의 증거로 쓰지 않는다. "
        "<b>RNA 기질(tRNA73 73 nt; pre-tRNA536 536 nt)과 29-bp dsDNA는 길이·구조 복잡성·예측 난도가 달라 비교는 비등가다.</b>\n"
        "5. <b>29-bp 구성물은 blunt 29-mer</b>다: native/shuffled는 tRNA 유전자 20–48 창(둘 다 A6 C6 G6 T11, GC 41.4%)에서, 2OSTref는 2OST 결정 DNA(2-nt 돌출 말단의 27-bp 듀플렉스, GC 62.1%)를 Y 가닥의 blunt 29-bp 듀플렉스(GC 41.4%)로 단순화했다. 2OSTref는 이종 DNA 비교군이며 결정구조 양성 대조가 아니고, 비교는 국소 기하 비교이지 정확한 기질 모방이 아니다.\n"
        "6. <b>Phase 1의 tRNA·삽입물 경계는 재구성</b>이다(관련 파지·<code>NC_106557.1</code> 주석 기반; 난제 페이지가 공개한 좌표 아님). "
        "Phase 1 메타게놈 통계(417 삽입물, 83%/7%, 343/417, 31/303 등)는 원서열 비공개로 재현하지 못했다(<b>[미확인]</b>).\n"
        "7. <b>촉매 잔기 배정은 HMM 열 기반</b>(D22/Q35/K37 ↔ D36/Q49/K51; α1 D8/E11 부재)이며 구조·생화학 검정 전까지는 가설이다.\n"
        "8. <b>Mg<super>2+</super> 작업의 AF3 체인 재배치</b>(B = MG, C/D = DNA)는 출력 mmCIF와 토큰 수로 적발했고 모든 수치가 검증된 역할 지도를 사용한다. 구조 템플릿은 제공되지 않았다(<code>_ma_template</code> 0행; <code>templates/</code> 없음); <code>useStructureTemplate: false</code>는 추론 시 템플릿만 차단하며 MSA·학습 기억은 유지된다.\n"
        "9. <b><code>has_clash</code> 플래그는 29/35 모델의 2.0 Å 미만 국소 중원자 겹침(117쌍; 최소 0.59 Å)에도 0.0</b>이다; 공개 AF3 코드에서 충돌은 고분자 원자쌍 1.1 Å 이내(같은 체인 인접 잔기 제외)이고 한 체인의 충돌 원자 &gt;100개 또는 체인 원자 &gt;50%일 때만 플래그[12]이므로 이들은 <b>전역 충돌 임계치 이하의 국소 중첩</b>이며, 정적 좌표를 물리적으로 겹침 없는 모델로 읽을 수 없다.\n"
        "10. <b><code>ranking_score</code>는 공식 합성식</b> <code>0.8·ipTM + 0.2·pTM + 0.5·fraction_disordered − 100·has_clash</code>이며, 저장된 2자리 값으로 재계산하면 정확 6/35, 2자리 일치 28/35, 불일치 7/35(평균 |잔차| 0.003143, 최대 0.008 N+Mg m4)로 입력·출력 반올림과 양립한다. pTM이 가중치 0.2로 들어가므로 순서가 ipTM과 다를 수 있다 — 공식 산식상 예상되는 <b>순위–계면 지표 불일치</b>이며 알고리즘 결함이 아니다.\n"
        "11. <b>우선권 주장 아님.</b> «선행 감사 0팀»은 2026-12-28에 검색한 공개 인덱스(DataCite/Zenodo 피복 레코드, GitHub 저장소·이슈, Europe PMC, OpenAlex, Crossref, 리더보드 2곳, 웹)에 한정된다; "
        "Zenodo 자체 API는 HTTP 403이었고 X/Bluesky·GitHub 코드 검색(인증)은 하지 않았다.\n"
        "12. <b>로컬 AF3 원시 출력은 재배포하지 않는다</b>(AlphaFold Server Output Terms of Use); 파생 수치는 모두 <code>data/verified_numbers.json</code>에 있다(좌표·PAE 행렬·MSA 없음).\n"
        "13. <b>계획된 후속 작업 — PENDING, NOT YET RUN:</b> 두 Mg<super>2+</super> 조건(N+Mg·S+Mg)의 교차-seed 바꿔치기(seed 교환 재실행)로 seed 의존성을 점검; v1.2.0 시점에 미제출·미실행.", "body"))

    # ================= Ⅵ. 데이터 =================
    st.extend(h1("Ⅵ", "데이터·코드 가용성"))
    st.append(P(
        "• <b>단일 파생 수치 파일:</b> <code>data/verified_numbers.json</code> — 모델별 35행, 조건별 범위·평균, 2×2 팩토리얼 표, 10개 쌍별 비교, Mg<super>2+</super> 기하(모델별·요약), "
        "<code>has_clash</code> vs 겹침 분석, 잔기 프로파일, 체인 검증·재배치 기록, 입력 검사, Phase 1 스냅샷(<code>data/phase1/</code>). v1.2.0은 같은 원시 AF3 출력에서 이 파일을 재계산한다(작업 재실행 없음): 접촉 빈도는 반올림 전 거리 사용(셔플 res108 &lt;4 Å 0.40→0.60; res98 &lt;2 Å 0.00→0.20), 경계 인산 후보는 위 18 P·아래 13 P(보고 최솟값 불변), 새 블록으로 ranking_score 검사·셔플 대 정상 교차쌍 계수·Mg<super>2+</super> 브리지 임계 민감도·원자 분류(인산 81·당 15·염기 21)를 기록.\n"
        "• <b>스크립트:</b> <code>scripts/01_analyze_af3_35models.py</code>(재계산; <code>--af3-root</code>로 원시 AF3 출력 경로 지정), "
        "<code>scripts/02–05_make_fig*.py</code>(그림 1–4, 300 dpi PNG+PDF), <code>scripts/06_build_ko_pdf.py</code>(국문 PDF), <code>scripts/07_verify_package.py</code>(패키지 검증).\n"
        "• <b>입력:</b> <code>inputs/</code> — 제출한 AF3 작업 요청 JSON 7종, <code>CONJ202_sequences.fasta</code>, <code>README_inputs.md</code>.\n"
        "• <b>그림:</b> <code>figures/fig1_factorial_iptm_pae.{png,pdf}</code>, <code>fig2_mg_coordination.{png,pdf}</code>, <code>fig3_clash_mismatch.{png,pdf}</code>, <code>fig4_residue_plddt_contacts.{png,pdf}</code>.\n"
        "• <b>Phase 1 보고서:</b> <code>docs/phase1-audit-2026-12-28.md</code>; 기계판독: <code>data/phase1/verification_summary.json</code>, <code>inputs_validation.json</code>, <code>novelty_ledger.json</code>.\n"
        "• <b>약관:</b> <code>terms_of_use.md</code>(AlphaFold Server Output Terms of Use).\n"
        "• <b>무결성 매니페스트:</b> <code>results/sha256_manifest.txt</code>(v1.2.0 추적 파일 전체의 SHA-256).\n"
        "• <b>버전 · 상태:</b> v1.2.0 교정 개정(로컬 전용, 미push) · v1.1.0은 GitHub main(커밋 67e792f1…)에 반영 · v1.0.0 공개본은 GitHub Release v1.0.0(id 500355961)·Zenodo record 25705364 (Version DOI 10.5281/zenodo.25705364; Concept DOI 10.5281/zenodo.25705363).", "body"))

    # ================= Ⅶ. 참고문헌 =================
    st.extend(h1("Ⅶ", "참고문헌"))
    refs = [
        "[1] Anthropic — <i>Claude Conjectures — Conjecture #202: Some inserts in phage tRNA transcripts may be excised by a protein rather than a ribozyme</i>, Version 3, 17 Dec 2026, <code>conjectures.claude.com/genome-gazing/202</code> (status conjecture/Open; content_sha256 <code>16335696b592fbdb365ad7c9e4766ed5691da0277eb1d8e89615fc8d849ec7d8</code>).",
        "[2] Zhao, L., Bonocora, R.P., Shub, D.A. &amp; Stoddard, B.L. — <i>The restriction fold turns to the dark side: a bacterial homing endonuclease with a PD-(D/E)-XK motif</i>, EMBO J. 26(9), 2432–2442 (2007), doi:10.1038/sj.emboj.7601672, PMID 17410205 (PDB <code>2OST</code>).",
        "[3] Zhao, L., Pellenz, S. &amp; Stoddard, B.L. — <i>Activity and specificity of the bacterial PD-(D/E)XK homing endonuclease I-Ssp6803I</i>, J. Mol. Biol. 2009, doi:10.1016/j.jmb.2008.10.096, PMID 19038269.",
        "[4] Bonocora, R.P. &amp; Shub, D.A. — <i>A novel group I intron-encoded endonuclease specific for the anticodon region of tRNAfMet genes</i>, Mol. Microbiol. 39(5), 1299–1306 (2001), doi:10.1046/j.1365-2958.2001.02318.x (Crossref 검증).",
        "[5] Nakagawa, S. et al. — <i>Group I introns in tRNA genes of Patescibacteria</i>, mSystems (2026), doi:10.1128/msystems.01536-25.",
        "[6] Lorenz, R. et al. — <i>ViennaRNA Package 2.0</i> (RNAfold), Algorithms Mol. Biol. 6, 26 (2011), doi:10.1186/1748-7188-6-26.",
        "[7] Abramson, J. et al. — <i>Accurate structure prediction of biomolecular interactions with AlphaFold 3</i>, Nature 630, 493–500 (2024), doi:10.1038/s41586-024-07487-w.",
        "[8] NCBI RefSeq/GenBank <code>NC_047796.1</code> (<i>Enterococcus phage</i> EFP01, 155,053 bp), <code>YP_009788421.1</code>, <code>NC_106557.1</code> (tRNA-Asn(gtt) 주석, complement 48347..48419); UniProt <code>A0A288TXW0</code>, <code>Q57253</code>; InterPro <code>IPR021671</code>, <code>IPR011856</code>; Pfam <code>PF11645</code>; RCSB PDB <code>2OST</code>; AlphaFold DB <code>AF-Q57253-F1</code> (v6) — 2026-12-28 조회.",
        "[9] Gilboda (@gilboda1) — <i> Claude Conjecture #202 — phage tRNA 삽입물을 자르는 PD-(D/E)XK 뉴클레아제 · 1단계 정밀 해부 및 AF3 준비</i>, Phase 1 감사 보고서, 2026-12-28 12:11 KST (패키지 <code>docs/phase1-audit-2026-12-28.md</code>; 기계판독 <code>data/phase1/</code>).",
        "[10] Google DeepMind — <i>AlphaFold Server Output Terms of Use</i>, <code>alphafoldserver.com/output-terms</code> (패키지 <code>terms_of_use.md</code>).",
        "[11] Orlowski, J., Boniecki, M. &amp; Bujnicki, J.M. — <i>I-Ssp6803I: the first homing endonuclease from the PD-(D/E)XK superfamily exhibits an unusual mode of DNA recognition</i>, Bioinformatics 23(5), 527–530 (2007), doi:10.1093/bioinformatics/btm007 (이 DOI는 RNAfold가 아니라 이 I-Ssp6803I 논문의 것; v1.2.0에서 v1.1.0의 오인용 정정).",
        "[12] Google DeepMind — <i>AlphaFold 3</i> 공개 구현, <code>src/alphafold3/model/confidences.py</code>(<code>has_clash</code>, <code>get_ranking_score</code>), GitHub <code>github.com/google-deepmind/alphafold3</code>; Abramson et al. [7] 참조.",
    ]
    for r in refs:
        st.append(P(r, "ref"))
    st.append(Spacer(1, 6))

    # ================= 부록 A =================
    st.extend(h1("부록 A", "35모델 전체 표 (모든 값: data/verified_numbers.json → models)"))
    cond_short = {"trna73_native": "T", "pretrna536_native": "P", "dsdna29_native": "N", "dsdna29_shuffled": "S",
                  "dsdna29_native_mg": "N+Mg", "dsdna29_shuffled_mg": "S+Mg", "dsdna29_2ostref": "R"}
    rows = [["조건", "모델", "seed", "ipTM", "PAE<br/>A→NA", "PAE<br/>NA→A", "pair<br/>ipTM", "pLDDT A<br/>(Cα)", "pLDDT<br/>NA", "&lt;4 Å", "&lt;2 Å", "min<br/>Å", "clash"]]
    for r in MODELS:
        rows.append([
            f"<b>{cond_short[r['condition']]}</b>", f"m{r['model']}", r["seed"],
            f"{r['iptm']:.2f}", f"{r['pae_min_A_to_NA']:.1f}", f"{r['pae_min_NA_to_A']:.1f}",
            f"{r['pair_iptm_A_NA_mean']:.2f}", f"{r['plddt_A_all']:.1f} ({r['plddt_A_CA']:.1f})",
            f"{r['plddt_NA']:.1f}", f"{int(r['contacts_lt4'])}", f"{int(r['contacts_lt2'])}",
            f"{r['min_atom_dist']:.2f}", f"{r['has_clash']:.1f}"])
    st.extend(table_split(11, "AF3 35모델 전체 — 조건: T = tRNA73 정상(RNA), P = pre-tRNA536 정상(RNA), N = dsDNA29 정상, S = dsDNA29 셔플, N+Mg = 정상+Mg<super>2+</super>, S+Mg = 셔플+Mg<super>2+</super>, R = 2OST 참조 dsDNA. pair ipTM = 단백질–DNA chain-pair ipTM 평균(RNA는 단백질–RNA). PAE 단위 Å. &lt;2 Å = 2.0 Å 미만 단백질–핵산 원자쌍 수(전역 충돌 임계치 이하 국소 중첩). <b>35모델 모두 has_clash = 0.0(전역 플래그).</b> 조건당 단일 seed.",
                          make_table(rows, [30, 20, 38, 34, 48, 48, 44, 64, 44, 36, 36, 36, 25], font_size=5.7, leading=7.4)))
    st.append(Spacer(1, 4))

    # ================= 부록 B =================
    st.extend(h1("부록 B", "주장별 판정표"))
    t_verdict = [
        ["#", "주장", "이 패키지의 시험", "결과", "판정"],
        ["B1", "EFP01 <code>NC_047796.1</code>이 분할 tRNA-Asn(GTT) 유전자 안에 125-aa PF11645 PD-(D/E)XK 뉴클레아제를 인코딩", "Phase 1 공개 기록 재검증[9]", "CDS 105,353..105,730; 98.0 bits; 성숙 tRNA 73 nt; 삽입물 463 nt", "<b>지지</b>(Phase 1)"],
        ["B2", "삽입물 끝이 안티코돈과 쌍(8-bp stem 규칙)", "Phase 1 서열/RNAfold 분석", "7/8 (안티코돈 3/3 + 첫 5 nt 4/5); MFE가 쌍 재현", "<b>지지(사례 1개)</b>"],
        ["B3a", "단백질이 성숙 73-nt tRNA(RNA)와 상호작용", "AF3 T, 5모델(단일 seed)", "ipTM 0.09–0.15; PAE 19.2–20.9 Å; 단백질 pLDDT 61.5–64.5", "<b>신뢰할 상호작용 예측 없음</b>(탐색적 기술통계; RNA–DNA 비등가)"],
        ["B3b", "단백질이 인트론 포함 536-nt pre-tRNA(RNA)와 상호작용", "AF3 P, 5모델(단일 seed)", "ipTM 0.10–0.27; PAE 최소 16.8–26.8 Å·중앙값 31.1–31.6 Å; RNA pLDDT 22.7–23.8(기질 접힘 신뢰도 낮음)", "<b>신뢰할 상호작용 예측 없음 — RNA 기질 배제: 근거 부족</b>"],
        ["B3c", "단백질이 2OST 참조 29-bp dsDNA(이종 비교군)에 도킹", "AF3 R, 5모델(단일 seed)", "ipTM 0.13–0.26; pTM 0.58–0.67; PAE 11.4–29.8 Å; m3–m4 완전 이탈 40.4–52.6 Å; m0–m2 Arg44–DC6 OP2 0.77–1.21 Å; 2OST 결정 DNA 27 bp+2-nt 돌출·GC 62.1% vs 입력 29 bp blunt·41.4%", "<b>신뢰할 도킹 예측 없음(무신뢰 접촉 · m3–m4 이탈 · 결정구조 양성 대조 아닌 이종 비교군)</b>"],
        ["B4", "단백질이 tRNA 유전자 29-bp dsDNA에 정상 서열로 도킹(서열 선호)", "AF3 N vs S (무 Mg), 5+5모델", "ipTM 0.64–0.70 vs 0.31–0.38, pair ipTM, PAE 2.3–2.5 vs 7.8–8.7 Å 모두 S &gt; N 25/25 교차쌍; 염기 접촉 21/25; 총 접촉 13/25(1 동점); 최소 거리 19/25", "<b>인터페이스 지표에서 미지지 — AF3가 제안된 서열 특이성을 재현하지 못함(탐색적; 모든 지표 균일 아님)</b>"],
        ["B5", "Mg<super>2+</super>가 2OST형 금속–인산 브리지를 가능하게 함", "AF3 N+Mg·S+Mg, 10모델", "≤2.6 Å/≤3.8 Å 기준 5/5 + 5/5; Mg–D22 2.19–2.38, Q35 2.11–2.20, V36 O 2.25–2.46, DNA-P 2.96–3.56 Å; 인산 쪽 민감도 ≤3.8 Å 10/10, ≤3.5 Å 9/10, ≤3.2 Å 6/10, ≤3.0 Å 1/10", "<b>지지(국소 기하만; 임계치 의존; 탐색적 기술통계 — 촉매 배위 확립 아님)</b>"],
        ["B6", "Mg<super>2+</super>가 정상 서열 특이성을 회복", "AF3 N+Mg vs S+Mg, 5+5모델", "ipTM/pair ipTM/PAE/DNA pLDDT S+Mg &gt; N+Mg 25/25, 단백질 pLDDT 22/25, 삼원체 거리 18/25; 정상은 염기 접촉 25/25(평균 120.2 vs 102.6)·최소 거리 25/25(2.03 vs 1.51 Å) 우세; 총 접촉 15/25(1 동점)", "<b>인터페이스 지표에서 미지지 — AF3가 정상 선호를 재현하지 못함(탐색적; 모든 지표 균일 아님)</b>"],
        ["B7", "금속 자리가 모델링된 36/37 절단면(2OST Ca 자리)을 표시", "Mg·촉매의 경계 인산까지 거리", "Mg–경계 14.3–14.8 Å(N+Mg), 19.4–19.8 Å(S+Mg); 배위된 인산은 위 14(tRNA 33/34) 또는 위 22(tRNA 41/42)", "<b>미지지 — 절단 위치: 근거 부족</b>"],
        ["B8", "AF3 모델은 겹침 없음(<code>has_clash = 0.0</code>)", "35모델 중원자 거리 재계산", "29/35 &lt;2.0 Å; 19/35 &lt;1.5 Å; 117쌍(인산 81·당 15·염기 21); 최소 0.59 Å — 전역 충돌 임계치 이하 국소 중첩; 공식 AF3 has_clash는 고분자 원자쌍 1.1 Å 이내·&gt;100 원자 또는 체인 &gt;50%", "<b>플래그는 전역 임계치 지표; 국소 중첩 있음</b>"],
        ["B9", "삽입물의 단백질 절제(생체 내·시험관)", "—", "습식 데이터 없음; 절단 화학 없음", "<b>미결</b>"],
        ["B10", "RNA 기질 배제(단백질이 tRNA 기질과 상호작용하지 않음)", "AF3 T·P, 5+5모델(dsDNA와 비등가)", "ipTM 0.09–0.27; pre-tRNA536 RNA pLDDT 22.7–23.8(기질 접힘 신뢰도 낮음)", "<b>근거 부족</b>"],
        ["B11", "DNA 기질의 정체, 절단 위치, 촉매 기전", "AF3 dsDNA 조건(국소 기하만)", "2OST형 Mg<super>2+</super>–인산 국소 기하 위 14/15(정상) 또는 22/23(셔플); 36/37 경계 아님(위 18 P/아래 13 P, 10/10 Mg 모델에서 위 18 P가 가까움); 임계치 의존", "<b>근거 부족</b>"],
    ]
    st.extend(table_split(12, "주장별 판정표 — 지지/미지지/근거 부족/미결을 분리(단일 seed; 탐색적 기술통계만)",
                          make_table(t_verdict, [20, 122, 88, 190, 83], font_size=6.1, leading=8.2)))
    st.append(Spacer(1, 6))

    # ================= 부록 C =================
    st.extend(h1("부록 C", "용어"))
    st.append(P(
        "• <b>ipTM / pTM / PAE / pLDDT</b> — AlphaFold 3 인터페이스 예측 TM-점수, 예측 TM-점수, 예측 정렬 오차(Å; 최소값과 중앙값 병기), 잔기별 신뢰도(0–100).\n"
        "• <b>T / P / N / S / N+Mg / S+Mg / R</b> — tRNA73 정상(RNA), pre-tRNA536 정상(RNA), dsDNA29 정상, dsDNA29 조성 동일 셔플, 정상 + Mg<super>2+</super>, 셔플 + Mg<super>2+</super>, 2OST 참조 dsDNA(blunt 29-mer).\n"
        "• <b>D16/C16, D8/C8</b> — 29-bp 구성물 아래/위 가닥의 DNA 뉴클레오타이드 번호(위 1–29 = tRNA 20–48; 아래 q는 위 30−q와 쌍).\n"
        "• <b>위 14/15 단계, 위 22/23 단계</b> — 각각 안티코돈 바로 5′(tRNA 33/34)와 T-팔(tRNA 41/42)의 포스포다이에스터 단계.\n"
        "• <b>36/37 경계 인산</b> — 위 18 P 또는 아래 13 P(5′-인산 방향; 아래 q는 위 30−q와 쌍이므로 아래 13 P가 같은 17|18 단계); 25/25 DNA 모델(10/10 Mg<super>2+</super> 모델)에서 위 18 P가 더 가까움.\n"
        "• <b>브리지</b> — Mg<super>2+</super>가 D22/Q35/K37 또는 V36 O 원자에서 ≤2.6 Å이고 DNA 인산 원자에서 ≤3.8 Å; 인산 쪽 임계 민감도 ≤3.8 Å 10/10, ≤3.5 Å 9/10, ≤3.2 Å 6/10, ≤3.0 Å 1/10.\n"
        "• <b>탐색적 기술 분리(exploratory descriptive separation)</b> — 두 조건의 5모델 범위가 겹치지 않음(단일 seed 의사반복; 조건당 실질 n = 1; 기술통계일 뿐 추론적 p값 없음 — 정확 순열확률 1/252는 독립·교환가능 반복을 전제).\n"
        "• <b>단일 seed 의사반복</b> — 조건당 5 diffusion sample이 한 seed를 공유; 조건 효과와 seed 효과는 분리할 수 없음.\n"
        "• <b><code>has_clash</code></b> — 공개 AF3 코드[12]의 전역 충돌 플래그: 고분자(단백질/RNA/DNA) 원자쌍 1.1 Å 이내(같은 체인 인접 잔기 제외)를 충돌로 보고 한 체인의 충돌 원자 &gt;100개 또는 체인 원자 &gt;50%일 때만 표시; <code>has_clash = 0.0</code>이 전역 임계치 이하 국소 중첩을 배제하지 않음.\n"
        "• <b><code>ranking_score</code></b> — 공식 합성식 <code>0.8·ipTM + 0.2·pTM + 0.5·fraction_disordered − 100·has_clash</code>; 저장된 2자리 ipTM/pTM으로 재계산하면 정확 6/35, 2자리 일치 28/35, 불일치 7/35(평균 |잔차| 0.003143, 최대 0.008)로 입력·출력 반올림; pTM 항 때문에 ipTM과 순위가 다를 수 있음(공식 산식상 예상되는 순위–계면 지표 불일치; 알고리즘 결함 아님).\n"
        "• <b><code>useStructureTemplate: false</code></b> — 추론 시 템플릿 차단; 입력 MSA와 모델 학습 기억(학습 파라미터)은 유지.\n"
        "• <b>[미확인]</b> — 이 패키지에서 재현하지 못한 값(원문 통계·비공개 데이터).", "body"))

    st.append(Spacer(1, 8))
    st.append(Rule(CONTENT_W, 0.8, RULE, 2, 4, "left"))
    st.append(P(
        f"<i>업데이트: {UPDATE_TS} · {VERSION} 교정 개정(로컬 전용, 미push; GitHub main=v1.1.0 커밋 67e792f1 · Release v1.0.0 id 500355961 · 공개판 Version DOI {V1_DOI} · Concept DOI {V1_CONCEPT_DOI}) · Gilboda (@gilboda1), Ph.D. · ORCID 0009-0007-7658-6561 · "
        "AF3 지표는 <code>scripts/01_analyze_af3_35models.py</code>가 같은 원시 AF3 출력에서 <code>data/verified_numbers.json</code>으로 재계산(v1.2.0은 파생 지표 정의 교정; 작업 재실행 없음).</i>", "note"))
    return st


def main():
    for name, path in FONT_PATHS.items():
        print(f"font {name:22s} <- {path}")
    doc = PaperDoc(OUT_PDF)
    story = build_story()
    doc.build(story)
    print("wrote", OUT_PDF, os.path.getsize(OUT_PDF), "bytes")


if __name__ == "__main__":
    main()
