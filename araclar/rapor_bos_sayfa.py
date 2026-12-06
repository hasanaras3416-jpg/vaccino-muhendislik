"""Vaccino boş rapor sayfaları (yazılım ekibi için): kapak bandı + logo, iç sayfalarda yalnız üst/alt çizgi ve sayfa no.
python3 araclar/rapor_bos_sayfa.py → rapor/sablon/Vaccino_Bos_Rapor.pdf / .docx"""
from pathlib import Path
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import mm
from reportlab.lib import colors
from reportlab.pdfgen import canvas
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
ROOT = Path(__file__).resolve().parent.parent; OUT = ROOT / "rapor" / "sablon"; OUT.mkdir(parents=True, exist_ok=True)
pdfmetrics.registerFont(TTFont("DV", "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"))
pdfmetrics.registerFont(TTFont("DVB", "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"))
LACI, GRI = colors.HexColor("#14213d"), colors.HexColor("#6b7280")
W, H = A4; N_IC = 9
c = canvas.Canvas(str(OUT / "Vaccino_Bos_Rapor.pdf"), pagesize=A4); c.setTitle("Vaccino"); c.setAuthor("Vaccino")
# kapak
c.setFillColor(colors.HexColor("#0b0d10")); c.rect(0, H - 95 * mm, W, 95 * mm, fill=1, stroke=0)
logo = ROOT / "rapor" / "logo_vaccino.jpg"
if logo.exists(): c.drawImage(str(logo), 20 * mm, H - 82 * mm, 62 * mm, 62 * mm)
c.setFillColor(colors.HexColor("#f5f2ed")); c.setFont("DVB", 34); c.drawString(92 * mm, H - 50 * mm, "VACCINO")
c.showPage()
# iç sayfalar
for i in range(2, N_IC + 2):
    c.setStrokeColor(LACI); c.setLineWidth(0.6); y = H - 14 * mm
    c.line(20 * mm, y, W - 18 * mm, y); c.setFont("DVB", 7.5); c.setFillColor(LACI); c.drawString(20 * mm, y + 2 * mm, "VACCINO")
    c.line(20 * mm, 12 * mm, W - 18 * mm, 12 * mm); c.setFont("DV", 7); c.setFillColor(GRI); c.drawRightString(W - 18 * mm, 8 * mm, f"Sayfa {i}")
    c.showPage()
c.save()

# Word sürümü: kapak (logo + VACCINO) ve boş iç sayfalar; üst/alt bilgi + sayfa numarası
from docx import Document
from docx.shared import Pt, Mm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml.ns import qn
from docx.oxml import OxmlElement
d = Document(); s = d.sections[0]
s.page_width, s.page_height = Mm(210), Mm(297); s.left_margin, s.right_margin, s.top_margin, s.bottom_margin = Mm(20), Mm(18), Mm(22), Mm(18)
d.styles["Normal"].font.name = "Calibri"; d.styles["Normal"].font.size = Pt(10)
s.different_first_page_header_footer = True
def cizgi(par, yer):
    pPr = par._p.get_or_add_pPr(); b = OxmlElement("w:pBdr"); e = OxmlElement(f"w:{yer}")
    e.set(qn("w:val"), "single"); e.set(qn("w:sz"), "6"); e.set(qn("w:color"), "14213D"); b.append(e); pPr.append(b)
hp = s.header.paragraphs[0]; r = hp.add_run("VACCINO"); r.bold = True; r.font.size = Pt(7.5); r.font.color.rgb = RGBColor(0x14, 0x21, 0x3d); cizgi(hp, "bottom")
fp = s.footer.paragraphs[0]; fp.alignment = WD_ALIGN_PARAGRAPH.RIGHT; cizgi(fp, "top")
r = fp.add_run("Sayfa "); r.font.size = Pt(7); r.font.color.rgb = RGBColor(0x6b, 0x72, 0x80)
r = fp.add_run(); f1 = OxmlElement("w:fldChar"); f1.set(qn("w:fldCharType"), "begin"); it = OxmlElement("w:instrText"); it.text = "PAGE"
f2 = OxmlElement("w:fldChar"); f2.set(qn("w:fldCharType"), "end"); r._r.extend([f1, it, f2]); r.font.size = Pt(7)
if logo.exists(): d.add_picture(str(logo), width=Mm(50))
p = d.add_paragraph(); r = p.add_run("VACCINO"); r.bold = True; r.font.size = Pt(32); r.font.color.rgb = RGBColor(0x14, 0x21, 0x3d)
for _ in range(N_IC):
    d.add_page_break()
d.save(OUT / "Vaccino_Bos_Rapor.docx"); print("tamam")
