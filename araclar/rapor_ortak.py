"""Vaccino teknik rapor ortak altyapısı: stiller, sayfa şablonu (belge no / revizyon / sayfa x/y), tablolar, şekiller,
PDF sayfalarını resim olarak ekleme. Cilt 1 ve Cilt 2 bu modülü kullanır."""
import json, subprocess, datetime
from pathlib import Path
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import mm
from reportlab.lib import colors
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.enums import TA_CENTER, TA_LEFT
from reportlab.platypus import (BaseDocTemplate, PageTemplate, Frame, Paragraph, Spacer, Table, TableStyle, Image,
                                PageBreak, KeepTogether, NextPageTemplate, CondPageBreak)
from reportlab.platypus.tableofcontents import TableOfContents
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfbase.pdfmetrics import registerFontFamily
from reportlab.pdfgen import canvas as rl_canvas

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "rapor"; FIG = OUT / "sekil_v2"; FIG.mkdir(parents=True, exist_ok=True)
TMP = OUT / "sekil_v2" / "sayfa"; TMP.mkdir(parents=True, exist_ok=True)
def J(p): return json.loads((ROOT / p).read_text())
pdfmetrics.registerFont(TTFont("DV", "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"))
pdfmetrics.registerFont(TTFont("DVB", "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"))
pdfmetrics.registerFont(TTFont("DVM", "/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf"))
registerFontFamily("DV", normal="DV", bold="DVB", italic="DV", boldItalic="DVB")
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 8.5, "axes.edgecolor": "#888888", "axes.labelcolor": "#191919",
                     "xtick.color": "#555555", "ytick.color": "#555555", "axes.spines.top": False, "axes.spines.right": False,
                     "axes.grid": True, "grid.color": "#e6e6e6", "grid.linewidth": 0.6})
LACI, ALTIN, GRI, KOYU = "#14213d", "#b8962e", "#6b7280", "#111827"
RENK = ["#14213d", "#b8962e", "#2a7f62", "#b23a48", "#5b6c8f", "#8c6d1f"]

def f(x, n=1):
    if x is None: return "—"
    return f"{x:,.{n}f}".replace(",", "X").replace(".", ",").replace("X", ".")

S = {}
S["body"] = ParagraphStyle("body", fontName="DV", fontSize=9, leading=12.6, spaceAfter=4)
S["small"] = ParagraphStyle("small", parent=S["body"], fontSize=7.6, leading=9.8, textColor=colors.HexColor("#555555"))
S["h1"] = ParagraphStyle("h1", fontName="DVB", fontSize=16, leading=20, spaceBefore=2, spaceAfter=8, textColor=colors.HexColor(LACI))
S["h2"] = ParagraphStyle("h2", fontName="DVB", fontSize=11.5, leading=15, spaceBefore=8, spaceAfter=4, textColor=colors.HexColor(KOYU))
S["h3"] = ParagraphStyle("h3", fontName="DVB", fontSize=9.6, leading=13, spaceBefore=6, spaceAfter=3, textColor=colors.HexColor("#333333"))
S["bul"] = ParagraphStyle("bul", parent=S["body"], leftIndent=11, bulletIndent=2, spaceAfter=2)
S["cell"] = ParagraphStyle("cell", fontName="DV", fontSize=7.4, leading=9.2)
S["cellb"] = ParagraphStyle("cellb", fontName="DVB", fontSize=7.4, leading=9.2, textColor=colors.white)
S["cap"] = ParagraphStyle("cap", fontName="DV", fontSize=7.6, leading=9.8, alignment=TA_CENTER, textColor=colors.HexColor("#555555"), spaceAfter=8)
S["not"] = ParagraphStyle("not", parent=S["body"], fontSize=8.2, leading=11, backColor=colors.HexColor("#f6f1e3"),
                          borderColor=colors.HexColor(ALTIN), borderWidth=0.6, borderPadding=5, spaceBefore=4, spaceAfter=8)
S["kapak1"] = ParagraphStyle("k1", fontName="DVB", fontSize=30, leading=36, alignment=TA_LEFT, textColor=colors.HexColor(LACI))
S["kapak2"] = ParagraphStyle("k2", fontName="DV", fontSize=14, leading=19, alignment=TA_LEFT, textColor=colors.HexColor("#333333"))
S["kapak3"] = ParagraphStyle("k3", fontName="DVB", fontSize=11, leading=15, alignment=TA_LEFT, textColor=colors.HexColor(ALTIN))
S["toc1"] = ParagraphStyle("toc1", fontName="DVB", fontSize=9.5, leading=13, leftIndent=0)
S["toc2"] = ParagraphStyle("toc2", fontName="DV", fontSize=8.6, leading=11.5, leftIndent=14)

def P(t, st="body"): return Paragraph(t, S[st])
def B(items): return [Paragraph(t, S["bul"], bulletText="•") for t in items]
def NOT(t): return Paragraph(t, S["not"])
class _H(Paragraph):
    def __init__(self, t, st, lvl): super().__init__(t, S[st]); self._lvl = lvl; self._txt = t
def H1(t): return _H(t, "h1", 0)
def H2(t): return _H(t, "h2", 1)
def H3(t): return P(t, "h3")

def tablo(rows, widths=None, bas=True, vurgu=(), kucuk=False, hizala_sag=()):
    st_c = S["cell"]
    data = [[Paragraph(str(c), S["cellb"] if (bas and i == 0) else st_c) for c in r] for i, r in enumerate(rows)]
    if widths: widths = [w * mm for w in widths]
    t = Table(data, colWidths=widths, repeatRows=1 if bas else 0)
    st = [("GRID", (0, 0), (-1, -1), 0.3, colors.HexColor("#cfd3da")), ("VALIGN", (0, 0), (-1, -1), "TOP"),
          ("LEFTPADDING", (0, 0), (-1, -1), 3), ("RIGHTPADDING", (0, 0), (-1, -1), 3), ("TOPPADDING", (0, 0), (-1, -1), 2),
          ("BOTTOMPADDING", (0, 0), (-1, -1), 2)]
    if bas: st.append(("BACKGROUND", (0, 0), (-1, 0), colors.HexColor(LACI)))
    for i in range(1 if bas else 0, len(rows)):
        if i % 2 == 0: st.append(("BACKGROUND", (0, i), (-1, i), colors.HexColor("#f5f6f8")))
    for r in vurgu: st.append(("BACKGROUND", (0, r), (-1, r), colors.HexColor("#fbf3dc")))
    t.setStyle(TableStyle(st)); return t

def resim(p, w=170, cap=None, maxh=200):
    p = Path(p)
    if not p.exists(): return P(f"[şekil bulunamadı: {p.name}]", "small")
    from PIL import Image as PI
    W, H = PI.open(p).size; h = w * H / W
    if h > maxh: w, h = w * maxh / h, maxh
    out = [Image(str(p), width=w * mm, height=h * mm)]
    if cap: out.append(P(cap, "cap"))
    return KeepTogether(out)

def yan_yana(yollar, w=170, cap=None, maxh=80):
    from PIL import Image as PI
    n = len(yollar); cw = (w - 3 * (n - 1)) / n; cells = []
    for p in yollar:
        W, H = PI.open(p).size; h = cw * H / W; ww = cw
        if h > maxh: ww, h = cw * maxh / h, maxh
        cells.append(Image(str(p), width=ww * mm, height=h * mm))
    t = Table([cells], colWidths=[cw * mm] * n); t.setStyle(TableStyle([("VALIGN", (0, 0), (-1, -1), "MIDDLE"), ("ALIGN", (0, 0), (-1, -1), "CENTER")]))
    return KeepTogether([t] + ([P(cap, "cap")] if cap else []))

def sekil(ad, ciz, w=170, h=70, cap=None):
    """ciz(fig) → matplotlib şekli; PNG olarak kaydedilip eklenir."""
    fig = plt.figure(figsize=(w / 25.4, h / 25.4), dpi=200); ciz(fig); fig.tight_layout()
    p = FIG / f"{ad}.png"; fig.savefig(p, dpi=200); plt.close(fig)
    return resim(p, w, cap, maxh=h + 5)

def pdf_sayfalari(pdf, onek, dpi=110):
    """Çizim PDF'inin sayfalarını PNG'ye çevirir (yatay A2 → dikey A4'e döndürülmüş)."""
    pdf = Path(pdf)
    if not pdf.exists(): return []
    out = TMP / onek
    subprocess.run(["pdftoppm", "-r", str(dpi), "-png", str(pdf), str(out)], check=True)
    from PIL import Image as PI
    yol = sorted(TMP.glob(f"{onek}-*.png"))
    for p in yol:
        im = PI.open(p)
        if im.width > im.height: im.rotate(90, expand=True).save(p)
    return yol

class Belge(BaseDocTemplate):
    def __init__(self, yol, meta):
        super().__init__(str(yol), pagesize=A4, leftMargin=20 * mm, rightMargin=18 * mm, topMargin=22 * mm, bottomMargin=18 * mm,
                         title=meta["baslik"], author="Vaccino Shell Eco-marathon Takımı", subject=meta["alt"])
        self.meta = meta
        fr = Frame(self.leftMargin, self.bottomMargin, self.width, self.height, id="f")
        tam = Frame(12 * mm, 12 * mm, A4[0] - 24 * mm, A4[1] - 24 * mm, id="t")
        self.addPageTemplates([PageTemplate("kapak", [tam], onPage=self._kapak), PageTemplate("normal", [fr], onPage=self._sayfa),
                               PageTemplate("cizim", [tam], onPage=self._cizim)])
    def afterFlowable(self, fl):
        if isinstance(fl, _H):
            key = f"h{id(fl)}"; self.canv.bookmarkPage(key); self.canv.addOutlineEntry(fl._txt, key, level=fl._lvl)
            self.notify("TOCEntry", (fl._lvl, fl._txt, self.page, key))
    def _ust_alt(self, c, d, ince=False):
        m = self.meta; c.saveState()
        c.setStrokeColor(colors.HexColor(LACI)); c.setLineWidth(0.6)
        y = A4[1] - 14 * mm
        c.line(20 * mm, y, A4[0] - 18 * mm, y)
        c.setFont("DVB", 7.5); c.setFillColor(colors.HexColor(LACI)); c.drawString(20 * mm, y + 2 * mm, "VACCINO · " + m["baslik"].upper())
        c.setFont("DV", 7); c.setFillColor(colors.HexColor(GRI))
        c.drawRightString(A4[0] - 18 * mm, y + 2 * mm, f"{m['no']} · Rev {m['rev']} · {m['tarih']}")
        c.line(20 * mm, 12 * mm, A4[0] - 18 * mm, 12 * mm)
        c.drawString(20 * mm, 8 * mm, "Takım içi kullanım · Kontrolsüz kopya basıldığında geçersizdir")
        c.drawRightString(A4[0] - 18 * mm, 8 * mm, f"Sayfa {d.page}")
        c.restoreState()
    def _sayfa(self, c, d): self._ust_alt(c, d)
    def _cizim(self, c, d):
        c.saveState(); c.setFont("DV", 6.5); c.setFillColor(colors.HexColor(GRI))
        c.drawRightString(A4[0] - 12 * mm, 6 * mm, f"{self.meta['no']} · Ek A · Sayfa {d.page}"); c.restoreState()
    def _kapak(self, c, d):
        m = self.meta; c.saveState()
        c.setFillColor(colors.HexColor("#0b0d10")); c.rect(0, A4[1] - 95 * mm, A4[0], 95 * mm, fill=1, stroke=0)
        logo = OUT / "logo_vaccino.jpg"
        if logo.exists(): c.drawImage(str(logo), 20 * mm, A4[1] - 82 * mm, 62 * mm, 62 * mm)
        c.setFillColor(colors.HexColor("#f5f2ed")); c.setFont("DVB", 34); c.drawString(92 * mm, A4[1] - 45 * mm, "VACCINO")
        c.setFont("DV", 12); c.setFillColor(colors.HexColor("#cbb98b")); c.drawString(92 * mm, A4[1] - 55 * mm, "Shell Eco-marathon 2027")
        c.drawString(92 * mm, A4[1] - 62 * mm, "Urban Concept · Batarya Elektrikli")
        c.setFillColor(colors.HexColor("#f5f2ed")); c.setFont("DV", 10); c.drawString(92 * mm, A4[1] - 70 * mm, "Otonom Sürüş Yarışması (ADC) ve Mileage")
        c.restoreState()

def numarali(n_toplam):
    class NC(rl_canvas.Canvas):
        pass
    return NC

def kapak_icerik(meta, onaylar, revizyonlar, dagitim):
    a = [Spacer(1, 95 * mm), P(meta["baslik"], "kapak1"), Spacer(1, 3 * mm), P(meta["alt"], "kapak2"), Spacer(1, 6 * mm),
         P(f"Belge no {meta['no']} · Revizyon {meta['rev']} · {meta['tarih']}", "kapak3"), Spacer(1, 10 * mm)]
    a.append(tablo([["Görev", "Ad", "Tarih", "İmza"]] + onaylar, [40, 70, 30, 38]))
    a.append(Spacer(1, 6 * mm))
    a.append(tablo([["Rev", "Tarih", "Açıklama"]] + revizyonlar, [14, 26, 138]))
    a.append(Spacer(1, 6 * mm))
    a.append(tablo([["Dağıtım", "Amaç"]] + dagitim, [60, 118]))
    a += [Spacer(1, 6 * mm), P("Bu belge Vaccino takımının mühendislik deposundaki CAD modeli ve hesap çıktılarından üretilmiştir. Sayısal değerlerin "
                              "kaynağı her bölümde belirtilir. <b>Hesap</b> ve <b>simülasyon</b> sonuçları fiziksel test sonucu değildir; "
                              "fiziksel doğrulama planı ilgili bölümlerde ayrıca verilmiştir.", "small")]
    return a

def icindekiler():
    t = TableOfContents(); t.levelStyles = [S["toc1"], S["toc2"]]; t.dotsMinLevel = 0
    return [H1("İçindekiler"), t]

def duz(x):
    for e in x:
        if isinstance(e, (list, tuple)): yield from duz(e)
        else: yield e

def yap(yol, meta, hikaye):
    d = Belge(yol, meta); hikaye = list(duz(hikaye))
    d.multiBuild(hikaye)
    return yol
