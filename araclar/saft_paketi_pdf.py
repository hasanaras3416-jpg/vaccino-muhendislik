"""Arka aks mili (şaft) sipariş paketi — tek PDF (19 Ara 2026). Şaftçıya/torna atölyesine verilecek her şey:
kapak + iş özeti, parça listesi (BOM), malzeme/ısıl işlem/tolerans, kama (DIN ISO 14) ve pim notları, kontrol listesi, atölyeye sorular,
Bursa atölye adayları; ardından montaj paftası, parça paftaları (P4, P6, P7, P8 Rev C), mafsal paftası, tahrik hattı görüntüleri.
STEP dosyaları PDF'in içine ek (attachment) olarak gömülür.
Çalıştır: python3 araclar/saft_paketi_pdf.py → cizim/Aks_Mili_Siparis_Paketi.pdf"""
import io, json
from pathlib import Path
from pypdf import PdfReader, PdfWriter
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import mm
from reportlab.lib import colors
from reportlab.lib.styles import ParagraphStyle
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, PageBreak, Image
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont

K = Path(__file__).resolve().parents[1]
pdfmetrics.registerFont(TTFont("DV", "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"))
pdfmetrics.registerFont(TTFont("DVB", "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"))
pdfmetrics.registerFontFamily("DV", normal="DV", bold="DVB", italic="DV", boldItalic="DVB")
MAVI = colors.HexColor("#1e3a5f"); GRI = colors.HexColor("#5b6472")
S = dict(b=ParagraphStyle("b", fontName="DVB", fontSize=20, leading=25, textColor=MAVI, spaceAfter=4),
         a=ParagraphStyle("a", fontName="DV", fontSize=10, leading=13, textColor=GRI),
         h=ParagraphStyle("h", fontName="DVB", fontSize=12.5, leading=16, textColor=MAVI, spaceBefore=8, spaceAfter=3),
         p=ParagraphStyle("p", fontName="DV", fontSize=9, leading=12, spaceAfter=2),
         t=ParagraphStyle("t", fontName="DV", fontSize=8, leading=10), tb=ParagraphStyle("tb", fontName="DVB", fontSize=8, leading=10, textColor=colors.white),
         k=ParagraphStyle("k", fontName="DV", fontSize=7.5, leading=9.5, textColor=GRI))
P = lambda t, s="p": Paragraph(t, S[s])
def L(xs): return [Paragraph(x, S["p"], bulletText="•") for x in xs]
def tablo(rows, w):
    t = Table([[Paragraph(str(c), S["tb"]) for c in rows[0]]] + [[Paragraph(str(c), S["t"]) for c in r] for r in rows[1:]], colWidths=[x * mm for x in w], repeatRows=1)
    t.setStyle(TableStyle([("BACKGROUND", (0, 0), (-1, 0), MAVI), ("GRID", (0, 0), (-1, -1), 0.3, colors.HexColor("#c7cfd9")),
                           ("ROWBACKGROUNDS", (0, 1), (-1, -1), [colors.white, colors.HexColor("#eef2f7")]), ("VALIGN", (0, 0), (-1, -1), "TOP")]))
    return t

KIN = json.loads((K / "out/aks_mili_v12.json").read_text())
V2 = json.loads((K / "out/aks_mili_v2.json").read_text())
h = [P("Arka aks mili (şaft) sipariş paketi", "b"),
     P("VACCİNO — OİB VACCİNO takımı · Shell Eco-marathon 2027 Urban Concept · 19.12.2026 · Rev C", "a"), Spacer(1, 6),
     P("İş özeti", "h"),
     P("Elektrikli aracımızın arka tahriki: diferansiyel çıkışından tekerleğe giden <b>iki aks mili</b> (sol + sağ, birbirinin aynısı). "
       "Her mil: iç saplama (P4) – kardan mafsal – kayar kamalı ara mil (P6) – kayar kovan (P7) – kardan mafsal – dış saplama (P8). "
       "Sizden istenen: <b>P6, P7, P8 imalatı</b> (+1 yedek takım), <b>P4'ün orijinal aks milinden kesilip işlenmesi</b> ve <b>mafsal pim deliklerinin mafsalla birlikte delinmesi</b>. "
       "Kardan mafsalları ve orijinal aks milini biz getiriyoruz."),
     P("Çalışma koşulu", "h"),
     tablo([["Büyüklük", "Değer", "Not"],
            ["Devir", "en çok 450 dev/dk (sürekli)", "motor + diferansiyel çıkışı [Beyan]"],
            ["Tork (mil başına)", "nominal 10,6 N·m · motor tepe 32 N·m · tasarım (teker kayma sınırı) 149 N·m", "[Hesap] out/aks_mili_v2.json"],
            ["Mafsal açısı", f"en çok {KIN['maks_aci_derece']:.2f}° (yaylanma ±25 mm)", "[Hesap] out/aks_mili_v12.json"],
            ["Kayar kama dalması", f"{KIN['dalma_araligi_mm'][0]:+.2f} … {KIN['dalma_araligi_mm'][1]:+.2f} mm (kama temas boyu 60, pay ±10)", "[Hesap]"],
            ["Mafsal merkezleri arası", f"{KIN['mafsal_merkezleri_arasi_mm']:.0f} mm (statik)", "araç ölçüsü, iz 1080"],
            ["Emniyet", f"kama kökü SF {V2['SF_akma_kayma_siniri']:.2f} (149 N·m'de akma) · yorulma SF ≈3,4 · kritik devir {V2['kritik_devir_rpm']:,} dev/dk".replace(",", "."), "[Hesap]"]],
           [38, 88, 50]),
     P("Parça listesi (araç başına; parantezde yedek)", "h"),
     tablo([["Kod", "Parça", "Adet", "Malzeme / ham parça", "İşlem"],
            ["VAC-TAH-P4", "İç saplama, Ø20 h7 × 58", "2", "Orijinal aks milinden (biz getiriyoruz)", "Kesme, Ø20 h7 torna, Ø6 H8 pim deliği (mafsalla). <b>Kaynak yok</b> (ıslahlı mil)"],
            ["VAC-TAH-P6", "Kayar kamalı ara mil, Ø20 × 232, ucunda DIN ISO 14 6×16×20 dış kama 90 mm", "2 (+1)", "42CrMo4 +QT çubuk Ø25 × 240 (28–32 HRC)", "Torna, kama freze/azdırma, Ra 0,8; Ø6 H8 pim (mafsalla)"],
            ["VAC-TAH-P7", "Kayar kovan, Ø32 × 117, iç kama DIN ISO 14 6×16×20 boy 90", "2 (+1)", "42CrMo4 +QT çubuk Ø36 × 125", "Torna, iç kama broş / tel erozyon, 1×30° pah; Ø6 H8 pim"],
            ["VAC-TAH-P8", "Dış saplama, Ø44 yaka, DIN ISO 14 6×23×28 kama 25 mm, Ø22 h11 gövde, M20×1,5-6g uç", "2 (+1)", "42CrMo4 +QT çubuk Ø50 × 170", "Torna, kama freze, diş, 3×Ø6 H8 pim (r 23), Ø4 kopilya; Ø6 H8 pim (mafsalla)"],
            ["P9", "Taçlı somun M20×1,5 DIN 935 + kopilya Ø4", "2 (+1)", "8 sınıfı, çinko", "Satın alma (standart)"],
            ["P13", "Pim ISO 8734 Ø6×14 (disk taşıyıcı)", "6 (+3)", "Sertleştirilmiş", "Satın alma"],
            ["—", "Mafsal pimi Ø6 (ISO 8734 Ø6×45, mafsal boyu kadar)", "8 (+4)", "Sertleştirilmiş", "Satın alma; boy mafsal gelince"],
            ["P5", "Kardan mafsal DIN 808 tekli iğneli, delik 20 (norelem 23406-20082)", "4 (+2)", "Satın alma (bizde)", "Atölyeye mil ile birlikte delinmek üzere verilir"]],
           [22, 52, 15, 40, 47]),
     P("Kritik ölçü ve kurallar", "h")] + L([
        "Mafsal uçları <b>Ø20 h7</b> (mafsal deliği Ø20 H7). Pim delikleri <b>Ø6 H8</b>, mafsal takılıyken <b>birlikte delinir/raybalanır</b>; uçtan 10 mm [VARSAYIM: mafsal göbek derinliği ≥25, ürün gelince teyit].",
        "<b>Kayar kama P6/P7:</b> DIN ISO 14 düz yanlı 6×16×20 (6 diş, iç Ø16, dış Ø20, diş 4 mm). Kayar geçme: P6 dış kama 90 mm, P7 iç kama 90 mm; elle itilince <b>±10 mm boşluksuz ve sıkışmadan</b> kaymalı. MoS2 gres.",
        "<b>P8 kaması:</b> DIN ISO 14 6×23×28, boy 25 (z 450–475) — göbek flanşı VAC-GBK-FL-R iç kamasıyla eşleşir. <b>Flanşı yapan atölyeyle aynı mastar</b> kullanılmalı (ideal: P8 ve flanş aynı yerde).",
        "<b>Malzeme:</b> 42CrMo4 +QT çubuk, EN 10204 3.1 sertifikalı; işlemeden sonra ısıl işlem <b>yok</b> (çubuk ıslahlı gelir). Kaynak <b>yasak</b>.",
        "Genel tolerans ISO 2768-m. Kesişim kenarları 0,5×45° pah, keskin köşe yok (kama kökü R ≥0,4).",
        "İki mafsalın çatalları <b>aynı fazda</b> takılır (ara milin iki ucundaki çatallar aynı düzlemde) — pim deliklerini bu duruma göre delin.",
        "Kaplama: siyah oksit ya da yağ; kama ve Ø20 yüzeyleri kaplamasız."]) + [
     P("Teslimde kontrol", "h")] + L([
        "Ø20 h7 uçlar mafsala elle, boşluksuz girer. P6 P7'nin içinde ±10 mm serbest kayar, dönme boşluğu hissedilmez.",
        "P8 kaması flanş mastarına (ya da flanşın kendisine) girer. M20×1,5 taçlı somun elle döner, kopilya deliği somun yarığına denk gelir.",
        "Ölçü raporu (Ø20 h7, kama ölçüleri, boylar) ve malzeme sertifikası istenir."]) + [
     P("Atölyeye sorulacaklar", "h")] + L([
        "İç kamayı (P7, 6×16×20) broşla mı tel erozyonla mı yaparsınız; elinizde bu ölçüde broş var mı?",
        "Dış kamayı (P6, P8) azdırma mı freze mi; bölme aparatınız var mı?",
        "42CrMo4 +QT sertifikalı çubuğu siz mi temin edersiniz? Fiyat ve termin (2 takım + 1 yedek)?",
        "Mafsalla birlikte pim delmeyi yapabilir misiniz (fikstür)? Göbek flanşını da (VAC-GBK-FL-R) yapabilir misiniz?"]) + [
     P("Dosyalar ve ekler", "h"),
     P("Bu PDF'in içinde (PDF okuyucuda ataç / ekler simgesi) parçaların STEP dosyaları vardır: VAC-TAH-P4, P6, P7, P8 (mm, z ekseni mil ekseni). "
       "<b>STEP'te kama dişleri modellenmemiştir</b> (Ø20 silindir); kama ölçüleri resim ve DIN ISO 14'e göredir. Ölçü çelişirse <b>resim geçerlidir</b>.", "p"),
     PageBreak(),
     P("Bursa'da gidilecek yerler (aday listesi)", "h"),
     P("İnternetten derlendi; kapasiteler firmaların kendi beyanıdır, doğrulanmadı. Telefonla teyit edip resimle teklif isteyin. "
       "Konum: Beşevler / Üçevler Küçük Sanayi Sitesi (Nilüfer) ve Osmangazi Küçük Sanayi; ısıl işlem Bursa OSB.", "p"),
     tablo([["Firma", "Yer", "Neden", "Kaynak"],
            ["DBS CNC", "Üçevler, Bursa Küçük Sanayi Sitesi (Nilüfer)", "CNC torna Ø1–270, freze, dişli imalatı, yivli mil örnekleri", "dbscnc.com"],
            ["Güvensan Makina", "Bursa", "Dişli kama açma, frezeleme, broşlama (iç kama P7 için)", "guvensanmakina.com.tr"],
            ["Ceyan Makina", "Nilüfer", "Dişli imalatı, CNC torna/freze, diş açma", "ceyanmakina.com"],
            ["RHM Makina", "(konum doğrulanmadı)", "İç/dış kama kanalı açma", "rhmmakina.com.tr"],
            ["Bursa CNC Torna", "Nilüfer Çamlıca", "Mil, burç, flanş; 5 eksen (göbek flanşı da)", "bursacnctorna.com"],
            ["Onur Torna-Freze", "Küçük Sanayi Sitesi 4. Blok No:19-21-23", "Klasik torna-freze; tel 0224 586 01 33 (foursquare)", "foursquare"],
            ["Yılşen Makine", "Beşevler Küçük Sanayi Sitesi 79. Blok No:68, Nilüfer", "Torna-freze, makine imalatı", "yilsenmakine.com"],
            ["Önerler Isıl İşlem", "Bursa OSB Turuncu Cad. No:12, Nilüfer", "Gerekirse ısıl işlem / indüksiyon (çubuk +QT alınırsa gerek yok)", "kariyer.net profili"]],
           [32, 50, 62, 32]),
     Spacer(1, 6),
     P("Kardan mili uzmanı (Uzman Kardan) Konya Ketenci Sanayi'de; Bursa'da kardan mili adresi bulunamadı. Bizim parçalar kardan mili değil, mafsallı aks mili: torna + kama atölyesi yeterli.", "k"),
     P("Önerilen sıra: 1) DBS CNC veya Ceyan'a resimle git (P6, P8 dış kama + torna). 2) İç kamayı (P7) yapamıyorlarsa Güvensan'a broş/tel erozyon için sor. 3) P8 ile flanşı aynı yere yaptır ya da mastar ver.", "p"),
     PageBreak(),
     P("Tahrik hattı (CAD görüntüsü, sol taraf)", "h"),
     Image(str(K / "rapor/tahrik_hat/tahrik_hat_1_izometrik.png"), width=180 * mm, height=112 * mm),
     Image(str(K / "rapor/tahrik_hat/tahrik_hat_4_kesit_ustten.png"), width=180 * mm, height=112 * mm),
     ]

buf = io.BytesIO()
SimpleDocTemplate(buf, pagesize=A4, leftMargin=15 * mm, rightMargin=15 * mm, topMargin=14 * mm, bottomMargin=14 * mm,
                  title="Arka aks mili sipariş paketi", author="OİB VACCİNO").build(h)
w = PdfWriter(); w.append(PdfReader(buf))
def ekle(yol, sayfalar=None, imi=None):
    r = PdfReader(str(K / yol)); n0 = len(w.pages)
    for i in (sayfalar if sayfalar is not None else range(len(r.pages))): w.add_page(r.pages[i])
    if imi: w.add_outline_item(imi, n0)
w.add_outline_item("Kapak, parça listesi, kurallar", 0)
ekle("rapor/plan/cizim/VCN-v12-500_arka_tahrik_montaji.pdf", imi="VCN-v12-500 Tahrik montajı")
r = PdfReader(str(K / "cizim/tahrik_parcalari.pdf"))
for i, ad in zip(range(2, 6), ("P4 iç saplama", "P6 kayar ara mil", "P7 kayar kovan", "P8 dış saplama")):
    w.add_page(r.pages[i]); w.add_outline_item(f"VAC-TAH-{ad}", len(w.pages) - 1)
ekle("rapor/plan/cizim/VCN-v12-505_kardan_mafsal.pdf", imi="VCN-v12-505 Kardan mafsal")
for f in sorted((K / "export/aks_mili").glob("*.step")): w.add_attachment(f.name, f.read_bytes())
w.add_metadata({"/Title": "VACCINO arka aks mili siparis paketi Rev C", "/Author": "OIB VACCINO"})
out = K / "cizim/Aks_Mili_Siparis_Paketi.pdf"; w.write(str(out)); print(out, len(w.pages), "sayfa")
