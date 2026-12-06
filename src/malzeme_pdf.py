"""Malzeme şartnamesi + malzeme listesi (BOM) + göbek CNC sipariş şartnamesi → cizim/Malzeme_Sartnamesi.pdf, cizim/Gobek_CNC_Siparis.pdf"""
import json
from pathlib import Path
from reportlab.lib.pagesizes import A4, landscape
from reportlab.lib.units import mm
from reportlab.lib import colors
from reportlab.lib.styles import ParagraphStyle
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, PageBreak
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
pdfmetrics.registerFont(TTFont("DV", "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"))
pdfmetrics.registerFont(TTFont("DVB", "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"))
ROOT = Path(__file__).resolve().parent.parent
B = ParagraphStyle("b", fontName="DV", fontSize=8.5, leading=11); H = ParagraphStyle("h", fontName="DVB", fontSize=14, leading=18, spaceAfter=6)
H2 = ParagraphStyle("h2", fontName="DVB", fontSize=10.5, leading=14, spaceBefore=6, spaceAfter=4); C = ParagraphStyle("c", fontName="DV", fontSize=7, leading=8.6)
CB = ParagraphStyle("cb", fontName="DVB", fontSize=7, leading=8.6)
def T(rows, w):
    t = Table([[Paragraph(str(x), CB if i == 0 else C) for x in r] for i, r in enumerate(rows)], colWidths=[x * mm for x in w], repeatRows=1)
    t.setStyle(TableStyle([("GRID", (0, 0), (-1, -1), 0.3, colors.HexColor("#c8c8c8")), ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#e8eef8")),
                           ("VALIGN", (0, 0), (-1, -1), "TOP"), ("LEFTPADDING", (0, 0), (-1, -1), 2.5), ("RIGHTPADDING", (0, 0), (-1, -1), 2.5)]))
    return t
ML = json.loads((ROOT / "out/malzeme_listesi.json").read_text()); GC = json.loads((ROOT / "out/gobek_cnc_sartname.json").read_text())

# ---- malzeme şartnamesi
d = SimpleDocTemplate(str(ROOT / "cizim/Malzeme_Sartnamesi.pdf"), pagesize=landscape(A4), leftMargin=12 * mm, rightMargin=12 * mm, topMargin=12 * mm, bottomMargin=12 * mm,
                      title="Vaccino Malzeme Şartnamesi")
E = [Paragraph("Vaccino 26/27 — Malzeme şartnamesi ve malzeme listesi", H),
     Paragraph("Dayanım değerleri standartların EN KÜÇÜK garanti değerleridir; tasarım bunlarla kontrol edilir. Her imal parça için tedarikçiden EN 10204 3.1 malzeme sertifikası istenir. "
               "Kütle: imal parçalarda CAD hacmi × yoğunluk, satın alınanlarda katalog/tahmin. Kaynak: src/malzeme.py, out/malzeme_listesi.csv.", B), Spacer(1, 4),
     Paragraph("1. Malzemeler", H2)]
rows = [["Anahtar", "Malzeme", "Standart", "Rp0,2 min (MPa)", "Rm (MPa)", "Yarı mamul", "Isıl işlem", "Yüzey"]]
for k, m in ML["malzemeler"].items():
    if k == "KATALOG": continue
    rows.append([k, m["ad"], m["std"], m["Rp02"], m["Rm"], m["yari_mamul"], m["isil"], m["yuzey"] + (f" — {m['ek']}" if m.get("ek") else "")])
E += [T(rows, [26, 38, 30, 22, 20, 40, 38, 59]), PageBreak(), Paragraph(f"2. Malzeme listesi (mekanik, toplam {ML['toplam_kg']} kg)", H2)]
rows = [["Kod", "Parça", "Adet", "Malzeme", "Yarı mamul", "İmalat", "kg (toplam)", "Kütle kaynağı"]]
for r in ML["satir"]:
    rows.append([r["kod"].replace("_", " "), r["parca"], r["adet"], r["malzeme"], r["yari_mamul"], r["imalat"], f"{r['kg_toplam']:.3f}".replace(".", ","), r["kutle_kaynagi"]])
E += [T(rows, [48, 34, 10, 44, 38, 58, 16, 25])]
d.build(E)

# ---- göbek CNC sipariş şartnamesi
d = SimpleDocTemplate(str(ROOT / "cizim/Gobek_CNC_Siparis.pdf"), pagesize=landscape(A4), leftMargin=12 * mm, rightMargin=12 * mm, topMargin=12 * mm, bottomMargin=12 * mm,
                      title="Vaccino Göbek CNC Sipariş Şartnamesi")
E = [Paragraph("Vaccino 26/27 — Göbek CNC sipariş şartnamesi (Rev B, 2 Aralık 2026)", H),
     Paragraph("Ekler: yerel koordinatlı STEP (03_GOBEK_FREN/CNC), teknik resimler (cizim/gobek_cnc_parcalari.pdf). CAM için STEP esastır; resim kritik ölçü ve toleransları tanımlar. "
               "Yerel koordinat: orijin rulman merkezi, +Z dingil ekseni (teker tarafı). Genel tolerans ISO 2768-mK. Sağ poryalar sol poryaların aynasıdır.", B), Spacer(1, 4)]
rows = [["Kod", "Parça", "Adet", "Malzeme", "Ham parça", "Rp0,2 min / Rm (MPa)", "Isıl işlem", "Yüzey", "İşleme", "kg"]]
for r in GC:
    rows.append([r["kod"], r["ad"], r["adet"], r["malzeme"], r["stok"], f"{r['Rp02_min']} / {r['Rm_min']}", r["isil_islem"], r["yuzey"], r["islem"], f"{r['kutle_kg']:.3f}".replace(".", ",")])
E += [T(rows, [22, 30, 14, 30, 36, 26, 32, 40, 22, 10]), Spacer(1, 6), Paragraph("Kritik ölçü ve toleranslar", H2)]
rows = [["Kod", "Kritik özellik"]] + [[r["kod"], "<br/>".join("• " + k for k in r["kritik"])] for r in GC]
E += [T(rows, [28, 240]), Spacer(1, 6), Paragraph("Montaj ve satın alma notları", H2)]
for t in ["Rulman: DAC35720033 (çift sıra eğik bilyeli). Porya yuvasına pres (yuva Ø72 M7, iç ring Ø35 k5); dış yüzde DIN 472 72×2,5 segman.",
          "Ön: rulman paketi SKF KM 6 (M30×1,5) kilitleme somunu + MB 6 tırnaklı pul ile sıkılır; disk taşıyıcı DIN 6885 A 10×8×20 kama ile flanşa bağlı (fren torku).",
          "Arka: paket aks dış saplamasının (VAC-TAH-P8) Ø44 yakası ve M20×1,5 taçlı somun ile sıkılır; fren torku yakadan 3× ISO 8734 Ø6×14 pimle taşıyıcıya. Rev B: flanştaki 6×23×28 kamalı delik yalnız iç uçta 25 mm; rulman bölgesi Ø22,5 (cidar 6,25 mm).",
          "Somun torkları [VARSAYIM, rulman üreticisinin değeriyle teyit]: KM 6 → 60 N·m; M20×1,5 aks somunu → 180 N·m; M10×1,25 teker somunu → 45 N·m.",
          "Teker saplamaları: 4× M10×1,25 tırtıllı pres saplama (flanş deliği Ø10 H8). Kollu merkez Ø40 H7 ile flanşın Ø40 g6 çıkıntısında merkezlenir.",
          "Kollu merkez–jant: her ayakta 1× M6 (jant göbek çukurundan radyal, toplam 5/teker), Loctite 243. Jant deliği Ø6,5 montajda delinir.",
          "Dayanım (FEA Rev B, 2 Ara 2026; ham parçanın EN KÜÇÜK Rp0,2 değeriyle): porya ön 126 MPa → SF 2,86; porya arka 175 MPa → SF 2,23; "
          "göbek flanşı ön 155 MPa → SF 3,56; arka 199 MPa → SF 2,77; kollu merkez 94 MPa → SF 4,46. Ayrıntı: out/fea_v3_ozet.json.",
          "Arka göbek flanşı rulman omzu (kötümser mesnet modeli) 283 MPa: 42CrMo4 sertifikasında Rp0,2 ≥ 650 MPa İSTENİR (SF 2,3). "
          "Ön porya 120 mm blok: sertifikadaki Rp0,2 < 360 MPa ise kullanılmaz.",
          "Öneri (maliyet): porya 3 eksene uygun düzlemsel tasarım (v3) ve ayakları ayrı parça kollu merkez ile ham malzeme yaklaşık %60 azalır; bu sürümde değil."]:
    E.append(Paragraph("• " + t, B))
d.build(E)
print("ok")
