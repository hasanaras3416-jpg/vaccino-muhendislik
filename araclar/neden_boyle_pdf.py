"""'Bu parça neden böyle?' — V12 parça parça tasarım gerekçeleri (17 Ara 2026). Kaptanın aracı uçtan uca anlaması için.
Kaynaklar: DEVIR/01, 02, 04, 13 (v11), 14, 15, 16, 17 ve out/*.json. Sayılar bu belgelerden; etiketler [Ölçüm]/[Hesap]/[VARSAYIM]/[Ürün]/[Beyan].
Çalıştır: python3 araclar/neden_boyle_pdf.py → rapor/Vaccino_V12_Neden_Boyle.pdf"""
from pathlib import Path
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import mm
from reportlab.lib import colors
from reportlab.lib.styles import ParagraphStyle
from reportlab.platypus import (BaseDocTemplate, Frame, PageTemplate, Paragraph, Spacer, Image, Table, TableStyle,
                                PageBreak, KeepTogether)
from reportlab.platypus.tableofcontents import TableOfContents
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont

K = Path(__file__).resolve().parents[1]
pdfmetrics.registerFont(TTFont("DV", "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"))
pdfmetrics.registerFont(TTFont("DVB", "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"))
pdfmetrics.registerFontFamily("DV", normal="DV", bold="DVB", italic="DV", boldItalic="DVB")

MAVI = colors.HexColor("#1e3a5f"); GRI = colors.HexColor("#5b6472"); ACIK = colors.HexColor("#eef2f7"); TURUNCU = colors.HexColor("#b45309")
S = dict(
    baslik=ParagraphStyle("b", fontName="DVB", fontSize=22, leading=27, textColor=MAVI, spaceAfter=6),
    alt=ParagraphStyle("a", fontName="DV", fontSize=10.5, leading=14, textColor=GRI),
    h1=ParagraphStyle("h1", fontName="DVB", fontSize=15, leading=19, textColor=MAVI, spaceBefore=4, spaceAfter=5),
    h2=ParagraphStyle("h2", fontName="DVB", fontSize=10.5, leading=13.5, textColor=MAVI, spaceBefore=6, spaceAfter=2),
    p=ParagraphStyle("p", fontName="DV", fontSize=9.3, leading=12.6, spaceAfter=3),
    li=ParagraphStyle("li", fontName="DV", fontSize=9.3, leading=12.6, leftIndent=11, bulletIndent=2, spaceAfter=1.5),
    kucuk=ParagraphStyle("k", fontName="DV", fontSize=7.8, leading=10, textColor=GRI),
    tab=ParagraphStyle("t", fontName="DV", fontSize=8.4, leading=10.6),
    tabb=ParagraphStyle("tb", fontName="DVB", fontSize=8.4, leading=10.6, textColor=colors.white),
    kutu=ParagraphStyle("ku", fontName="DV", fontSize=9, leading=12.2, textColor=colors.HexColor("#7c2d12")),
)

class Belge(BaseDocTemplate):
    def afterFlowable(self, f):
        if isinstance(f, Paragraph) and f.style.name == "h1":
            self.notify("TOCEntry", (0, f.getPlainText(), self.page))

def sayfa(c, d):
    c.saveState(); c.setFont("DV", 7.5); c.setFillColor(GRI)
    c.drawString(18 * mm, 10 * mm, "VACCİNO V12 · Bu parça neden böyle? · OİB VACCİNO · 17.12.2026")
    c.drawRightString(192 * mm, 10 * mm, f"{d.page}"); c.restoreState()

def P(t, st="p"): return Paragraph(t, S[st])
def L(items): return [Paragraph(i, S["li"], bulletText="•") for i in items]
def resim(yol, gen=170, yuk=70):
    y = K / yol
    if not y.exists(): return Spacer(1, 1)
    im = Image(str(y)); r = im.imageWidth / im.imageHeight
    w, h = gen * mm, gen * mm / r
    if h > yuk * mm: h = yuk * mm; w = h * r
    im.drawWidth, im.drawHeight = w, h; im.hAlign = "CENTER"; return im
def tablo(satirlar, gen):
    t = Table([[Paragraph(str(h), S["tabb"]) for h in satirlar[0]]] + [[Paragraph(str(x), S["tab"]) for x in r] for r in satirlar[1:]],
              colWidths=[g * mm for g in gen], repeatRows=1)
    t.setStyle(TableStyle([("BACKGROUND", (0, 0), (-1, 0), MAVI), ("VALIGN", (0, 0), (-1, -1), "TOP"),
                           ("ROWBACKGROUNDS", (0, 1), (-1, -1), [colors.white, ACIK]), ("GRID", (0, 0), (-1, -1), 0.3, colors.HexColor("#c7cfd9")),
                           ("TOPPADDING", (0, 0), (-1, -1), 2.5), ("BOTTOMPADDING", (0, 0), (-1, -1), 2.5)]))
    return t
def dikkat(t):
    k = Table([[Paragraph(t, S["kutu"])]], colWidths=[174 * mm])
    k.setStyle(TableStyle([("BACKGROUND", (0, 0), (-1, -1), colors.HexColor("#fff7ed")), ("BOX", (0, 0), (-1, -1), 0.6, TURUNCU),
                           ("LEFTPADDING", (0, 0), (-1, -1), 6), ("TOPPADDING", (0, 0), (-1, -1), 4), ("BOTTOMPADDING", (0, 0), (-1, -1), 4)]))
    return k

def parca(baslik, gorev, neden, sayilar=None, alternatif=None, acik=None, gorsel=None, yuk=62):
    """Her parça aynı kalıp: ne iş yapar → neden böyle → sayılar → neden başka türlü değil → açık/dikkat."""
    f = [P(baslik, "h1")]
    if gorsel: f += [resim(gorsel, yuk=yuk), Spacer(1, 3)]
    f += [P("Ne iş yapar?", "h2"), P(gorev), P("Neden böyle?", "h2")] + L(neden)
    if sayilar: f += [P("Sayılar", "h2"), tablo([["Büyüklük", "Değer", "Kaynak / etiket"]] + sayilar, [58, 62, 54])]
    if alternatif: f += [P("Neden başka türlü değil?", "h2")] + L(alternatif)
    if acik: f += [Spacer(1, 4), dikkat("<b>Açık / dikkat:</b> " + acik)]
    return f + [PageBreak()]

h = []
# ------------------------------------------------------------------ kapak
h += [Spacer(1, 18 * mm), P("Bu parça neden böyle?", "baslik"),
      P("VACCİNO V12 — parça parça tasarım gerekçeleri", "alt"), Spacer(1, 6),
      P("Shell Eco-marathon 2027 Urban Concept · TEKNOFEST Robotaksi 2027 · 17 Aralık 2026", "alt"), Spacer(1, 8),
      resim("export/vaccino_v12/goruntu/v12_on34.png", gen=170, yuk=85), Spacer(1, 8),
      P("<b>Bu belge ne için?</b> Aracı ezberlemek için değil, her parçanın <i>neden</i> o şekilde, o malzemeden ve o ölçüde olduğunu anlamak için. "
        "Her parça aynı sırayla anlatılıyor: <b>ne iş yapar → neden böyle → sayılar → neden başka türlü değil → açık kalanlar</b>. "
        "Bir parçayı değiştirmeyi düşünürsen önce 'neden başka türlü değil' kısmına bak: oradaki gerekçe bozuluyorsa başka bir yerde bir şey kırılır."),
      P("<b>Etiketler:</b> [Ölçüm] CAD/mesh/FEA'dan ölçülen · [Hesap] el ya da betik hesabı · [VARSAYIM] henüz doğrulanmamış girdi · "
        "[Ürün] katalog verisi · [Beyan] ekipten gelen bilgi. FEA sonuçları doğrusal statik ilk geçiş kontrolüdür, sertifika değildir."),
      P("<b>Koordinatlar:</b> X geriye (ön dingil x 475, arka 2475), Y yukarı (zemin −164), Z sola; mm. Kaynak: depo (`DEVIR/`, `out/`). "
        "Çizimler: `cizim/VACCINO_V12_Cizim_Paketi.pdf`. Test sonuçları: `DEVIR/17_V12_TEST_RAPORU.md`.", "kucuk"),
      PageBreak()]
toc = TableOfContents(); toc.levelStyles = [ParagraphStyle("toc", fontName="DV", fontSize=10, leading=15, leftIndent=4)]
h += [P("İçindekiler", "baslik"), toc, PageBreak()]

# ------------------------------------------------------------------ 0. büyük resim
h += [P("0. Büyük resim: araç neyi optimize ediyor?", "h1"),
      P("Vaccino'daki hemen her karar dört şeyin dengesinden çıkıyor. Bir parçayı anlamak için hangisine hizmet ettiğini bulmak yeterli:"),
      tablo([["Hedef", "Ne demek", "Parçalara etkisi"],
             ["Kural", "SEM 2027 Bölüm I (madde 26, 45–51, 56–57) ve Bölüm IV (otonom)", "Genişlik ≤1300 → iz 1080; dönüş R ≤6 m → kremayer ve kol boyu; 4 disk + tek pedal + rijit ana silindir → fren mimarisi; kask boşluğu ≥50 → kafes düğümleri"],
             ["Verim (Mileage)", "Her kg ve her sürtünme joulemetreden okunuyor", "Alüminyum şase, ince cidarlı borular, sandviç kabuk, dar lastik (95/80 R16), hafif göbek"],
             ["Güven ve dayanım", "1 g'de SF ≥2, 3 g çukurda SF ≥1, 700 N çatı yükünde kalıcı şekil değişimi yok", "Boru çapları, kulak kalınlıkları, kaynak bölgesi (HAZ) payı"],
             ["Gerçek araba görünümü", "Kaptan: \"Bu araba çok güzel olmak zorunda\", GT tarzı, uzun kaput", "Kabuk şekli → şase kabin kafesi içeri alındı (v4), sürücü yatıklığı, tavan yüksekliği"]],
            [30, 60, 84]),
      Spacer(1, 6), P("Yük yolu (her şey buradan anlaşılır)", "h2"),
      P("Yol tekerlekten girer → lastik → jant → göbek ve rulman → <b>porya</b> → rotiller → <b>salıncaklar</b> → salıncak kulakları → <b>şase</b>. "
        "Düşey yükün büyük kısmı alt salıncaktan <b>coilover</b>'a ve oradan şaseye gider. Direksiyon kuvveti <b>rot</b> üzerinden kremayere, "
        "fren torku kaliperden poryaya gelir. Bir parçanın ölçüsü, bu yolda kendisinden geçen kuvvetten çıkar: "
        "o yüzden alt salıncak üst salıncaktan kalın (alt rotil ≈2,3 kN, üst ≈0,5 kN [Hesap])."),
      resim("rapor/plan/cizim/VCN-v12-000_genel.png", yuk=95),
      PageBreak()]

# ------------------------------------------------------------------ parçalar
h += parca("1. Şase (kafes)",
    "Bütün parçaların bağlandığı iskelet ve sürücünün takla koruması. Süspansiyon yüklerini taşır, araç devrilirse sürücünün kaskını korur (madde 26).",
    ["<b>Neden boru kafes?</b> Aynı kütlede monokok ya da levha şaseden çok daha kolay imal edilir, kaynakla okulda/atölyede yapılabilir ve FEM ile kiriş olarak hesaplanabilir. Kafeste borular üçgenler oluşturduğu için yükü eğilme yerine çekme-basma ile taşır; bu da ince borunun yetmesini sağlar.",
     "<b>Neden 6061-T6 alüminyum Ø30×2?</b> Çelikten ≈3 kat hafif; Mileage için her kg önemli. Ø30 çap, 2 mm et: rijitliği (burulma 706 N·m/°) yay roll rijitliğinin ≥3 katı hedefini sağlayan en ince kesit. Daha ince et kaynakta yanma riski taşır.",
     "<b>Neden kabin kafesi içeri ve aşağı alındı (v4)?</b> GT kabuğun içine sığması için: yan borular z ±600 → ±505, çatı düğümleri alçaltıldı. Şase boruları kabuğun iç yüzünden en az 5 mm uzak kalmalı (en küçüğü 10,2 mm).",
     "<b>B paketi çaprazları (D5, D10b, D13):</b> kapıyı açmak için D6 kaldırılınca burulma düştü; bu çaprazlar onu %37 geri kazandırıyor (+1,4 kg).",
     "<b>46h sökülebilir boru (B066, x 2680):</b> 500×400×200 bagaj kutusu bu boru yüzünden giremiyordu. Boru iki flanşla sökülebilir yapıldı; takılıyken kafes yük yolu aynı kalıyor."],
    [["Boru kütlesi", "25,65 kg", "[Hesap] fem_v4"], ["1 g SF", "3,93", "[Hesap] fem_v4, 17 Ara tekrar"], ["3 g çukur SF", "1,31 (x 2150 alt köşe kaynağı)", "[Hesap]"],
     ["700 N çatı (26d) en kötü SF", "1,70", "[Hesap]"], ["Burulma", "706 N·m/° (B066 sökülü 667)", "[Hesap] fem_46h"], ["Kask boşluğu (26b)", "en yakın 93 mm (≥50)", "[Ölçüm] mesh_kural_v12"]],
    ["<b>Çelik (4130/S355):</b> daha kolay kaynak, ama ≈2,5–3 kat ağır. Verim hedefiyle çelişiyor.",
     "<b>Kare profil:</b> kaptanın ilk notundaki '30×30' yazım hatasıydı; yuvarlak boru burulmada daha verimli ve kabuk eğrilerine daha iyi oturuyor.",
     "<b>Plan B (yuvarlatılmış hatlı şase):</b> yalnız alternatif olarak çizildi; bükme gerektiriyor, düğüm sayısı artmıyor ama imalat zorlaşıyor."],
    "3 g çukurda SF 1,31: hedef ≥1 sağlanıyor ama kaynak bölgesi (HAZ) 6061'de dayanımı ≈%40 düşürür. Kritik düğümlere köşebent öneriliyor (yığılmayı ≈%67 azaltıyor). Kaynak yöntemi ve kaynak sonrası ısıl işlem kararı açık.",
    "rapor/plan/foto/sase.png")

h += parca("2. Taban sacı, bölme sacı, akü tepsisi",
    "Taban sacı sürücünün ayağını ve iç donanımı taşır, yoldan gelen taşa/suya karşı kapatır. Bölme sacı sürücü bölmesini motor-akü bölmesinden ayırır (madde 27). Çelik akü tepsisi aküyü taşır.",
    ["<b>Neden 1 mm alüminyum taban?</b> Taşıyıcı değil, örtü: kafes yükü taşıyor, sac yalnız kapatıyor. 1 mm perçinli sac yeterince sert ve hafif.",
     "<b>Neden bölme sacı?</b> Kural: sürücü ile akü/motor arasında yangına ve sıvıya karşı kesintisiz bölme (madde 27).",
     "<b>Neden akü tepsisi çelik?</b> Kural kesintisiz çelik tepsi istiyor (madde 57): akü yanarsa alüminyum erir, çelik tutar."],
    None, None, None, None)

h += parca("3. Ön süspansiyon geometrisi (çift salıncak)",
    "Tekerin yola nasıl bastığını belirler: tümsekte teker yukarı çıkarken açısı (kamber), yönü (toe) ve direksiyon hissi bu noktaların konumundan gelir.",
    ["<b>Neden çift salıncak?</b> Teker yaylanırken kamber ve toe değişimini noktaların yeriyle ayarlayabildiğimiz tek yapı. MacPherson daha basit ama uzun gövde ister; kabuk ve kaput çizgisine sığmıyor.",
     "<b>Neden iz 1080?</b> İz 1160'ta araç 1295 mm genişliğe çıkıyordu (kural ≤1300, pay 5 mm). 1080'e indirildi; dış noktalar +35 mm kaydırıldı, şaseye dokunulmadı.",
     "<b>Neden alt salıncak 230, üst 199 mm (eşit değil)?</b> Üst kısa olunca teker yukarı çıkarken üst kenarı içe çekilir (negatif kamber kazanımı); virajda dış teker yola daha düz basar.",
     "<b>KPI 7,15°, kaster 4°, scrub 6,2 mm:</b> kaster tekerin kendiliğinden düze dönmesini sağlar (otonom sürüşte direksiyon motoruna yardım). Küçük scrub, frende ve tümsekte direksiyona gelen tepkiyi azaltır.",
     "<b>Bump steer ≈0:</b> tümsekte teker kendi kendine dönmemeli; ADC'de düz gidiş ve kontrol için önemli. V12'de ≤0,227° [Hesap]."],
    [["İz / dingil", "1080 / 2000 mm", "madde 45d–e ✓"], ["Amortisör oranı (MR)", "ön 0,372 / arka 0,367", "[Hesap] v5"],
     ["Kamber (±25 mm yaylanma)", "+0,62° / −0,71°", "[Hesap]"], ["Bump steer (V12)", "≤0,227°", "[Hesap] kaz_tri"]],
    ["<b>Daha geniş iz:</b> kural genişliği sınırına çarpıyor.", "<b>Bump steer'i sıfıra tam çekmek:</b> hazır Kaz kremayerinin iç mafsal konumu sabit; 0,23° kabul edildi (hedef 0,15 [VARSAYIM])."],
    None, "rapor/plan/foto/on_kose.png")

h += parca("4. Salıncaklar (alt ve üst)",
    "Poryayı şaseye bağlayan kollar. Alt salıncak düşey yükü coilover'a, yanal ve fren yükünü şaseye taşır; üst salıncak tekerin açısını tutar.",
    ["<b>Neden çelik (E355+N dikişsiz) boru, şase alüminyumken?</b> Salıncak küçük ve çok yüklü; çelik hem daha dayanıklı hem de ince cidarda kaynağı daha güvenilir. Kütle farkı küçük.",
     "<b>Neden alt Ø25×3,5, üst Ø20×2?</b> Alt rotilden ≈2,3 kN, üstten ≈0,5 kN geçiyor (3 g çukur + 0,8 g fren) [Hesap]. Alt salıncakta Ø25×2,5 ile FEA'da SF 1,4–1,8 çıktı; Ø25×3,5'e çıkınca boru SF 2,29 (kaptan kararı B3).",
     "<b>Neden kulak taban köşeleri R5?</b> Keskin iç köşe gerilmeyi yığar (FEA'da tekillik); R5 yuvarlatma bunu dağıtıyor.",
     "<b>Neden GE 10 E küresel yatak salıncak ucunda ve cıvatası kingpin yönünde (v11)?</b> Eski tasarımda cıvata x yönündeydi; direksiyon döndüğünde yatakta 23,5° eğim gerekiyordu ama GE 10 E en çok 12° veriyor. Cıvata kingpin eksenine çevrilince dönüş yatakta eğim istemiyor; yalnız yaylanma ±6–7° istiyor."],
    [["Alt salıncak boru SF (3 g + 0,8 g)", "2,29", "[Ölçüm, FEA] v11 B3"], ["GE 10 E statik SF", "16,3", "[Hesap]"], ["Alt rotil yükü", "2,26 kN", "[Hesap] 17 Ara tekrar"]],
    ["<b>Alüminyum salıncak:</b> daha hafif ama yorulma dayanımı düşük, kaynak bölgesi zayıf; bu yük seviyesinde çelik daha güvenli.",
     "<b>Otomotiv tipi bilyeli rotil:</b> ağır ve büyük; GE 10 E bu boyutta yeterli."],
    "Kulak–taban geçişinde SF ≈1,6 (FEA, kaynak dikişi modelde yok). Kaynak dikişi sürekli olmalı.", "rapor/plan/foto/on_kose_tekerli.png")

h += parca("5. Porya (ön dikme) — 7075 CNC",
    "Tekeri taşıyan, dönen parça. Rulman yuvası, iki rotil çatalı, direksiyon kolu ve kaliper kulağı aynı blokta.",
    ["<b>Neden 7075-T651 alüminyum?</b> Yaysız kütle (yaydan önceki kütle) ne kadar azsa teker yola o kadar iyi basar ve tümsek şaseye o kadar az geçer. 7075 çelik kadar dayanıklıya yakın (akma ≈503 MPa) ama üçte bir ağırlıkta. Kaynak yok, tek parça CNC.",
     "<b>Neden iki plakalı C çatal?</b> Rotil cıvatası (M10) iki plakadan geçince çift kesmede çalışır; tek plakaya göre cıvatadaki gerilme yarıya iner ve plaka eğilmez.",
     "<b>Neden direksiyon kolu 113,9 mm?</b> Hazır Kaz kremayerinin stroku ±40,3 mm. Dış tekerin 19,5°'den fazla dönmesi (R ≤6 m, madde 47) için kol bu stroka göre kısaltıldı. Kol ne kadar kısaysa aynı strokla teker o kadar çok döner.",
     "<b>Neden rot cebi oyulmuş?</b> Rot, yaylanma ve tam dönüşte poryaya değmesin diye; cep gerçek rot doğrultularının hepsine göre açıldı (Rev G: kremayer x 290)."],
    [["Çatal plakaları (FEA, 3 g + 0,8 g fren)", "109 MPa → SF ≈4,6", "[Ölçüm, FEA] 17 Ara, Rev G"], ["Genel tepe", "149 MPa, SF 3,4 (rulman yuvası kenarı)", "[Ölçüm, FEA]"],
     ["Revizyon", "Rev G (V12)", "cizim/gobek_cnc_parcalari.pdf"]],
    ["<b>Çelik kaynaklı porya:</b> ucuz ama ağır (yaysız kütle).", "<b>Daha uzun kol:</b> direksiyon hafifler ama Kaz stroku ile R ≤6 m sağlanmıyor."],
    None, "rapor/plan/foto/gobek.png")

h += parca("6. Göbek, rulman, jant, lastik",
    "Tekeri döndüren ve yükü poryaya aktaran grup.",
    ["<b>Neden Michelin 95/80 R16?</b> SEM Urban Concept için yarış lastiği: dar ve düşük yuvarlanma dirençli. Verim için en önemli tek parça.",
     "<b>Neden alüminyum jant + CNC 5 kollu merkez?</b> Telli bisiklet jantı denendi ama Ackermann geometrisini bozduğu için bırakıldı; 5 kollu merkez porya ve diske yer açıyor.",
     "<b>Neden DAC35720033 çift sıralı rulman?</b> Tek parça, ön yüklü, otomotivde kanıtlanmış; hem eksenel hem radyal yükü taşıyor. Yuvası Ø72.",
     "<b>Göbek saplamaları:</b> fren ve viraj yükünde kayma güvenliği 4,2 [Hesap]."],
    [["Köşe başına yaysız kütle", "≈7,1 kg", "[Hesap]"], ["Saplama kayma güvenliği", "4,2", "[Hesap] gobek_el_hesap"]],
    None, None, None)

h += parca("7. Coilover (yay + amortisör) — DNM RCP2S 190×51",
    "Yay aracın ağırlığını taşır, amortisör sallanmayı söndürür.",
    ["<b>Neden hazır bisiklet (MTB) coilover?</b> Araç hafif (köşe başına ≈45–60 kg yaylanan kütle); bu yük aralığı otomobil değil, dağ bisikleti amortisörlerine denk. Ayarlı, ucuz ve bulunabilir.",
     "<b>Neden yay 550 lb/in (dört köşe)?</b> Salıncak–amortisör oranı (MR ≈0,37) küçük olduğu için tekerde hissedilen sertlik yay sertliğinin ≈0,14 katı. Hedef sürüş frekansı ≈2 Hz idi (öneri ön 350 / arka 475); bu yaylar Türkiye'de bulunamadığı için ürünle gelen 550 lb/in seçildi (19 Ara kaptan kararı). Sertliği önlemek için alt amortisör kulağı pivota yaklaştırıldı (19 Ara, seçenek A): MR 0,297/0,341 ile ≈2,1 Hz.",
     "<b>Neden göz cıvataları coilover eksenine dik (B2)?</b> Coilover yan görünüşte eğik; cıvatalar x ekseninde kalınca gözde arka 17° statik eğim oluşuyordu. Dik yapınca 1,4°'ye indi; göz yatakları zorlanmıyor."],
    [["Sürüş frekansı (550 lb/in)", "ön 2,13 / arka 2,04 Hz (monolitik; sandviç 2,17 / 2,11) — 19 Ara coilover A ile (alt kulak pivota, MR 0,297/0,341)", "[Hesap] kutle_v11, 19 Ara"], ["Statik çökme", "ön 12,5 mm (%24) / arka 15,8 mm (%31)", "[Hesap]"], ["Roll gradyanı", "4,25 °/g", "[Hesap] susp_yukler"], ["Gözde eğim", "ön ≤0,5° / arka ≤1,4°", "[Ölçüm] mafsal_aci"]],
    ["<b>Cane Creek Kitsuma:</b> alternatifti; DNM onaylandı (16 Ara).", "<b>MR'yi büyütmek (alt kulağı dışa almak):</b> denendi, amortisör çok yatıyordu."],
    "DNM göz genişliği ölçülmeli; M10 redüksiyon burcu ürüne göre çizilecek.", None)

h += parca("8. Direksiyon: Kaz kremayeri, rot, rot başları",
    "Simidi çevirmeyi tekerin dönmesine çevirir. Kremayer simit dönüşünü yanal harekete, rot bu hareketi porya koluna iletir.",
    ["<b>Neden hazır kremayer (Kaz ETG-0215)?</b> Kendimiz yapmak dişli ve gövde imalatı demek; kaptan kararıyla hazır alındı (13 Ara). Kaz, Pegasus'a göre daha uzun stroklu (82,6 mm) ve rotla fren diskinin temasını vermiyor.",
     "<b>Neden iç mafsal x 290 (V12)?</b> 7\" disk gelince tam iç kilitte disk Ø14 rota değiyordu (216 mm³). Kremayer 40 mm öne alındı; rot diskten ≈3,4 mm uzaklaştı ve R 5,88 m'ye çıktı (hâlâ ≤6 m).",
     "<b>Neden rot gözü tam TRo'da ve konik ara burç (B1)?</b> Göz 13 mm aşağıdaydı; tümsekte toe ±0,6° değişiyordu. Göz kinematik noktaya taşınınca ±0,001°'ye indi. Konik ara burç (42CrMo4) rot başının büyük açıyla dönmesine yer açıyor.",
     "<b>Neden rot Ø14, boy 271,8?</b> Uzunluk iki mafsal noktası arasından gelir (pim–göz 348,5 − uçlar). Euler burkulma yükü ≈31 kN [Hesap]; rot kuvveti en çok ≈160 N, yani burkulma payı çok büyük. Çap burkulmadan değil, rot başı dişi (M10) ve rijitlikten geliyor.",
     "<b>Neden iç uçta QA1 GMR4T + 1/4-28 ↔ M10 sol adaptör?</b> Kaz çatalı 1/4\" pimli; rot M10. Adaptör ikisini bağlıyor, sol diş ile rot çevrilerek toe ayarı yapılıyor."],
    [["Dönüş yarıçapı (madde 47)", "5,88 m (≤6)", "[Hesap] V12"], ["Dış / iç teker", "19,87° / 20,81°", "[Hesap]"], ["Ackermann", "%21,9", "[Hesap]"],
     ["Kremayer kuvveti", "96 N park / 118 N 0,5 g", "[Hesap]"], ["Simitte kuvvet", "≈11 N", "[Hesap]"]],
    ["<b>Kremayeri x 330'da bırakıp disk küçültmek:</b> 7\" disk onaylı üründü, fren payını korumak için kremayer taşındı.",
     "<b>Ackermann'ı yüksek tutmak (%45):</b> x 290'da düştü; düşük hızda iç teker biraz sürtünür, Mileage'ta yuvarlanma direnci ihmal edilebilir artar. Sürüş testinde değerlendirilecek."],
    "SIKAC 10 M'nin 13° eğim sınırı ve 23 mm dış uç payı ürünle teyit edilmeli; Kaz gövde çapı Ø38 [VARSAYIM].", "rapor/plan/foto/direksiyon.png")

h += parca("9. Kremayer braketi (VCN-v12-430) ve direksiyon kolonu",
    "Kremayeri şasenin D10a taban borusuna bağlar; kolon simidi kremayerin pinyonuna bağlar.",
    ["<b>Neden kelepçe halkası + ayak?</b> Kremayer gövdesi yuvarlak (Ø38); 2×M6 ile sıkılan halka gövdeyi sökülebilir tutar, ayak alüminyum taban borusuna TIG kaynaklı.",
     "<b>Neden 6061-T6?</b> Şaseyle aynı malzeme: alüminyuma alüminyum kaynak. Yük küçük (z yönünde ≤300 N), gerilme ≈9 MPa [Hesap]; parça rijitlik için o boyutta.",
     "<b>Neden pinyon ekseni kardana bakıyor (V12)?</b> Simit kolonu ortadan geliyor; tek kardan mafsalla ≈18° açıyla pinyona bağlanıyor. Tek mafsal küçük açıda düzgün döner; büyük açıda simit dönüşü dalgalanır.",
     "<b>Otonom sürüş için (madde 32d):</b> step motor kolona kayış ve elektromanyetik kavramayla bağlı; enerji kesilince kavrama açılır, sürücü elle sürer."],
    None, None, "Kaz gövde çapı ürünle teyit edilince halka çapı kesinleşir.", None)

h += parca("10. Fren sistemi",
    "Aracı durdurur. Kural: 4 diskli hidrolik, tek pedal, pedal ana silindiri rijit sürmeli (madde 51); otonom modda da fren yapılabilmeli.",
    ["<b>Neden iki ana silindir (MC1 pedal, MC2 motorlu)?</b> Brake-by-wire 2027'de yasak: pedal hidroliği doğrudan sürmeli (MC1). Otonom fren için ayrı motorlu silindir (MC2) var. İki hat <b>mekik valfte</b> birleşiyor: hangisinin basıncı yüksekse o frenliyor; biri arızalanırsa diğeri çalışıyor.",
     "<b>Neden ikisi de tandem 7/8\" (Wilwood 260-14957)?</b> Kural en çok 2 ana silindire izin veriyor; ön ve arka devreyi ayırmak (biri patlarsa diğeri çalışsın) için her biri tandem olmalı. 7/8\" en küçük tandem çap: aynı ayak kuvvetiyle en yüksek basınç.",
     "<b>Neden PS-1 kaliper ×4 aynı çap ve 7\" disk?</b> Ticari ürün şartı (51c). Dördü aynı çap: yedek parça ve basitlik. 7\" (Ø177,8×4,76) disk, kaliperin istediği disk kalınlığına ve fren torkuna uygun.",
     "<b>Neden arka devrede oransal valf (260-8419)?</b> Frende ağırlık öne kayar; arka tekerler önce kilitlenirse araç savrulur. Valf arka basıncı kısarak önce önün kilitlenmesini sağlıyor (ilk kilit ön, 0,881 g).",
     "<b>Neden pedal oranı 5,5:1 (14 Ara)?</b> 0,8 g için gereken basıncı makul ayak kuvvetiyle (≈292 N) vermek için.",
     "<b>Neden arka hat kabin tabanının altından?</b> Kaptanın isteği (Rev D): kabin içinde hat yok, sürücü güvenliği."],
    [["Tasarım yavaşlaması", "0,8 g", "hedef"], ["Ayak kuvveti @0,8 g", "≈292 N", "[Hesap] 16 Ara"], ["İlk kilit", "ön, 0,881 g", "[Hesap]"],
     ["En yakın hat–boru", "2,6 mm", "[Ölçüm] 17 Ara"]],
    ["<b>ABS pompası ile otonom fren:</b> kurala aykırı bulundu, elendi.", "<b>Kablolu (brake-by-wire) pedal:</b> 2027'de yasak."],
    "MC2 braketi (VCN-v12-440): silindir yalnız beşik çentiğinde oturuyor, flanşı bir plakaya cıvatalı değil. Eksenel itmeyi (≈1,8 kN) taşıyacak flanş plakası gerekli; aktüatör belli olunca eklenecek. MC2 aktüatörü ve organizatör cevabı açık. Valf eğrisi ürün verisiyle teyit edilmeli.",
    "rapor/plan/foto/fren.png")

h += parca("11. Arka tahrik: motor–diferansiyel ve aks milleri",
    "Aracı yürütür. 48 V 1000 W motor diferansiyelle birlikte tek ünite; iki aks mili tekerlere gider.",
    ["<b>Neden hazır motor + diferansiyel ünitesi?</b> Motor, redüktör ve diferansiyel tek kutuda: imalat ve hizalama yok, viraj içinde iki teker farklı hızda dönebiliyor.",
     "<b>Neden iki kardanlı ve kayar ara milli aks?</b> Teker yaylanınca motor ile teker arasındaki uzaklık değişiyor (±1–2 mm) ve açı oluşuyor; kayar mil boyu, kardanlar açıyı alıyor.",
     "<b>Açılar küçük (≤4,2°):</b> kardanlar küçük açıda verimli ve düzgün döner; Mileage için kayıp az.",
     "<b>Ünitedeki mekanik fren sökülüyor:</b> kural (madde 51) 4 diskli hidrolik istiyor; fazlası ağırlık."],
    [["Mil başına nominal tork", "10,6 N·m", "[Hesap] aks_mili"], ["Kardan açısı (±25 mm)", "≤4,2°", "[Hesap] 17 Ara"], ["Hız @450 dev/dk", "42,4 km/h", "[Hesap]"]],
    None, "Motor delik çemberi (PCD) ölçülmedi; asma plakası (VCN-v8-510) taslak.", "rapor/plan/foto/arka_tahrik.png")

h += parca("12. Akü ve BMS",
    "Enerji deposu. Kural: en çok 60 V, ≤1000 Wh, tek paket, tek (+) ve (−) çıkış, BMS paketin içinde (madde 56–57).",
    ["<b>Neden 15s3p LiFePO₄ (HDA 32700)?</b> LFP hücre 3,65 V'ta doluyor: 15 seri ≈54,75 V (≤60 V ✓), 3 paralel ≈864 Wh (≤1000 ✓). LFP termal olarak daha güvenli.",
     "<b>Neden BMS paketin içinde?</b> Kural; hücre dengeleme ve aşırı akımda kendiliğinden ayırma yapmalı.",
     "<b>Neden çelik tepsi, sürücünün arkasında?</b> Kural çelik tepsi istiyor; ağırlık merkezini alçak ve dingiller arasında tutuyor."],
    None, None, "Kaptan: BMS akünün içinde hazır gelecek. Fotoğraftaki JK BMS 8S, belgedeki 15s ile uyuşmuyor; teyit gerekli.", None)

h += parca("13. Koltuk, 5 noktalı kemer ve kemer kulakları",
    "Sürücüyü yerinde tutar; çarpışma ya da devrilmede sürücüyü şaseye bağlar.",
    ["<b>Neden PFD koltuk?</b> Ekibin gönderdiği iki modelden en uygun oturuşu veren; önceki kendi denemelerimiz 'kaydırak gibi' bulunup reddedildi. Sırt ≈48° yatık: tavanı alçak tutmak ve kaskı çatıdan ≥50 mm uzak tutmak için.",
     "<b>Neden 5 noktalı kemer?</b> Kural ve yarış güvenliği: iki omuz, iki bel, bir bacak arası.",
     "<b>Neden kulak 6 mm + 3 mm takviye (A2)?</b> Kural yükü 200 N'de SF 51; ama gerçek çarpışmada (≈10 kN mertebesi) eski 5 mm kulak kopuyordu (SF 0,6). Takviye levhası boruyu sarıp kaynağı uzatıyor: 10 kN'de akma SF 1,02, kopma SF 1,63."],
    [["10 kN'de akma / kopma SF", "1,02 / 1,63", "[Hesap] kemer_kulagi_v11"], ["Kural yükü 200 N", "SF 51", "[Hesap]"]],
    None, "Koltuk kesinleşmedi. Omuz kulakları B102 borusuyla 192 mm³ çakışıyor (B-rep); koltuk seçilince kulak konumu birlikte çözülecek (VCN-v12-450/451).",
    "rapor/plan/foto/koltuk_kemer.png")

h += parca("14. Dış kabuk (karbon fiber)",
    "Aracı örter, havayı yönetir ve aracın kimliğini taşır. Taşıyıcı değil: yükü şase taşıyor.",
    ["<b>Neden GT tarzı, damla değil?</b> Kaptan: \"Biz gerçek bir araba yapmak istiyoruz.\" Çoğu Shell aracı damla formunda; Vaccino uzun kaputlu, sportif ve karakterli olmalı. Aerodinamikte bir miktar bedel ödendiği biliniyor.",
     "<b>Neden birden çok kalıp?</b> Gerçek araba gibi kapı, kaput, clamshell'ler ayrı; bakım için açılabiliyor, üretim Konya'da.",
     "<b>Neden sandviç laminat?</b> 3 mm monolitik kabuk 46 kg; büyük panellerde 2×0,6 mm karbon + 4 mm köpük ≈33 kg ve daha rijit. Mileage için 13 kg fark büyük.",
     "<b>Neden 1222 mm genişlik?</b> Kural 1200–1300; kaptan pay istiyor. Lastik dışı z ≈587, kabuk dış yüzü ±608–613.",
     "<b>V12'de değişti mi?</b> Hayır. Kabuk 12 Ara'dan beri aynı; V12 STEP'inde kabuk dosyaları v11'den aynen."],
    [["Boyut", "3239,6 × 1222 × 1210 mm", "[Ölçüm] mesh_kural_v12"], ["Kabuk kütlesi", "≈33 kg sandviç / 46 kg monolitik", "[Hesap]"], ["Yerden yükseklik", "114 mm (≥100)", "[Ölçüm]"]],
    None, None, "export/vaccino_v12/goruntu/v12_yan.png")

h += parca("15. Kapı, menteşe, bagaj (46h)",
    "Sürücünün girip çıkması (kapı ≥500×800, madde 46d) ve 500×400×200 bagaj (madde 46h).",
    ["<b>Neden menteşe x 1150, kilit x 2150 dikmesinde?</b> Bu iki dikme kafesin ana halkaları; menteşe ve kilit yükünü doğrudan taşıyorlar.",
     "<b>Neden D6 kaldırıldı, D16 eklendi?</b> D6 kapı açıklığını kesiyordu; D16 ayak yanında aynı çaprazlığı veriyor.",
     "<b>Neden bagaj kabı 1 mm AL5754?</b> Kural taban ve yan duvar istiyor; 5754 bükülebilir ve korozyona dayanıklı. Bagaja yukarıdan erişim için B066 sökülebilir."],
    [["Kapı şablonu", "yatay, şaseye 73 mm pay", "[Ölçüm] mesh_kural_v12"]], None, None, None)

h += parca("16. Sensörler ve otonom donanım (kısa)",
    "LiDAR, kamera, ayna kameraları, sensör tacı; ADC ve Robotaksi için.",
    ["<b>Neden sensör tacı çatıda?</b> En geniş görüş ve kabuğa en az delik; LiDAR araç yüksekliğine dahil ve 1300 sınırının altında (1210).",
     "<b>Neden ayna kameraları?</b> Kural ayna istiyor; kamera hem ayna işlevi hem otonom için görüntü veriyor."],
    None, None, None, None)

# ------------------------------------------------------------------ sözlük
h += [P("17. Küçük sözlük", "h1"),
      tablo([["Terim", "Anlamı (bu araçta neden önemli)"],
             ["SF (güvenlik faktörü)", "Malzemenin akma dayanımı / hesaplanan gerilme. 2 → parça yükün iki katına kadar kalıcı şekil almaz."],
             ["HAZ", "Kaynak etkisindeki bölge. 6061-T6'da dayanım ≈%40 düşer; kaynaklı alüminyum parçalarda asıl sınır budur."],
             ["Yaysız kütle", "Yayın altında kalan kütle (teker, porya, fren). Az olursa teker yola daha iyi basar."],
             ["MR (amortisör oranı)", "Teker 1 mm çıkınca amortisörün kaç mm kısaldığı. 0,37 → teker yay sertliğinin ≈0,14 katını hisseder."],
             ["Kamber / toe", "Tekerin önden bakınca eğimi / üstten bakınca içe-dışa dönüklüğü."],
             ["Bump steer", "Tümsekte tekerin direksiyon çevrilmeden kendi kendine dönmesi. Otonom düz gidiş için sıfıra yakın olmalı."],
             ["KPI, kaster, scrub", "Direksiyon ekseninin yandan ve önden eğimi ve yola değdiği noktanın teker merkezine uzaklığı: direksiyon hissini ve düze dönmeyi belirler."],
             ["Ackermann", "Dönüşte iç tekerin dıştan fazla dönmesi; %100 = ideal. Düşük hızda iç tekerin sürtünmesini azaltır."],
             ["Kingpin", "Tekerin direksiyonla döndüğü eksen (iki rotilden geçen çizgi)."],
             ["Rotil / rot başı", "Küresel mafsal: iki parça arasında hem dönmeye hem açılanmaya izin verir."],
             ["Mekik valf", "İki fren hattından basıncı yüksek olanı geçiren valf (pedal veya otonom)."],
             ["Oransal valf", "Arka fren basıncını kısarak önce ön tekerlerin kilitlenmesini sağlar (kararlılık)."]],
            [38, 136]),
      Spacer(1, 8),
      P("Bu belge depo belgelerinden derlendi; bir sayı ile STEP veya güncel `out/` dosyası çelişirse onlar geçerlidir. "
        "Değiştirmek istediğin bir parça olursa 'neden başka türlü değil' maddesini bizimle birlikte tartalım.", "kucuk")]

out = K / "rapor" / "Vaccino_V12_Neden_Boyle.pdf"
d = Belge(str(out), pagesize=A4, leftMargin=18 * mm, rightMargin=18 * mm, topMargin=16 * mm, bottomMargin=16 * mm,
          title="VACCİNO V12 — Bu parça neden böyle?", author="OİB VACCİNO")
d.addPageTemplates([PageTemplate(id="s", frames=[Frame(d.leftMargin, d.bottomMargin, d.width, d.height, id="f")], onPage=sayfa)])
d.multiBuild(h)
print(out)
