"""Vaccino teknik rapor şablonu — düzenlenebilir Word (.docx). PDF şablonuyla aynı düzen ve renkler.
Çalıştır: python3 araclar/rapor_sablon_docx.py → rapor/sablon/Vaccino_Rapor_Sablonu.docx"""
from pathlib import Path
from docx import Document
from docx.shared import Pt, Mm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml.ns import qn
from docx.oxml import OxmlElement
ROOT = Path(__file__).resolve().parent.parent
LACI, ALTIN, GRI = RGBColor(0x14, 0x21, 0x3d), RGBColor(0xb8, 0x96, 0x2e), RGBColor(0x6b, 0x72, 0x80)
d = Document()
for s in d.sections:
    s.page_width, s.page_height = Mm(210), Mm(297); s.left_margin, s.right_margin, s.top_margin, s.bottom_margin = Mm(20), Mm(18), Mm(22), Mm(18)
st = d.styles["Normal"]; st.font.name = "Calibri"; st.font.size = Pt(10)
for ad, boy, renk in (("Heading 1", 16, LACI), ("Heading 2", 12, RGBColor(0x11, 0x18, 0x27)), ("Heading 3", 10.5, RGBColor(0x33, 0x33, 0x33))):
    h = d.styles[ad]; h.font.name = "Calibri"; h.font.size = Pt(boy); h.font.bold = True; h.font.color.rgb = renk

def golge(cell, hexr):
    tcPr = cell._tc.get_or_add_tcPr(); sh = OxmlElement("w:shd"); sh.set(qn("w:val"), "clear"); sh.set(qn("w:color"), "auto"); sh.set(qn("w:fill"), hexr); tcPr.append(sh)
def alan(par, kod):
    r = par.add_run(); f1 = OxmlElement("w:fldChar"); f1.set(qn("w:fldCharType"), "begin"); it = OxmlElement("w:instrText"); it.set(qn("xml:space"), "preserve"); it.text = kod
    f2 = OxmlElement("w:fldChar"); f2.set(qn("w:fldCharType"), "end"); r._r.append(f1); r._r.append(it); r._r.append(f2)
def tablo(rows, genis=None):
    t = d.add_table(rows=len(rows), cols=len(rows[0])); t.style = "Table Grid"; t.alignment = WD_TABLE_ALIGNMENT.CENTER
    for i, r in enumerate(rows):
        for j, v in enumerate(r):
            c = t.cell(i, j); c.text = ""; run = c.paragraphs[0].add_run(str(v)); run.font.size = Pt(8.5)
            if i == 0: golge(c, "14213D"); run.font.color.rgb = RGBColor(255, 255, 255); run.bold = True
            elif i % 2 == 0: golge(c, "F5F6F8")
            if genis: c.width = Mm(genis[j])
    d.add_paragraph(); return t
def notkutu(t):
    tb = d.add_table(rows=1, cols=1); c = tb.cell(0, 0); golge(c, "F6F1E3"); c.text = ""
    r = c.paragraphs[0].add_run("Önemli not: "); r.bold = True; c.paragraphs[0].add_run(t); d.add_paragraph()
def sekil(cap):
    tb = d.add_table(rows=1, cols=1); tb.style = "Table Grid"; c = tb.cell(0, 0); c.text = "[Şekil buraya: görsel / grafik / çizim]"
    c.paragraphs[0].alignment = WD_ALIGN_PARAGRAPH.CENTER; tb.rows[0].height = Mm(55)
    p = d.add_paragraph(cap); p.alignment = WD_ALIGN_PARAGRAPH.CENTER; p.runs[0].font.size = Pt(8); p.runs[0].font.color.rgb = GRI
def metin(t): d.add_paragraph(t)

# üst / alt bilgi
s = d.sections[0]; s.different_first_page_header_footer = True
hp = s.header.paragraphs[0]; r = hp.add_run("VACCINO · TEKNİK RAPOR · [CİLT / KONU]"); r.bold = True; r.font.size = Pt(7.5); r.font.color.rgb = LACI
r = hp.add_run("\t\tVCN-RPT-0XX · Rev A · [gg Ay yyyy]"); r.font.size = Pt(7); r.font.color.rgb = GRI
fp = s.footer.paragraphs[0]; r = fp.add_run("Takım içi kullanım · Kontrolsüz kopya basıldığında geçersizdir\t\tSayfa "); r.font.size = Pt(7); r.font.color.rgb = GRI
alan(fp, "PAGE")

# kapak
logo = ROOT / "rapor" / "logo_vaccino.jpg"
if logo.exists(): d.add_picture(str(logo), width=Mm(45))
p = d.add_paragraph(); r = p.add_run("VACCINO"); r.bold = True; r.font.size = Pt(30); r.font.color.rgb = LACI
p = d.add_paragraph(); r = p.add_run("Shell Eco-marathon 2027 · Urban Concept · Batarya Elektrikli\nOtonom Sürüş Yarışması (ADC) ve Mileage"); r.font.color.rgb = ALTIN; r.font.size = Pt(11)
d.add_paragraph()
p = d.add_paragraph(); r = p.add_run("Teknik Rapor · [Cilt / Konu]"); r.bold = True; r.font.size = Pt(24); r.font.color.rgb = LACI
p = d.add_paragraph(); r = p.add_run("[Raporun kapsamı: alt sistemler, analizler, üretim ...]"); r.font.size = Pt(13)
p = d.add_paragraph(); r = p.add_run("Belge no VCN-RPT-0XX · Revizyon A · [gg Ay yyyy]"); r.bold = True; r.font.color.rgb = ALTIN
tablo([["Görev", "Ad", "Tarih", "İmza"], ["Hazırlayan", "[Ekip / kişi]", "[gg.aa.yyyy]", ""], ["Kontrol", "[Ekip / kişi]", "", ""], ["Onay", "[Ad Soyad · Takım Kaptanı]", "", ""]])
tablo([["Rev", "Tarih", "Açıklama"], ["A", "[gg.aa.yyyy]", "İlk yayın: [kapsam]"], ["", "", ""]])
tablo([["Dağıtım", "Amaç"], ["Takım içi (mekanik, elektronik, yazılım)", "Tasarım referansı, üretim ve test"], ["[Dağıtım]", "[Amaç]"]])
p = d.add_paragraph("Bu belge Vaccino takımının mühendislik deposundaki CAD modeli ve hesap çıktılarından üretilmiştir. Sayısal değerlerin kaynağı her bölümde "
                    "belirtilir. Hesap ve simülasyon sonuçları fiziksel test sonucu değildir; fiziksel doğrulama planı ilgili bölümlerde ayrıca verilmiştir.")
p.runs[0].font.size = Pt(8); p.runs[0].font.color.rgb = GRI
d.add_page_break()
d.add_heading("İçindekiler", 1); p = d.add_paragraph(); alan(p, 'TOC \\o "1-2" \\h \\z \\u')
p = d.add_paragraph("(Word'de: sağ tık → Alanı Güncelleştir)"); p.runs[0].font.size = Pt(8); p.runs[0].font.color.rgb = GRI
d.add_page_break()

KAYNAK = "[Metin. Sayısal değerlerin kaynağını belirtin: [Ölçüm] hesap/simülasyon, [VARSAYIM] tahmin, [Beyan] üretici/ekip bilgisi.]"
def bolum(no, ad, alt):
    d.add_heading(f"{no}. {ad}", 1); metin("[Bölümün amacı ve kısa özeti: ne yapıldı, ne sonuç çıktı, hangi karar alındı.]")
    for i, a in enumerate(alt, 1): d.add_heading(f"{no}.{i} {a}", 2); metin(KAYNAK)

d.add_heading("0. Özet", 1); metin("[Raporun bir sayfalık özeti. Ana sonuçlar ve kararlar.]")
tablo([["Konu", "Sonuç", "Ölçüt / Kural", "Durum"], ["[ ]", "[ ]", "[ ]", "✓ / ✗"], ["[ ]", "[ ]", "[ ]", ""], ["[ ]", "[ ]", "[ ]", ""]])
notkutu("[Okuyucunun mutlaka bilmesi gereken kısıt, açık nokta ya da karar.]"); d.add_page_break()
bolum(1, "Girdiler, kabuller ve kabul ölçütleri", ["Girdiler", "Varsayımlar", "Kabul ölçütleri"])
tablo([["Girdi", "Değer", "Kaynak"], ["[ ]", "[ ]", "[Ölçüm / VARSAYIM / Beyan]"], ["[ ]", "[ ]", ""]])
tablo([["Durum", "Ölçüt", "Kaynağı"], ["[Yük durumu]", "[SF ≥ …]", "[şartname maddesi / mühendislik uygulaması]"], ["[ ]", "[ ]", "[ ]"]]); d.add_page_break()
bolum(2, "Tasarım", ["Yerleşim ve geometri", "Malzeme ve parçalar"]); sekil("Şekil 2.1 — [Açıklama]")
tablo([["Parça", "Malzeme", "Ölçü", "Adet", "Kütle (kg)"], ["[ ]", "[ ]", "[ ]", "[ ]", "[ ]"], ["[ ]", "", "", "", ""]]); d.add_page_break()
bolum(3, "Analiz ve testler", ["Yöntem", "Sonuçlar", "Doğrulama"]); sekil("Şekil 3.1 — [Grafik / FEA sonucu]")
tablo([["Yük durumu", "En büyük gerilme (MPa)", "Güvenlik faktörü", "Yer değiştirme (mm)", "Sonuç"], ["[ ]", "[ ]", "[ ]", "[ ]", "✓ / ✗"]]); d.add_page_break()
bolum(4, "Şartname uyumu", ["Kontrol listesi"])
tablo([["Madde", "Şart", "Bizdeki karşılığı", "Durum"], ["[ ]", "[ ]", "[ ]", "✓"], ["[ ]", "", "", ""]]); d.add_page_break()
bolum(5, "Üretim, maliyet ve takvim", ["Üretim yöntemi", "Maliyet", "Takvim"])
tablo([["Kalem", "Tedarikçi / yöntem", "Miktar", "Birim fiyat", "Toplam"], ["[ ]", "[ ]", "[ ]", "[ ]", "[ ]"], ["", "", "", "Toplam", "[ ]"]]); d.add_page_break()
bolum(6, "Riskler, açık noktalar ve sonraki adımlar", ["Riskler", "Açık noktalar", "Sonraki adımlar"])
for m in ("[Madde 1]", "[Madde 2]", "[Madde 3]"): d.add_paragraph(m, style="List Bullet")
d.add_heading("Ekler", 1); metin("[Ek A: Teknik çizimler · Ek B: Hesap çıktıları · Ek C: Kaynaklar]")
yol = ROOT / "rapor" / "sablon" / "Vaccino_Rapor_Sablonu.docx"; d.save(yol); print(yol)
