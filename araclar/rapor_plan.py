"""Vaccino 2026–2027 Sezon Planlama Raporu (bütün departmanlar). Her başlık: ÖZET kutusu + DETAYLI bölüm.
Çalıştır: python3 araclar/rapor_plan.py  →  rapor/plan/Vaccino_Sezon_Planlama_Raporu.pdf"""
import sys, json
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from rapor_ortak import *
import rapor_plan_sekil as SK

R = ROOT
V9, V8 = R / "tasarim/gt3d/render/v10", R / "tasarim/gt3d/render/v8"   # Rev B: kabuk görselleri son tasarım (v10)
PS = R / "rapor/plan/sekil"
SU, S2, OU, EL = R / "rapor/sunum", R / "rapor/sekil_v2", R / "out", R / "elektrik"
FO = R / "rapor/plan/foto"          # Rev A (v8) render'ları; Rev B'de yalnız web sitesi ekran görüntüleri buradan
MK = R / "rapor/v12_mekanik"        # Rev B: V12 renkli kabuksuz render'lar (araclar/v12_mekanik_render.py)
RS = R / "robotaksi/sekil"          # Rev B: V12 hesap şekilleri (robotaksi/sekil_v12.py)
V12G = R / "export/vaccino_v12/goruntu"
CZ = R / "rapor/plan/cizim"         # en son STEP'ten teknik resimler: araclar/teknik_resim_v8.py

META = dict(baslik="Sezon Planlama Raporu 2026–2027",
            alt="Vaccino · Shell Eco-marathon 2027 (Urban Concept, ADC + Mileage) ve TEKNOFEST Robotaksi 2027 — "
                "bütün departmanların hedefleri, hesapları, takvimi, malzeme listeleri, test ve risk planı",
            no="VCN-PLN-001", rev="C", tarih="22 Aralık 2026")
ONAY = [["Hazırlayan", "OİB VACCİNO mekanik · elektronik · yazılım", "07.12.2026", ""], ["Kontrol", "Takım kaptanı", "", ""],
        ["Onay", "Hasan Aras Aslan · Takım Kaptanı", "", ""]]
REV = [["A", "07.12.2026", "İlk yayın: sezon planı, departman planları, takvim, malzeme listeleri, riskler"],
       ["B", "22.12.2026", "V12 görselleri ve teknik resimleri, Bölüm 0.1 V12 güncel durum; bölüm metinleri Rev A planıdır"],
       ["C", "22.12.2026", "Sunum sürümü: az yazı, büyük başlık ve görsel; ölçüler–şartname, çelik–alüminyum, fren şeması; teknik resimler ilgili bölümlerde; kararlar öne çıkarıldı"]]
DAG = [["Okul idaresi", "Planın onayı, kaynak ve izin talepleri"], ["Takım (bütün departmanlar)", "Ortak plan: kim, neyi, ne zaman, hangi ölçütle"],
       ["Sponsor ve tedarikçiler (özet bölümler)", "Projenin olgunluğu ve ihtiyaçlar"]]

# ------------------------------------------------------------------ yardımcılar
S["ozet_bas"] = ParagraphStyle("ozb", fontName="DVB", fontSize=8, leading=10, textColor=colors.HexColor(ALTIN), spaceAfter=3)
S["ozet"] = ParagraphStyle("oz", parent=S["body"], fontSize=8.8, leading=12.2, spaceAfter=2)
S["ozet_bul"] = ParagraphStyle("ozbl", parent=S["ozet"], leftIndent=10, bulletIndent=1)
S["detay"] = ParagraphStyle("dt", fontName="DVB", fontSize=8, leading=10, textColor=colors.HexColor(LACI), spaceBefore=8, spaceAfter=4)
S["alinti"] = ParagraphStyle("al", parent=S["body"], fontName="DV", fontSize=10.5, leading=15, textColor=colors.HexColor(LACI), alignment=TA_CENTER, spaceBefore=6, spaceAfter=10)

def ozet(*maddeler, giris=None):
    ic = [Paragraph("ÖZET", S["ozet_bas"])]
    if giris: ic.append(Paragraph(giris, S["ozet"]))
    ic += [Paragraph(m, S["ozet_bul"], bulletText="•") for m in maddeler]
    t = Table([[ic]], colWidths=[172 * mm])
    t.setStyle(TableStyle([("BACKGROUND", (0, 0), (-1, -1), colors.HexColor("#f3f5f9")), ("LINEBEFORE", (0, 0), (0, -1), 2.2, colors.HexColor(LACI)),
                           ("LEFTPADDING", (0, 0), (-1, -1), 8), ("RIGHTPADDING", (0, 0), (-1, -1), 8), ("TOPPADDING", (0, 0), (-1, -1), 6),
                           ("BOTTOMPADDING", (0, 0), (-1, -1), 6)]))
    return [t, Spacer(1, 2 * mm)]

def detay(): return Paragraph("DETAYLI", S["detay"])
def img(p, w=170, cap=None, h=95): return resim(p, w, cap, h)
def ikili(a, b, cap, h=62): return yan_yana([a, b], 170, cap, h)
def uclu(a, b, c, cap, h=48): return yan_yana([a, b, c], 170, cap, h)
def adim(rows, w=(14, 52, 70, 36)): return tablo([["Adım", "İş", "Çıktı / kabul ölçütü", "Sorumlu · zaman"]] + rows, list(w))
def alinti(t): return Paragraph(t, S["alinti"])
def var(p):
    p = Path(p); return p if p.exists() else None

F = SK.hepsi()
KT = F["kutle_toplam"]

# ------------------------------------------------------------------ Rev C (22 Ara 2026): sunum sürümü
# Kaptan geri bildirimi: az yazı, büyük başlık ve görsel; 1.2 kısa; 2.1 anlaşılır; çelik–alüminyum; ölçüler–şartname;
# fren merkezi ve T rakoru sayfası; malzeme listesi yenilendi; teknik resimler ilgili mekanik bölümün arkasında; eski 8. bölüm kaldırıldı;
# karar bekleyen konular öne çıkarıldı. Sayılar V12 (out/*_v12.json, DEVIR/17, DEVIR/19).
import sunum_sekil as SS
S["h1"].fontSize, S["h1"].leading, S["h1"].spaceAfter = 24, 29, 10
S["h2"].fontSize, S["h2"].leading, S["h2"].spaceBefore, S["h2"].spaceAfter = 16, 20, 4, 6
S["ozet"].fontSize, S["ozet"].leading = 10.2, 14
S["body"].fontSize, S["body"].leading = 9.8, 13.6
S["cell"].fontSize, S["cell"].leading = 8.2, 10.4
S["cellb"].fontSize, S["cellb"].leading = 8.2, 10.4
S["cap"].fontSize = 8.4
S["kart_s"] = ParagraphStyle("ks", fontName="DVB", fontSize=20, leading=23, textColor=colors.HexColor(LACI), alignment=TA_CENTER)
S["kart_e"] = ParagraphStyle("ke", fontName="DV", fontSize=8, leading=10, textColor=colors.HexColor("#555555"), alignment=TA_CENTER)
S["karar_b"] = ParagraphStyle("kb", fontName="DVB", fontSize=11, leading=14, textColor=colors.HexColor(KOYU))
S["karar_t"] = ParagraphStyle("kt", fontName="DV", fontSize=8.8, leading=11.6, textColor=colors.HexColor("#333333"))
SF = SS.hepsi()

def kartlar(liste, w=172):
    """Büyük sayı kartları: [(sayı, birim, açıklama)]"""
    n = len(liste); cw = w / n
    hucre = [[Paragraph(f"{a}<font size=10> {u}</font>", S["kart_s"]), Spacer(1, 2), Paragraph(t, S["kart_e"])] for a, u, t in liste]
    t = Table([hucre], colWidths=[cw * mm] * n)
    t.setStyle(TableStyle([("BOX", (0, 0), (-1, -1), 0.6, colors.HexColor("#d6d9df")), ("INNERGRID", (0, 0), (-1, -1), 0.6, colors.HexColor("#d6d9df")),
                           ("BACKGROUND", (0, 0), (-1, -1), colors.HexColor("#f7f8fa")), ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
                           ("TOPPADDING", (0, 0), (-1, -1), 7), ("BOTTOMPADDING", (0, 0), (-1, -1), 7)]))
    return [t, Spacer(1, 4 * mm)]

def karar(baslik, metin, renk, etiket):
    ic = [Paragraph(f'<font color="{renk}">■</font> {baslik}', S["karar_b"]), Spacer(1, 2), Paragraph(metin, S["karar_t"])]
    et = Paragraph(f'<font color="white"><b>{etiket}</b></font>', ParagraphStyle("e", fontName="DVB", fontSize=8.5, alignment=TA_CENTER))
    t = Table([[ic, et]], colWidths=[142 * mm, 30 * mm])
    t.setStyle(TableStyle([("BOX", (0, 0), (-1, -1), 1.2, colors.HexColor(renk)), ("LINEBEFORE", (0, 0), (0, -1), 5, colors.HexColor(renk)),
                           ("BACKGROUND", (1, 0), (1, 0), colors.HexColor(renk)), ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
                           ("LEFTPADDING", (0, 0), (0, 0), 9), ("TOPPADDING", (0, 0), (-1, -1), 6), ("BOTTOMPADDING", (0, 0), (-1, -1), 6)]))
    return [t, Spacer(1, 3 * mm)]

def cizim(pdf, sayfa=None, cap=""):
    yol = pdf_sayfalari(pdf, Path(pdf).stem, dpi=150)
    if sayfa is not None: yol = [yol[sayfa]] if len(yol) > sayfa else []
    return [img(y, 172, cap, 230) for y in yol]
def resim_sayfasi(baslik, *parcalar):
    """Teknik resim ara başlığı + paftalar (her pafta kendi sayfasında)."""
    out = []
    for i, p in enumerate(parcalar):
        out += [PageBreak(), H3(f"Teknik resim · {baslik}") if i == 0 else Spacer(1, 1)] + p
    return out + [PageBreak()]
KR = json.loads((R / "out/mesh_kural_v12.json").read_text())
KV = json.loads((R / "out/kutle_v11.json").read_text())["senaryolar"]

def hikaye():
    h = [NextPageTemplate("normal")] + kapak_icerik(META, ONAY, REV, DAG) + [PageBreak()]
    h += [img(V9 / "koyu/gt_on_34.png", 172, None, 110), Spacer(1, 3 * mm),
          img(MK / "kabuksuz_on34.png", 172, "Vaccino V12 — karbon fiber GT kabuk ve altındaki 597 parçalık mekanik model", 92),
          alinti("“Plan, bir hedefi takvime, takvimi işe, işi de ölçülebilir bir sonuca bağlamaktır.”"), PageBreak()]
    h += [P("İçindekiler", "h1")] + icindekiler()[1:] + [PageBreak()]

    # ============================================================ 0
    h += [H1("0. Bir bakışta"),
          *kartlar([("2", "yarışma", "Shell Eco-marathon 2027 ve TEKNOFEST Robotaksi 2027"), ("597", "parça", "tam araç dijital modeli (V12)"),
                    ("168–179", "kg", "sürücüsüz kütle [Hesap] · kural ≤225"), ("7", "kapı", "Aralık → Mayıs kalite kapısı")]),
          *ozet("<b>Ne yapıyoruz:</b> iki yarışma için tek araç — batarya-elektrikli, otonom sürüşe hazır GT şehir aracı <b>Vaccino</b>.",
                "<b>Neredeyiz:</b> mekanik tasarım V12'de dondu ve bilgisayarda kontrol edildi; sırada üretim (Ocak) var.",
                "<b>Nereye gidiyoruz:</b> 28 Şubat yürür şase → 30 Nisan otonom tam tur → 10 Mayıs muayene provası. [Plan]"),
          ikili(V9 / "gt_arka_34.png", V9 / "gt_yan.png", "Vaccino tasarımı: arkadan üç çeyrek ve yandan (son tasarım v10)", 62),
          PageBreak()]
    h += [H2("0.1 Rev A'dan bu yana ne değişti?"),
          tablo([["Alan", "7 Aralık (Rev A)", "Bugün: V12"],
                 ["Süspansiyon", "Yay seçilmedi", "DNM RCP2S coilover, 550 lb/in · ≈2,1 Hz"],
                 ["Direksiyon", "Kremayer seçilmedi", "Kaz FSAE kremayeri · dönüş yarıçapı 5,88 m"],
                 ["Fren", "Ø160 disk, kavram", "7\" disk, Wilwood kaliper ve ana merkez, oransal valf, otonom fren ünitesi"],
                 ["Tahrik", "Kardanlı aks", "DIN 808 mafsal; aks mili sipariş paketi hazır"],
                 ["Kabuk", "v9 onayı", "v10 dondu; karbon fiber, Konya"],
                 ["Kütle", "154 kg (kabuk 20 kg tahmini)", "168–179 kg (gerçek kabuk alanıyla)"],
                 ["Teknik resim", "v8 seti", "V12 çizim paketi, 34 sayfa"]], [30, 52, 90]),
          Spacer(1, 4 * mm),
          uclu(MK / "on_kose.png", MK / "burun_mc2_kremayer.png", MK / "arka_kose.png", "V12: ön köşe · burun (fren ünitesi, kremayer) · arka köşe", 50),
          PageBreak()]

    # ============================================================ 1
    h += [H1("1. Hedefler ve kurallar"),
          H2("1.1 Hedefler"),
          tablo([["Hedef", "Ölçüt", "Sahibi"],
                 ["Teknik muayene", "İlk denemede geçmek", "Kaptan + Test"],
                 ["Otonom tam tur", "1,33 km, müdahalesiz, 3 tur arka arkaya", "Yazılım"],
                 ["Durma görevi", "Çizgiden önceki 3,5 m içinde, 20/20", "Yazılım + Elektronik"],
                 ["Robotaksi videosu", "Son tarihten ≥3 hafta önce çekilmiş", "Kaptan + Yazılım"],
                 ["Verimlilik", "Seyirde ≤250 W [VARSAYIM hedef]", "Elektronik"]], [46, 92, 34]),
          H2("1.2 Uyulan kurallar"),
          tablo([["Konu", "Kural (Shell 2027)", "Vaccino"],
                 ["Ölçüler", "Md. 45", "Uyuyor ✓ (sonraki sayfa)"],
                 ["Takla koruması", "Md. 26", "700 N'da SF 1,70 · kask boşluğu 94 mm ✓"],
                 ["Acil durdurma", "Md. 37", "İç + dış buton, kontaktör ✓"],
                 ["Fren", "Md. 51", "4 disk, pedal rijit, park freni ✓"],
                 ["Gövde, kapı, bagaj", "Md. 46, 52", "Karbon kabuk, silecek, bagaj ✓"],
                 ["Akü", "Md. 56–57", "54,75 V · 864 Wh ✓"]], [44, 34, 94]),
          PageBreak(),
          H2("1.3 Ölçüler şartnameyle yan yana"),
          img(SF["olcu"], 172, "Bütün değerler V12 modelinden otomatik ölçüldü [Ölçüm: CAD]; kütle [Hesap]", 225),
          PageBreak()]

    # ============================================================ 2
    h += [H1("2. Takvim"),
          H2("2.1 Yedi kalite kapısı"),
          img(SF["kapilar"], 172, None, 80),
          *ozet("Her kapıdan geçmek için kanıt gerekir: test tutanağı, ölçüm ya da kayıt.",
                "Kritik yol: <b>şase üretimi → yürür şase → ilk sürüş → otonom tam tur → video</b>. Kabuk paralel ilerler; gecikse bile testler durmaz."),
          tablo([["Kapı", "Tarih", "Geçmek için"],
                 ["G1 Tasarım dondurma ✓", "21 Ara", "V12 modeli, çakışma kontrolü, çizim paketi"],
                 ["G2 Üretim başlar", "4 Oca", "Atölye seçildi, uzun teslimli siparişler verildi"],
                 ["G3 Yürür şase", "28 Şub", "Şase testleri geçti; teker, fren, direksiyon, tahrik takılı"],
                 ["G4 İlk sürüş", "14 Mar", "Acil durdurma testi; kapalı alanda elle sürüş"],
                 ["G5 Kabuk takılı", "31 Mar", "Kabuk, camlar, lambalar, silecek, kapı, bagaj"],
                 ["G6 Otonom tam tur", "30 Nis", "3 tur müdahalesiz; durma 20/20"],
                 ["G7 Muayene provası", "10 May", "Kontrol listesi tam; tartı; %20 eğimde fren"]], [44, 20, 108], vurgu=(1,)),
          PageBreak(),
          H2("2.2 Sezon takvimi"),
          img(F["gantt"], 172, "Departmanlara göre iş takvimi, Aralık 2026 – Haziran 2027 [Plan]", 210), PageBreak()]

    # ============================================================ 3 MEKANİK
    sand, mono = KV[0], KV[1]
    h += [H1("3. Mekanik"),
          img(MK / "kabuksuz_on34.png", 172, "V12 mekanik montaj (kabuk gizli): şase, süspansiyon, göbek, fren, tahrik, koltuk ve sürücü", 112),
          ikili(MK / "kabuksuz_arka34.png", MK / "kabuksuz_yan.png", "Arkadan üç çeyrek · sürücüyle yandan (174 cm, 70 kg sürücü modeli)", 64), PageBreak()]

    h += [H2("3.1 Ölçüler ve kütle"),
          *kartlar([("3240", "mm", "uzunluk"), ("1222", "mm", "genişlik"), ("1210", "mm", "yükseklik (LiDAR dahil)"), ("2000", "mm", "dingil · iz 1080")]),
          *kartlar([(f"{sand['surucusuz_kg']:.0f}".replace(".", ","), "kg", "sürücüsüz, sandviç kabuk [Hesap]"),
                    (f"{mono['surucusuz_kg']:.0f}".replace(".", ","), "kg", "sürücüsüz, monolitik kabuk [Hesap]"),
                    (f"%{sand['on_yuzde']:.0f}", "", "ön aks yükü"), ("5,88", "m", "dönüş yarıçapı")]),
          img(RS / "v12_kutle.png", 165, "Alt sistemlere göre kütle (sandviç kabuk) [Hesap]", 88)]
    h += resim_sayfasi("genel görünüş", [img(CZ / "VCN-v12-000_genel_dikey.png", 172, "VCN-v12-000 Rev A — Genel görünüş (kabuksuz), 1:15", 230)])

    h += [H2("3.2 Şase"),
          *kartlar([("25,7", "kg", "şase kütlesi"), ("706", "N·m/°", "burulma rijitliği"), ("1,70", "SF", "700 N takla yükü"), ("1,31", "SF", "3 g çukur")]),
          img(MK / "sase_iso.png", 170, "Kaynaklı şase v4: 6061-T6 Ø30×2 boru kafes, taban ve bölme sacları, kulaklar (V12)", 92),
          ikili(MK / "sase_ust.png", RS / "v12_sase_fem.png", "Üstten görünüş · yük durumlarına göre güvenlik katsayısı [Hesap]", 60),
          PageBreak(),
          H2("3.2.1 Neden alüminyum? Çelikle karşılaştırma"),
          img(SF["celik"], 172, None, 64),
          tablo([["", "Alüminyum 6061-T6 (seçtiğimiz)", "Çelik (E355 / S235)"],
                 ["Kütle (aynı boru)", "<b>25,7 kg</b>", "≈75 kg — 3 kat ağır"],
                 ["Rijitlik (aynı boru)", "1 ×", "≈3 × — daha sert"],
                 ["Kaynak", "Isıdan etkilenen bölgede dayanım ≈%57 düşer (241 → 103 MPa); tasarım buna göre yapıldı", "Kaynakta dayanım kaybı yok"],
                 ["İşçilik", "TIG kaynak, deneyimli usta gerekir", "MIG/TIG, daha kolay ve ucuz"],
                 ["Paslanma", "Paslanmaz", "Boya / kaplama gerekir"],
                 ["Verimlilik yarışında", "Her kg enerji demek → <b>doğru seçim</b>", "Hafif çelik için çok ince et gerekir (burkulma riski)"]],
                [34, 70, 68], vurgu=(1, 6)),
          P("Özet: aynı rijitliği çelikle daha ince borularla elde etmek mümkün, ama et kalınlığı 0,7 mm'ye inince kaynak ve burkulma sorun olur. "
            "Alüminyumda kaynak bölgesinin zayıflığını hesaba kattık: bütün güvenlik katsayıları kaynaklı dayanımla (103 MPa) hesaplandı.")]
    h += resim_sayfasi("şase", cizim(CZ / "VCN-v8-100_sase.pdf", 0, "VCN-v8-100 Rev B — Kaynaklı şase v4 + bagaj için sökülebilir boru"))

    h += [H2("3.3 Süspansiyon"),
          *kartlar([("4", "köşe", "çift salıncak + coilover"), ("550", "lb/in", "DNM RCP2S yay"), ("2,1", "Hz", "sürüş frekansı [Hesap]"), ("110", "konum", "tarama, 0 çakışma")]),
          ikili(MK / "on_kose.png", MK / "arka_kose.png", "Ön köşe · arka köşe: salıncaklar, coilover, porya, 7\" disk ve kaliper (V12)", 64),
          *ozet("Türkiye'de bulunan yay (550 lb/in) araca serttir; amortisörün alt gözünü salıncak pivotuna yaklaştırarak süspansiyonu yumuşattık.",
                "Bisiklet amortisörü güvenli mi? Bizdeki yükler (statik 1,3 kN, 3 g'de 3,9 kN) bisiklette gördüğü aralıkta [Hesap]."),
          img(F["susp"], 165, "Kinematik: kamber, yalpa merkezi ve iz değişimi [Hesap]", 52)]
    h += resim_sayfasi("süspansiyon",
                       cizim(CZ / "VCN-v11-210_alt_salincak_v11_on_sol.pdf", None, "VCN-v11-210 Rev C — Ön sol alt salıncak Ø25×3,5"),
                       cizim(CZ / "VCN-v11-220_ust_salincak_v11_on_sol.pdf", None, "VCN-v11-220 Rev B — Ön sol üst salıncak"))

    h += [H2("3.4 Direksiyon"),
          *kartlar([("5,88", "m", "dönüş yarıçapı (≤6)"), ("20,8°", "", "iç teker, tam kilit"), ("≤0,23°", "", "bump steer"), ("11", "N", "simitte çevirme kuvveti")]),
          ikili(RS / "v12_direksiyon.png", MK / "direksiyon_hatti.png", "Kaz kremayeri: teker açısı ve bump steer [Hesap] · direksiyon hattı (V12)", 62),
          *ozet("Otonom modda kolona bağlı step motor çevirir; kavrama enerjisizken açık → arızada direksiyon tamamen elle kalır.")]
    h += resim_sayfasi("direksiyon", cizim(CZ / "VCN-v12-430_kremayer_braketi.pdf", None, "VCN-v12-430 Rev A — Kremayer braketi"))

    h += [H2("3.5 Teker, göbek ve rulman"),
          *kartlar([("95/80 R16", "", "Michelin lastik"), ("3,38", "SF", "porya FEA [Hesap]"), ("4,2", "SF", "saplama kayma"), ("CNC", "", "7075 / 42CrMo4")]),
          img(MK / "gobek.png", 160, "Ön göbek grubu (teker sökülü): porya, rulman, flanş, disk taşıyıcı, 7\" disk, kaliper (V12)", 100)]
    h += resim_sayfasi("göbek CNC", cizim(R / "cizim/gobek_cnc_parcalari.pdf", 0, "Porya ön (7075-T6)"),
                       cizim(R / "cizim/gobek_cnc_parcalari.pdf", 2, "Göbek flanşı ön (42CrMo4)"))

    h += [H2("3.6 Fren"),
          *kartlar([("4", "disk", "7\" (Ø177,8 mm)"), ("2", "ana merkez", "sürücü + otonom"), ("292", "N", "0,8 g'de ayak kuvveti [Hesap]"), ("0,88", "g", "ilk kilitlenme (ön aks)")]),
          img(MK / "burun_mc2_kremayer.png", 165, "Burun: pedal kutusu ve MC1, enine yerleşik otonom fren ünitesi (MC2), hatlar (V12)", 92),
          PageBreak(),
          H2("3.6.1 Fren nasıl çalışır? Ana merkez, mekik valf, T rakoru"),
          img(SF["fren_sema"], 172, None, 95),
          tablo([["Parça", "Ne işe yarar?"],
                 ["<b>Ana merkez (fren merkezi)</b>", "Pedalın ittiği pistonla fren hidroliğine basınç verir. Tandem: iki ayrı odası var → ön ve arka devre birbirinden bağımsız; biri kaçırsa diğeri frenler."],
                 ["<b>MC1 / MC2</b>", "MC1 sürücünün pedalına rijit bağlı (kural, Md. 51). MC2'yi otonom fren ünitesi iter: motor → kayış → bilyalı vida → piston."],
                 ["<b>Mekik valf</b>", "İki girişten hangisinin basıncı yüksekse onu kalipere geçirir. Sürücü pedala basarsa her zaman öne geçer."],
                 ["<b>Oransal valf</b>", "Arkaya giden basıncı ayarlı bir oranda sınırlar; ağırlık frenlemede öne kaydığı için arka teker önce kilitlenmez."],
                 ["<b>T rakoru</b>", "Tek fren borusunu ikiye ayıran bağlantı parçası: devrenin basıncını sol ve sağ kalipere eşit dağıtır."],
                 ["<b>Kaliper</b>", "Hidrolik basınçla balataları diske sıkar (Wilwood PS-1, 4 adet)."]], [42, 130]),
          P("Enerji kesilirse: bilyalı vida kendini tutmaz, MC2'nin yayı pistonu geri iter ve otonom fren bırakır. Sürücünün pedalı ise hiçbir koşulda etkilenmez.")]
    h += resim_sayfasi("otonom fren ünitesi",
                       cizim(CZ / "VCN-v12-445_mc2_aktuator_unitesi.pdf", None, "VCN-v12-445 Rev B — Otonom fren (MC2) ünitesi, montaj ve satın alma listesi"),
                       cizim(CZ / "VCN-v12-440_mc2_besik_braketi.pdf", None, "VCN-v12-440 Rev B — Ünite taban plakası (enine)"))

    h += [H2("3.7 Tahrik"),
          *kartlar([("1", "kW", "48 V motor + diferansiyel"), ("≈47", "km/sa", "tepe hız"), ("4,5°", "", "en büyük mafsal açısı"), ("42CrMo4", "", "aks mili")]),
          img(R / "rapor/tahrik_hat/tahrik_hat_1_izometrik.png", 165, "Motor çıkışından göbek flanşına güç yolu, parça etiketli (V12)", 100),
          img(MK / "arka_tahrik.png", 150, "Arka tahrik: motor-diferansiyel, asma plakalar, kardanlı aks milleri, akü tepsisi (V12)", 82)]
    h += resim_sayfasi("tahrik",
                       cizim(CZ / "VCN-v12-500_arka_tahrik_montaji.pdf", None, "VCN-v12-500 Rev A — Arka tahrik montajı (parça listeli)"),
                       cizim(CZ / "VCN-v12-505_kardan_mafsal.pdf", None, "VCN-v12-505 Rev A — Kardan mafsal DIN 808 20/42/82"))

    h += [H2("3.8 Sürücü bölmesi"),
          *kartlar([("174", "cm", "sürücü modeli"), ("94", "mm", "kask boşluğu (≥50)"), ("5", "nokta", "FIA kemer"), ("7\"", "", "gösterge ekranı")]),
          ikili(MK / "kokpit.png", MK / "kabin_ust.png", "Kokpit: sürücü, koltuk, kemer, direksiyon · kabin üstten (V12)", 70),
          img(OU / "oturma_basinci_adc.png", 120, "Oturma basıncı haritası [Hesap]", 60),
          *ozet("Koltuk ürünü henüz seçilmedi; kemer omuz kulağının yeri koltukla birlikte kesinleşecek (Bölüm 8.1)."), PageBreak()]

    h += [H2("3.9 Dış kabuk"),
          *kartlar([("Karbon", "", "fiber, çok parçalı"), ("30,5", "kg", "sandviç [Hesap]"), ("41,6", "kg", "3 mm monolitik [Hesap]"), ("Konya", "", "kalıp ve üretim")]),
          ikili(V9 / "gt_on_34.png", V9 / "gt_arka_34.png", "Ön ve arka üç çeyrek (son tasarım v10)", 64),
          ikili(V12G / "v12_on34.png", V12G / "v12_arka34.png", "Aynı tasarım mühendislik modelinde (V12 CAD)", 62), PageBreak()]

    h += [H2("3.10 Mekanik malzeme listesi"),
          H3("Kendimiz yapacağımız / yaptıracağımız parçalar"),
          tablo([["Parça", "Malzeme", "Nasıl", "Durum"],
                 ["Şase (kafes + kulaklar)", "6061-T6 Ø30×2 boru, 5–10 mm levha", "Kesim, fikstür, TIG kaynak", "Pafta hazır"],
                 ["Salıncaklar (8)", "E355+N çelik boru", "Fikstürde kaynak", "Pafta hazır"],
                 ["Porya, kollu merkez", "7075-T6", "CNC", "Sipariş paketi hazır"],
                 ["Göbek flanşı, disk taşıyıcı", "42CrMo4 +QT", "CNC + kama", "Sipariş paketi hazır"],
                 ["Aks milleri (P4–P8)", "42CrMo4 +QT", "Torna (Bursa)", "Sipariş paketi hazır"],
                 ["Otonom fren ünitesi kabı", "6061 / 5754 / 7075", "Lazer, büküm, torna", "Pafta hazır"],
                 ["Karbon kabuk", "Karbon fiber + PC cam", "Kalıp (Konya)", "Tasarım dondu"]], [44, 50, 40, 38]),
          H3("Satın alacaklarımız"),
          tablo([["Ürün", "Seçim", "Adet", "Durum"],
                 ["Coilover", "DNM RCP2S 190×51, 550 lb/in", "4", "Seçildi"],
                 ["Fren", "Wilwood PS-1 kaliper, 260-14957 ana merkez, 260-8419 oransal valf, 7\" disk", "4 / 2 / 1 / 4", "Seçildi"],
                 ["Kremayer", "Kaz FSAE + QA1 GMR4T + SKF SIKAC 10 M", "1 set", "Seçildi"],
                 ["Kardan mafsal", "DIN 808 iğneli 20/42/82 (norelem)", "4 + 2 yedek", "Seçildi"],
                 ["Fren ünitesi parçaları", "SFU1605 vida, BK12 yatak, 57BLDC 24 V motor, HTD-3M kayış", "1 set", "Seçildi"],
                 ["Lastik, jant, rulman", "Michelin 95/80 R16, 16×2.15, DAC35720033", "4 / 4 / 4", "Seçildi"],
                 ["Koltuk", "Yarış tipi", "1", "<font color='#b23a48'><b>Karar bekliyor</b></font>"]], [34, 82, 24, 32]),
          P("Hiçbir sipariş verilmedi; fiyat ve stoklar doğrulanacak.", "small"), PageBreak()]

    # ============================================================ 5 ELEKTRONİK
    h += [H1("4. Elektrik ve elektronik"),
          *ozet("Her şey tek çekiş aküsünden beslenir ve joulemetreden geçer; aksesuar aküsü yok (Madde 56–57).",
                "Güç zinciri: akü (BMS içeride) → ana sigorta → acil durdurma kontaktörü → joulemetre → sigortalı 48 V bara → DC-DC'ler.",
                "Motor sürücü SEM-G4 takımın kendi tasarımı (STM32G474, FOC, donanımsal aşırı akım ve acil durdurma).",
                "Kontrol: Jetson AGX Orin + 3× STM32 (gaz, fren, direksiyon) ortak CAN hattında."),
          img(EL / "mimari_v1.png", 170, "Şekil 4.1 — Elektrik mimarisi v1", 115), PageBreak()]
    h += [H2("4.1 Akü ve enerji"),
          *ozet("15s3p HDA 32700 (6 Ah) → 48 V / 18 Ah / <b>864 Wh</b> (≤1000 ✓), en yüksek 54,75 V (≤60 ✓) — hücrelerin LiFePO₄ olduğu varsayımıyla.",
                "G1'den önce dolu bir hücrenin gerilimi ölçülerek kimya doğrulanacak; NMC çıkarsa dizilim 14s'e iner (R4).",
                "Menzil tahmini: Mileage modunda ≈88 km, ADC modunda ≈70 km (25 km/sa) [VARSAYIM seyir gücü]."),
          detay(), ikili(MK / "elektronik.png", F["menzil"], "Şekil 4.2 — Arka bölme: 15s3p akü, BMS, SEM-G4, joulemetre, bilgisayar (V12) ve tahmini menzil", 58),
          tablo([["Parametre", "Değer", "Kaynak"], ["Hücre", "HDA Power 32700, 6000 mAh", "[Beyan]"], ["Kimya", "LiFePO₄, 3,2 V nominal", "[VARSAYIM] — ölçüm G1"],
                 ["Dizilim / enerji", "15s3p / 864 Wh", "[Hesap]"], ["En yüksek gerilim", "54,75 V", "[Hesap] ✓ 60 V"], ["Kütle", "hücreler + BMS ≈5–7,5 kg, çelik tepsi ≈1,5 kg", "[Hesap]"],
                 ["Yerleşim", "Arka bölme, kesintisiz çelik tepsi, x 2575–2795", "Madde 57"]], [42, 82, 48]),
          H2("4.2 Güç bütçesi"),
          *ozet("Seyirde toplam ≈310 W (Jetson Orin'le). i7 + RTX seçeneği ≈180 W fazla çektiği için elendi. Mileage koşusunda otonom yığın "
                "joulemetre sonrasında fiziksel olarak kesilecek (yazılımla değil)."),
          detay(), img(F["guc"], 170, "Şekil 4.3 — Tüketici bazında ortalama ve tepe güç [Hesap, bazıları VARSAYIM]", 62),
          PageBreak(),
          H2("4.3 Motor sürücü SEM-G4"),
          *ozet("Takımın kendi kartı: STM32G474, 6× BSC035N10NS5 MOSFET, FOC akım kontrolü, enerji ölçümü. Rev0.2; kontrol yazılımı ve sanal testler hazır, "
                "gerçek donanımda henüz çalıştırılmadı.",
                "Koruma: yazılımda 70 A aşırı akım, donanımda komparatör + TIM1 BRK; MOSFET 85 °C'de akım düşürme, 105 °C'de kesme; UART kesilirse 200 ms'de köprü kapanır.",
                "5 kart maliyeti ≈23 300 ₺ (kart başı ≈4 700 ₺) [VARSAYIM birim fiyatlar, kur 42 ₺/USD]."),
          detay(), ikili(R / "rapor/elektronik/pcb_on_yuz.png", R / "rapor/elektronik/pcb_arka_yuz.png", "Şekil 4.4 — SEM-G4 PCB (ön / arka)", 58),
          tablo([["Telemetri", "Sıklık", "İçerik"], ["TLM_FAST (0x81)", "Her DRIVE'a cevap, 50 Hz", "durum, hata, Vbus, I_batarya, Iq, rpm, duty"],
                 ["TLM_SLOW (0x82)", "5 Hz", "T_MOSFET, T_motor, enerji (mWh), şarj (mAh), çalışma süresi"]], [36, 46, 90]),
          adim([["E1", "PCB + SMT sipariş (5 adet)", "Gerber, BOM, CPL", "Elektronik · 14 Ara"],
                ["E2", "Güç vermeden: görsel + empedans kontrolü", "Kısa devre yok", "Elektronik · Oca"],
                ["E3", "Akım sınırlı besleme ile ilk enerji, Vbus okuma", "Durum IDLE, Vbus doğru", "Elektronik · Oca"],
                ["E4", "Hall öğrenme, motor yüksüz, sonra yüklü tezgâh", "Akım ofseti <2 mV, hall hatası <3°", "Elektronik · Şub"],
                ["E5", "Koruma testleri (aşırı akım, ESTOP, UART kopması)", "T06/T10/T12 gerçek donanımda", "Test · Şub"]]),
          PageBreak(),
          H2("4.4 Kontrol düğümleri, aktüatörler ve güvenlik zinciri"),
          *ozet("Üç STM32 düğümü: #1 gaz, #2 fren (MC2 + basınç sensörü), #3 direksiyon (NEMA 34 + kavrama). Hepsi Jetson ve SEM-G4 ile CAN'de.",
                "Acil durdurma tamamen donanımsal: iç buton + dış buton + dead-man seri döngüsü kontaktör bobinini sürer; arada mantık devresi yok (Madde 37)."),
          detay(), ikili(PS / "guvenlik-zinciri.png", PS / "sensor-yerlesimi.png", "Şekil 4.5 — Güvenlik zinciri ve sensör yerleşimi", 58),
          tablo([["Bileşen", "Seçim", "Görev"], ["Ana bilgisayar", "Jetson AGX Orin 64 GB", "Algılama, konumlama, planlama"],
                 ["LiDAR", "Hesai JT128 (tavan, 1,18 m)", "360° nokta bulutu"], ["Kamera", "ZED 2i + 2 ayna kamerası", "STOP, çizgi, şerit"],
                 ["GNSS / IMU", "GPS/RTK + IMU", "Konum füzyonu"], ["Ekran", "Nextion 7\"", "Sürüş, enerji, sistem, otonom, uyarı ekranları"],
                 ["DC-DC", "48→19 V (Jetson), 48→12 V (aktüatör, sensör)", "Joulemetre sonrası bara"]], [36, 60, 76]),
          uclu(EL / "nextion/nextion_1_surus.png", EL / "nextion/nextion_2_enerji.png", EL / "nextion/nextion_4_otonom.png", "Şekil 4.6 — Gösterge arayüzü taslağı: sürüş, enerji, otonom", 36),
          H2("4.5 Elektronik malzeme listesi"),
          tablo([["Kalem", "Adet", "Not", "Durum"], ["HDA 32700 6 Ah hücre", "45 + 5 yedek", "15s3p", "Kimya ölçümü bekliyor"],
                 ["BMS (15s, paket içi, dengelemeli)", "1", "Kendiliğinden ayırma", "Model seçilecek"], ["Ana sigorta + kontaktör (NO)", "1 + 1", "Madde 37, 57e", "Seçilecek"],
                 ["Acil durdurma butonları + dead-man", "2 + 1", "Seri döngü", "Seçilecek"], ["SEM-G4 kartı", "5 (prototip partisi)", "1 araçta + yedek", "Sipariş G1"],
                 ["STM32 kartları + CAN transceiver", "3", "F103 (araç kontrolcüsü), model kesinleşecek", "Seçilecek"],
                 ["Jetson AGX Orin 64 GB", "1", "Uzun teslimli", "Tedarik/sponsor"], ["Hesai JT128 / ZED 2i / GPS-RTK", "1 / 1 / 1", "Uzun teslimli", "Tedarik/sponsor"],
                 ["NEMA 34 + sürücü + kavrama", "1", "Direksiyon", "Seçilecek"], ["Otonom fren ünitesi (57BLDC 24 V + SFU1605) + basınç sensörü", "1 + 1", "0–100 bar", "Parçalar seçildi"],
                 ["DC-DC 48→19 V / 48→12 V", "1 / 1", "≈300 W", "Seçilecek"], ["Kablo, konnektör, sigorta kutusu", "set", "Demet çizimi", "Çizim sürüyor"]],
                [58, 30, 46, 38]),
          PageBreak()]

    # ============================================================ 6 YAZILIM
    h += [H1("5. Otonom yazılım"),
          *ozet("Strateji: gerçek araç hazır olana kadar yazılımı simülasyonda olgunlaştırmak; donanım geldiğinde doğrudan entegrasyona geçmek.",
                "Bugün: Polonya pisti Gazebo'da 1:1, sensör simülasyonu, FAST-LIO2 haritalama, otomatik Lanelet2, GPS kesintisi testleri tamam. "
                "Konumlama ve tam pist PCD haritası sürüyor.",
                "Sıradaki: rota takibi → engel algılama → STOP/turuncu çizgi → 3,5 m durma → güvenlik → enerji optimizasyonu → tam tur."),
          img(PS / "mimari.png", 170, "Şekil 5.1 — Yazılım mimarisi ve katmanların durumu", 100), PageBreak()]
    h += [H2("5.1 Modüller ve durum"),
          *ozet("Dokuz modül; dördü hazır, ikisi sürüyor, üçü sıradaki. Her modülün bir kabul ölçütü var."),
          detay(),
          tablo([["Modül", "Yöntem", "Durum", "Kabul ölçütü"], ["Simülasyon", "Gazebo + ROS 2, Vaccino URDF (CAD'den)", "✓", "Pist 1:1, araç dinamiği sim_v7"],
                 ["Sensörler", "LiDAR, IMU, GPS/RTK, kamera, enkoder", "✓", "Gerçek sensör konumlarıyla"], ["Haritalama", "FAST-LIO2, SLAM, PCD", "↻ tam pist", "Kapalı döngü hata <0,3 m [Plan]"],
                 ["Yol haritası", "Lanelet2 (otomatik)", "✓", "Pist şeritleri eksiksiz"], ["Konumlama", "PCD + Lanelet2 + füzyon", "↻", "Yanal hata <10 cm [Plan]"],
                 ["Rota takibi", "Yanal + boyuna kontrol", "◻", "Yanal sapma <20 cm"], ["Algılama", "LiDAR engel; kamera STOP + çizgi", "◻", "Tespit ≥25 m, kaçırma 0/50"],
                 ["Görev mantığı", "Durma 3,5 m, yeniden kalkış", "◻", "20/20 bölge içinde"], ["Güvenlik izleyicisi", "Zaman aşımı, sensör sağlığı", "◻", "Her arıza 200 ms içinde güvenli duruş"]],
                [32, 56, 20, 64]),
          ikili(PS / "dijital-ikiz.png", PS / "durma-mesafesi.png", "Şekil 5.2 — Dijital ikiz akışı ve gecikmelerin durma mesafesine etkisi", 56),
          H2("5.2 Sprint planı (2 haftalık)"),
          tablo([["Sprint", "Tarih [Plan]", "Hedef", "Biter ölçütü"], ["S1", "7–20 Ara", "Tam pist PCD + konumlama", "Sim'de tam turda konum sapması <10 cm"],
                 ["S2", "21 Ara–3 Oca", "Sensör gecikme azaltma, kayıt düzeni", "Uçtan uca gecikme ölçüldü"], ["S3", "4–17 Oca", "Rota takibi", "Sim'de manuel müdahalesiz tur"],
                 ["S4", "18–31 Oca", "LiDAR engel algılama + kaçınma", "Statik engel senaryoları geçer"], ["S5", "1–14 Şub", "Kamera STOP + turuncu çizgi", "Etiketli veride ≥%95 doğruluk"],
                 ["S6", "15–28 Şub", "3,5 m durma + yeniden kalkış", "Sim'de 20/20"], ["S7", "1–14 Mar", "Araca geçiş: sensör kalibrasyonu, ROS köprüsü", "Gerçek sensör verisi kayıtta"],
                 ["S8", "15–28 Mar", "Kapalı alan testleri", "Düşük hızda tam rota"], ["S9", "29 Mar–30 Nis", "Pist provası + enerji optimizasyonu + video", "G6"]], [16, 26, 66, 64]),
          H2("5.3 Robotaksi test videosu planı"),
          *ozet("2026'da elendiğimiz aşama. Bu yıl video, şablon tarihinden en az 3 hafta önce çekilecek; senaryolar ve çekim listesi Mart'ta hazır olacak."),
          detay(), adim([["V1", "Şablon ve puanlama analizi", "Senaryo listesi", "Kaptan · Şub"], ["V2", "Çekim planı: kamera açıları, araç içi ekran kaydı", "Çekim listesi", "Yazılım · Mar"],
                         ["V3", "Prova çekimleri", "Eksik listesi", "Takım · Nis"], ["V4", "Asıl çekim + kurgu", "Teslime hazır video", "Takım · Nis–May"]]),
          PageBreak()]

    # ============================================================ 6 web sitesi
    FW = FO
    h += [H1("6. Web sitesi"),
          *ozet("Araç 3B olarak döndürülüp parça parça incelenebiliyor; mekanik, elektrik ve yazılım sayfaları yayında. Sırada: V12 modelinin siteye alınması."),
          ikili(FW / "site_ana.png", FW / "site_yazilim.png", "Ana sayfa (3B araç) · yazılım bölümü", 60),
          ikili(FW / "site_mekanik.png", FW / "site_elektrik.png", "Mekanik ve elektrik sayfaları", 60), PageBreak()]

    # ============================================================ 7 tedarik
    h += [H1("7. Tedarik ve sponsorluk"),
          *ozet("Uzun teslimli kalemler (Jetson, LiDAR, coilover, lastik) G2'den önce sipariş edilmeli; takvimi en çok bunlar kaydırır.",
                "Kesinleşen maliyet bugün yalnız SEM-G4 kartları (≈23 300 ₺, 5 kart) [VARSAYIM birim fiyat]; diğerleri için teklif toplanıyor."),
          tablo([["Kalem", "Kapsam", "Durum"], ["Şase üretimi", "Malzeme, kesim, kaynak, braket", "Atölye görüşmeleri (Bursa)"],
                 ["Süspansiyon, direksiyon, fren", "Coilover, kremayer, Wilwood seti", "Ürünler seçildi, sipariş yok"],
                 ["Teker, göbek, aks", "Lastik, jant, CNC, aks mili", "Sipariş paketleri hazır"], ["Kabuk", "Kalıp, karbon, reçine, cam, lamba", "Konya ile görüşülecek"],
                 ["Elektrik", "Hücre, BMS, kontaktör, kablo, DC-DC", "Seçim sürüyor"], ["Otonom donanım", "Jetson, LiDAR, ZED, GPS-RTK", "Sponsor / tedarik"]], [42, 70, 60]),
          tablo([["Sponsor adayı", "İhtiyaç"], ["OİB ve üye firmalar", "Nakdi destek, üretim"], ["Kordsa / DowAksa", "Karbon kumaş ve elyaf"],
                 ["Alüminyum işleyen atölyeler", "Şase üretimi"], ["Michelin", "SEM lastikleri [doğrulanacak]"]], [70, 102]),
          PageBreak()]

    # ============================================================ 8 risk + kararlar
    h += [H1("8. Riskler ve kararlar"),
          H2("8.1 Karar bekleyen konular"),
          P("Bu kararlar verilmeden ilgili işler başlayamaz. Kırmızı: takvimi doğrudan etkiler.", "body"), Spacer(1, 2 * mm),
          *karar("Organizatöre mekik valf sorusu (Madde 51c)", "Otonom frenin kurala uygunluğu yazılı olarak teyit edilmeli. Soru taslağı hazır, <b>gönderilmedi</b>. "
                 "Olumsuz cevapta yedek plan: pedalı çeken aktüatör.", "#b23a48", "HEMEN"),
          *karar("Şase üretim atölyesi", "Paftalar ve kesim listesi hazır. Atölye seçilmeden G2 (4 Ocak) başlamaz.", "#b23a48", "4 OCAK"),
          *karar("Koltuk ürünü", "Kemer omuz kulağı ile bir şase borusu arasındaki tek bilinen çakışma (192 mm³) koltuk seçilince çözülecek.", "#b23a48", "G2 ÖNCESİ"),
          *karar("Kabuk laminatı: sandviç mi, monolitik mi?", "Sandviç ≈30,5 kg, 3 mm monolitik ≈41,6 kg [Hesap]. Fark 11 kg; karar Konya ile birlikte.", "#b8962e", "OCAK"),
          *karar("Otonom fren ünitesi: parçalar ve 24 V besleme", "Vida, yatak, motor ve sürücü seçildi; 48→24 V dönüştürücü mü, sürücü doğrudan 48 V mu? Ürün kataloğuyla teyit.", "#b8962e", "OCAK"),
          *karar("Akü hücre kimyası ve BMS", "Dolu hücre gerilimi ölçülerek LiFePO₄ olduğu doğrulanmalı; BMS'in 15 seri ile uyumu teyit edilmeli.", "#b8962e", "OCAK"),
          *karar("Ön alt salıncak katı FEA'sı", "Coilover bağlantısı değişti; oransal hesapla SF ≈1,92. Üretimden önce bilgisayar analiziyle doğrulanacak.", "#5b6c8f", "ÜRETİM ÖNCESİ"),
          *karar("STM32 modeli", "Gaz, fren ve direksiyon kartlarının işlemcisi seçilecek (F1 / F4 / G4).", "#5b6c8f", "ŞUBAT"),
          PageBreak(),
          H2("8.2 Riskler"),
          img(F["risk"], 110, "Risk matrisi (olasılık × etki)", 78),
          tablo([["No", "Risk", "Önlem"], ["R1", "Robotaksi videosu geç kalır", "Video planı Mart'ta; son tarihten 3 hafta önce çekim"],
                 ["R2", "Kabuk kütlesi artar (≈42 kg)", "Sandviç laminat"], ["R3", "Mekik valf kural yorumu", "Yazılı soru; yedek plan hazır"],
                 ["R4", "Hücre kimyası LFP değil", "Ölçüm; gerekirse 14 seri"], ["R5", "Şase atölyesi gecikir", "İki atölye + okul yedek"],
                 ["R6", "SEM-G4 ilk kart hatası", "5 kart; adım adım devreye alma"], ["R7", "Sensör tedariki gecikir", "Sipariş G2 öncesi; simülasyonda gelişim sürer"],
                 ["R8", "Kabuk üretimi uzar", "Testler kabuksuz sürer"], ["R9", "Açık alanda konumlama zayıf", "RTK + LiDAR füzyonu"]], [12, 66, 94]),
          PageBreak()]

    # ============================================================ 9 muayene
    h += [H1("9. Teknik muayene kontrol listesi"),
          tablo([["Madde", "Şart", "Vaccino V12", "Durum"],
                 ["26", "Takla koruması 700 N, kask ≥50 mm", "SF 1,70 · 94 mm", "✓ (test G3)"], ["27", "Sürücü–akü/motor bölmesi", "Bölme sacı", "✓"],
                 ["28a", "Görüş", "A direği gölgesi ≈15°/yan; baş hareketiyle", "ölçüldü"], ["30c", "Kapı tek hareket", "Gömme kol", "✓ CAD"],
                 ["32d", "Otonom direksiyon arızada elle", "Kavrama enerjisizken açık", "✓"], ["37", "Acil durdurma seri döngü", "Kontaktör", "✓ (test G4)"],
                 ["45", "Ölçüler", "3240 × 1222 × 1210, iz 1080", "✓"], ["46", "Kapı, bagaj, gövde, çeki kancası", "Ölçüldü (bagaj sökülebilir boruyla)", "✓ CAD"],
                 ["48b", "Teker hiçbir şeye değmez", "En az 14,5 mm", "✓ CAD"], ["50", "Aydınlatma", "Far, sinyal, ışık bandı", "✓ CAD"],
                 ["51", "Fren", "4 disk, MC1 + MC2 + mekik valf", "✓ / soru"], ["52", "Silecek", "Tek kol", "✓ CAD"],
                 ["56–57", "Elektrik güvenliği", "54,75 V / 864 Wh, BMS, çelik tepsi", "✓ (ölçüm)"], ["IV-412", "Otonom güvenlik", "Pedal sensörü, turuncu lamba", "✓"]],
                [16, 52, 72, 32]),
          Spacer(1, 4 * mm), img(V9 / "gt_on.png", 125, "Vaccino önden (son tasarım v10)", 72), PageBreak()]

    # ============================================================ 10 sonuç
    h += [H1("10. Sonuç"),
          alinti("“Her parçası hesaplanmış, her işi takvime bağlanmış, her riski sahiplenilmiş bir araç.”"),
          img(MK / "kabuksuz_on34.png", 160, None, 90),
          *ozet("Tasarım V12'de dondu ve bilgisayarda kontrol edildi; sırada üretim ve gerçek testler var.",
                "İdareden beklentimiz: şase üretim yerinin onayı, kompozit kabuk desteği, otonom donanım tedariki ve güvenli bir test alanı."),
          H2("Ekler (depoda)"),
          tablo([["Belge", "Yeri"], ["V12 çizim paketi (34 sayfa)", "cizim/VACCINO_V12_Cizim_Paketi.pdf"],
                 ["Aks mili sipariş paketi", "cizim/Aks_Mili_Siparis_Paketi.pdf"], ["V12 test raporu", "DEVIR/17_V12_TEST_RAPORU.md"],
                 ["Tam araç STEP", "export/vaccino_v12/"], ["Robotaksi TYF / KTR", "robotaksi/"]], [80, 92])]
    return h

if __name__ == "__main__":
    yol = ROOT / "rapor" / "plan" / "Vaccino_Sezon_Planlama_Raporu.pdf"; yol.parent.mkdir(parents=True, exist_ok=True)
    yap(yol, META, hikaye()); print(yol)
