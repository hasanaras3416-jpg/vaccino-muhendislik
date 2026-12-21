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
            no="VCN-PLN-001", rev="B", tarih="22 Aralık 2026")
ONAY = [["Hazırlayan", "OİB VACCİNO mekanik · elektronik · yazılım", "07.12.2026", ""], ["Kontrol", "Takım kaptanı", "", ""],
        ["Onay", "Hasan Aras Aslan · Takım Kaptanı", "", ""]]
REV = [["A", "07.12.2026", "İlk yayın: sezon planı, departman planları, takvim, malzeme listeleri, riskler"],
       ["B", "22.12.2026", "V12 görselleri ve teknik resimleri, Bölüm 0.1 V12 güncel durum; bölüm metinleri Rev A planıdır"]]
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

def hikaye():
    h = [NextPageTemplate("normal")] + kapak_icerik(META, ONAY, REV, DAG) + [PageBreak()]
    h += [img(V9 / "koyu/gt_on_34.png", 172, None, 104), Spacer(1, 2 * mm),
          img(MK / "kabuksuz_on34.png", 172, "Vaccino V12 — karbon fiber GT kabuk (üstte) ve kabuğun altındaki 597 parçalık mekanik model (altta)", 84),
          Spacer(1, 2 * mm),
          alinti("“Plan, bir hedefi takvime, takvimi işe, işi de ölçülebilir bir sonuca bağlamaktır.”"),
          P("Bu belge Vaccino'nun 2026–2027 sezonunun tamamını tek yerde toplar. Her başlık bir <b>ÖZET</b> kutusuyla açılır; "
            "acelesi olan okuyucu yalnızca bu kutuları okuyarak planı eksiksiz kavrar. Ardından gelen <b>DETAYLI</b> bölüm ise hesapları, "
            "tabloları ve adım adım iş planlarını verir. Sayısal değerlerin kaynağı her yerde etiketlidir: <b>[Hesap]</b> CAD / FEM / kinematik "
            "çıktısı, <b>[Ölçüm]</b> fiziksel ölçüm, <b>[Beyan]</b> üretici ya da ekip bilgisi, <b>[VARSAYIM]</b> doğrulanacak tahmin, "
            "<b>[Plan]</b> takımın hedef tarihi."), PageBreak()]
    h += [P("İçindekiler", "h1")] + icindekiler()[1:] + [PageBreak()]

    # ============================================================ 0
    h += [H1("0. Yönetici özeti"),
          *ozet("<b>Ne yapıyoruz:</b> Shell Eco-marathon 2027 (Urban Concept · ADC + Mileage) ve TEKNOFEST Robotaksi 2027 için tek bir "
                "batarya-elektrikli, otonom sürüşe hazır şehir aracı: <b>Vaccino</b>.",
                "<b>Neredeyiz:</b> Mekanik tasarım ve hesaplar bitti; kabuk v9 eskizi onaylandı ve CAD'e aktarılıyor; elektrik mimarisi ve "
                "kendi motor sürücü kartımız (SEM-G4) hazır; yazılım 1:1 pist simülasyonunda konumlama aşamasında.",
                "<b>Nereye gidiyoruz:</b> 7 kalite kapısı (G1–G7). 21 Aralık tasarım dondurma → 4 Ocak üretim → 28 Şubat yürür şase → "
                "14 Mart ilk sürüş → 31 Mart kabuk takılı → 30 Nisan otonom tam tur → 10 Mayıs muayene provası. [Plan]",
                "<b>Neye ihtiyacımız var:</b> şase üretim atölyesi onayı, kompozit kalıp/malzeme desteği, otonom donanım tedariki, "
                "kapalı test alanı.",
                "<b>En büyük üç risk:</b> Robotaksi test videosunun geç kalması (2026'daki eleme nedeni), kabuk kütlesinin hedefi aşması, "
                "fren mekik valfinin kural yorumu. Üçü için de önlem ve sorumlu tanımlı (Bölüm 10)."),
          detay(),
          tablo([["Alan", "Durum (7 Aralık 2026)", "Sıradaki kapı"],
                 ["Şase", "v4: 6061-T6 Ø30×2 kafes, 25,65 kg; FEM geçti (1 g SF 3,93; burulma 706 N·m/°)", "G2 üretim"],
                 ["Süspansiyon / direksiyon", "v5: çift salıncak, iz 1080; bump steer ≈0; R 5,65 m", "G1 yay seçimi + yük kontrolü"],
                 ["Göbek / fren / tahrik", "CNC paketi hazır; MC1 + MC2 + mekik valf; motor alındı", "G2 sipariş"],
                 ["Dış kabuk", "v9 Blender onaylı (A direği, silecek, sinyaller); CAD sürüyor", "G1 → Konya devri"],
                 ["Elektrik", "Mimari v1; 15s3p LiFePO₄ 864 Wh [VARSAYIM kimya]; SEM-G4 rev0.2", "G1 hücre ölçümü"],
                 ["Yazılım", "Gazebo 1:1 pist, FAST-LIO2, Lanelet2; konumlama sürüyor", "G6 otonom tam tur"],
                 ["Raporlar", "Robotaksi TYF/KTR taslak; sezon durum raporu verildi", "Şubat şablonları"]], [34, 104, 34]),
          Spacer(1, 3 * mm), ikili(V9 / "gt_arka_34.png", V9 / "gt_yan.png", "Vaccino tasarımı: arkadan üç çeyrek ve yandan (Blender, son tasarım v10)", 58), PageBreak()]
    h += [H2("0.1 Güncel durum: Vaccino V12 (22 Aralık 2026)"),
          *ozet("Rev A'dan bu yana tasarım <b>V12</b>'ye ulaştı: seçilen ürünler modele girdi, 597 parçalık tam araç her değişiklikten sonra "
                "otomatik olarak çakışma, boşta parça ve şartname ölçümüyle kontrol ediliyor. Son kontrolde tek bilinen çakışma kalan "
                "kemer omuz kulağı (koltuk seçilince çözülecek); boşta parça yok; ölçülen şartname kuralları geçti. [Hesap / Ölçüm: CAD]",
                "Bu rapordaki bölüm metinleri Rev A (7 Aralık) planıdır; takvim ve kalite kapıları değişmedi. Değişen teknik değerler aşağıda."),
          detay(),
          tablo([["Alan", "Rev A (7 Aralık)", "V12 (22 Aralık)"],
                 ["Ölçüler", "3250 × 1219 × 1210 mm", "3240 × 1222 × 1210 mm, iz 1080 [Ölçüm: CAD]"],
                 ["Kütle (sürücüsüz)", "154,4 kg (kabuk 20 kg tahmini)", "167,9 kg sandviç / 179,0 kg monolitik kabuk; kural ≤225 [Hesap]"],
                 ["Süspansiyon", "Yay seçilmedi", "DNM RCP2S 190×51, 550 lb/in; alt göz pivota (MR 0,30 / 0,34) → ≈2,1 Hz [Hesap]"],
                 ["Direksiyon", "Kremayer seçilmedi, R 5,65 m", "Kaz FSAE kremayeri, kısa porya kolu; R 5,88 m, bump steer ≤0,23° [Hesap]"],
                 ["Fren", "Ø160 disk, MC1 + MC2 kavramı", "7\" disk, Wilwood PS-1 ×4, 260-14957 ×2, oransal valf; MC2 için takım tasarımı BLDC + bilyalı vida ünitesi"],
                 ["Tahrik", "Kardanlı aks milleri", "DIN 808 iğneli mafsal 20/42/82; aks mili sipariş paketi hazır"],
                 ["Kabuk", "v9 Blender onayı", "v10 tasarım dondu; karbon fiber, Konya'da kalıp"],
                 ["Teknik resim", "v8 seti", "V12 çizim paketi 34 sayfa (Bölüm 6)"]], [30, 52, 90]),
          Spacer(1, 3 * mm),
          uclu(MK / "on_kose.png", MK / "burun_mc2_kremayer.png", MK / "arka_kose.png",
               "Şekil 0.1 — V12: ön köşe, burun (pedal kutusu, otonom fren ünitesi, kremayer) ve arka köşe [CAD]", 46),
          PageBreak()]

    # ============================================================ 1
    h += [H1("1. Hedefler, kurallar ve başarı ölçütleri"),
          H2("1.1 Yarışmalar ve hedefler"),
          *ozet("İki yarışma, tek araç. Shell'de teknik muayeneyi ilk denemede geçmek, ADC'de 1,33 km'lik pisti tamamen otonom bitirmek, "
                "Mileage'da geçerli koşu yapmak. Robotaksi'de bu yıl test videosu aşamasını erken ve sağlam geçmek.",
                "Başarıyı ölçülebilir hedeflere bağladık (aşağıdaki tablo); her hedefin bir sahibi ve bir doğrulama testi var."),
          detay(),
          tablo([["Hedef (KPI)", "Ölçüt", "Doğrulama", "Sahibi"],
                 ["Teknik muayene", "İlk denemede geçmek", "G7 muayene provası, Bölüm 11 kontrol listesi", "Kaptan + Test"],
                 ["Otonom tam tur", "1,33 km, müdahalesiz, 3 ardışık tur", "G6 kapalı alan + pist simülasyonu", "Yazılım"],
                 ["Durma görevi", "Çizgiden önceki 3,5 m içinde 20/20 deneme", "Kapalı alan, ölçülü çizgi", "Yazılım + Elektronik"],
                 ["Verimlilik (Mileage)", "Seyirde ≤250 W toplam [VARSAYIM hedef]", "Joulemetre kaydı, sabit hızlı tur", "Elektronik"],
                 ["Araç kütlesi (sürücüsüz)", "≤155 kg (bugün 154,4 kg [Hesap], kabuk 20 kg tahminiyle)", "Tartı (4 teker)", "Mekanik"],
                 ["Robotaksi videosu", "Şablon tarihinden ≥3 hafta önce çekilmiş", "Video kontrol listesi", "Kaptan + Yazılım"]], [36, 52, 52, 32]),
          H2("1.2 Uyulan kurallar"),
          *ozet("Tasarım Shell Eco-marathon 2027 Bölüm I (genel/teknik) ve Bölüm IV (otonom) şartnamelerine madde madde bağlandı. "
                "Tam kontrol listesi Bölüm 11'de."),
          detay(),
          tablo([["Madde", "Şart", "Vaccino"],
                 ["45", "Uzunluk 2200–3500, genişlik 1200–1300 (aynalar hariç), yükseklik 1000–1300, ön iz ≥1000", "3250 × 1219 (aynalarla 1232) × 1210, iz 1080 ✓"],
                 ["26 / 29", "Takla kafesi; 700 N'da kalıcı iz yok; kask ile her yapı ≥50 mm", "700 N en kötü SF 1,70; kask boşluğu 115 mm ✓"],
                 ["37", "İç + dış acil durdurma + dead-man, normalde açık kontaktör, mantık devresi yok", "Seri döngü + kontaktör ✓"],
                 ["46, 52", "Gövde, kapılar ≥500×800, bagaj 500×400×200, ön cam + silecek", "v9'da A direği, silecek ve aletsiz bagaj paneli eklendi"],
                 ["50", "Far, fren, konum lambası, sinyal, dörtlü ikaz", "v9: pençe sinyaller amber, ışık bandı konum + fren"],
                 ["51", "4 disk, tek pedal, pedal rijit bağlı; park freni; %20 eğim", "MC1 + MC2 + mekik valf ✓ (kural yorumu soruldu, R3)"],
                 ["56–57", "≤60 V, ≤1000 Wh, tek paket, BMS içeride, aksesuar aküsü yok", "54,75 V / 864 Wh [VARSAYIM LFP] ✓"],
                 ["IV-412", "Pedal frenle otonom mod kapanır; turuncu otonom lamba", "Pedal sensörü + basınç sensörü; sensör tacında bant"]], [18, 82, 72]),
          PageBreak()]

    # ============================================================ 3
    h += [H1("2. Ana takvim ve kalite kapıları"),
          *ozet("Sezon 7 kalite kapısına bölündü. Kritik yol: <b>şase üretimi → yürür şase → ilk sürüş → otonom tam tur → video</b>.",
                "Kabuk Konya'da paralel üretilir; kabuk gecikse bile yürür şaseyle sürüş ve otonom testleri durmaz.",
                "Yarış tarihleri resmî takvim yayımlanınca işlenecek; bugünkü plan Mayıs başında yarışa hazır araç hedefler. [Plan]"),
          detay(), img(F["gantt"], 172, "Şekil 2.1 — Sezon takvimi (Aralık 2026 – Haziran 2027) [Plan]", 175), PageBreak(),
          H2("2.1 Kalite kapıları (gate) ve ölçütleri"),
          tablo([["Kapı", "Tarih [Plan]", "Giriş ölçütü (olmadan geçilmez)", "Çıkış belgesi"],
                 ["G1 Tasarım dondurma", "21 Ara", "v9 CAD çakışma 0; v5 salıncak yükleri yeniden kontrol; yay seçimi; hücre kimyası ölçüldü", "STEP + çizim seti + malzeme listesi"],
                 ["G2 Üretim başlar", "4 Oca", "Şase atölyesi seçildi; malzeme geldi; fikstür çizimi hazır; uzun teslimli siparişler verildi", "Sipariş listesi, iş emri"],
                 ["G3 Yürür şase", "28 Şub", "Şase fiziksel testleri geçti; süspansiyon, fren, direksiyon, tahrik takılı; ölçü kontrolü ±1,5 mm", "Ölçü ve fren test tutanağı"],
                 ["G4 İlk sürüş", "14 Mar", "Güç zinciri + acil durdurma testi; SEM-G4 tezgâhta; kapalı alanda manuel sürüş", "Enerji verme ve sürüş kaydı"],
                 ["G5 Kabuk takılı", "31 Mar", "Kabuk, camlar, lambalar, silecek; kapı ve bagaj işlevleri", "Madde 46/50/52 kontrol listesi"],
                 ["G6 Otonom tam tur", "30 Nis", "3 ardışık müdahalesiz tur; durma 20/20; acil durdurma senaryoları", "Test kayıtları + video ham görüntü"],
                 ["G7 Muayene provası", "10 May", "Bölüm 11 kontrol listesinin tamamı; tartı; fren %20 eğim", "Muayene provası tutanağı"]],
                [30, 18, 82, 42]),
          PageBreak()]

    # ============================================================ 4 MEKANİK
    h += [H1("3. Mekanik"),
          *ozet("Mekanik tasarım tamamlandı ve hesaplarla doğrulandı. Şase, süspansiyon, direksiyon, göbek, fren ve tahrik için her parça "
                "yük durumlarında güvenlik faktörüyle kontrol edildi; ayrıntılar alt başlıklarda.",
                "Kalan işler üretim ve fiziksel doğrulama: 21 Aralık'a kadar tasarım dondurma, Ocak'ta üretim, Şubat sonu yürür şase."),
          img(MK / "kabuksuz_on34.png", 172, "Şekil 3.1 — V12 mekanik montaj (kabuk gizli): şase v4, çift salıncak + coilover, göbek, fren, tahrik, koltuk ve sürücü", 110),
          ikili(MK / "kabuksuz_arka34.png", MK / "kabuksuz_yan.png", "Şekil 3.2 — Arkadan üç çeyrek ve sürücüyle yandan görünüş (V12)", 62), PageBreak()]

    # 4.1 genel
    h += [H2("3.1 Araç genel ölçüleri ve kütle"),
          *ozet(f"Toplam kütle sürücüyle <b>{KT['kg']:.0f} kg</b>, sürücüsüz {KT['surucusuz_kg']:.0f} kg [Hesap]. "
                f"Ağırlık dağılımı ön %{KT['on_yuzde']:.0f} / arka %{100-KT['on_yuzde']:.0f}; ağırlık merkezi yerden {KT['AM_zeminden_mm']:.0f} mm.",
                "Kabuk kütlesi tabloda 20 kg tahminle duruyor; v9 hedefi kabuk + camlar ≤18 kg, ama monolitik karbonla ≈32 kg'a çıkabilir (R2)."),
          detay(), img(F["kutle"], 150, "Şekil 3.3 — Kütle dağılımı (sürücü dahil) [Hesap, kalemlerin bir kısmı VARSAYIM]", 72),
          tablo([["Ölçü", "Değer", "Kural"], ["Uzunluk × genişlik × yükseklik", "3250 × 1219 × 1210 mm (aynalarla 1232)", "Md. 45 ✓"],
                 ["Dingil / iz", "2000 / 1080 mm", "ön iz ≥1000 ✓"], ["Yerden yükseklik", "şase ≈144 mm, kabuk alt kenarı ≈119 mm", "≥100 ✓"],
                 ["Dönüş yarıçapı (dış teker)", "5,65 m", "≤6 m hedef ✓"], ["Ön / arka aks yükü", f"{KT['on_aks_kg']:.0f} / {KT['arka_aks_kg']:.0f} kg", "—"],
                 ["Yaysız kütle", "38,3 kg (köşe başına ≈7,1–7,4 kg + salıncak payı)", "—"]], [56, 80, 36]),
          PageBreak()]

    # 4.2 şase
    h += [H2("3.2 Şase"),
          *ozet("6061-T6 alüminyum Ø30×2 boru uzay kafes; 105 boru, 56,9 m, ≈26 kg [Hesap]. Taban 1 mm alüminyum sacla tamamen kaplı.",
                "FEM bütün yük durumlarında geçti: 1 g SF 3,93; 3 g çukur SF 1,31; burulma 706 N·m/°; 700 N tavan yükünde en kötü SF 1,70 (v4).",
                "Hesap yöntemi bağımsız bir çözücüyle (PyNite) 10⁻¹¹ mm farkla doğrulandı; kritik düğüm katı FEA ile ayrıca çözüldü ve köşebent kararı alındı.",
                "Üretim: kesim + balık ağzı → fikstür → punta → TIG kaynak → muayene → fiziksel testler (burulma, 700 N). Atölye seçimi G2'den önce."),
          detay(), img(MK / "sase_iso.png", 170, "Şekil 3.4 — Kaynaklı şase v4: 6061-T6 Ø30×2 kafes, taban ve bölme sacları, salıncak ve amortisör kulakları (V12)", 95),
          ikili(MK / "sase_ust.png", RS / "v12_sase_fem.png", "Şekil 3.5 — Şase üstten ve yük durumlarına göre güvenlik faktörleri [Hesap]", 58),
          H3("Kabul ölçütleri ve yük durumları"),
          tablo([["Durum", "Ölçüt", "Kaynağı"], ["1 g işletme (tam araç, 0,8 g fren, 0,8 g viraj)", "SF ≥2,0", "Mühendislik uygulaması"],
                 ["Madde 26d 700 N, 29d 200 N, 46j çeki", "Kalıcı iz yok (SF ≥1,0), hedef ≥1,5", "Şartname"], ["3 g çukur", "SF ≥1,0", "Mühendislik uygulaması"],
                 ["Burulma", "≥3 × yay roll rijitliği ≈600 N·m/°", "Öneri (kural değil)"], ["Kask–boru", "≥50 mm", "Şartname 26b"]], [70, 56, 46]),
          P("Malzeme: kaynaklı 6061-T6'nın akma değeri <b>103 MPa</b> alındı (Aluminum Design Manual, kaynak bölgesi); kaynaksız boru gövdesi 241 MPa. "
            "Bu, kaynak bölgesinin T6 sertliğini kaybetmesini en kötü durumla hesaba katar."),
          H3("FEM sonuçları (Timoshenko kiriş, bağımsız çözücüyle doğrulandı)"),
          tablo([["Durum", "v3.1", "v4 (güncel)", "Ölçüt", "Sonuç"], ["Şase kütlesi", "27,01 kg", "25,65 kg", "—", ""],
                 ["1 g işletme SF", "3,77", "3,93", "≥2,0", "✓"], ["3 g çukur SF", "1,26", "1,31", "≥1,0", "✓"],
                 ["Burulma rijitliği", "591 N·m/°", "706 N·m/°", "≥600", "✓"], ["700 N tavan, en kötü SF", "1,29", "1,70", ">1", "✓"],
                 ["Koltuk bağlantısı çökmesi", "3,69 mm", "2,82 mm", "—", ""], ["Çeki kancası 2,9 kN düz / 30°", "5,56 / 1,82", "—", ">1", "✓"]],
                [56, 28, 30, 28, 30]),
          H3("Kritik düğüm: katı FEA ve köşebent kararı"),
          img(OU / "dugum_kosebentli.png", 120, "Şekil 3.6 — Altı borunun birleştiği kabin köşesi: katı FEA, köşebentli [Hesap]", 62),
          tablo([["", "Köşebentsiz", "Köşebentli (3 mm, iki düzlem)"], ["Düğüm çevresi %99 gerilme", "92 MPa", "76 MPa"],
                 ["Akma (103 MPa) üstü hacim", "435 mm³", "145 mm³ (−%67)"], ["Yerel akmanın başladığı yük", "≈1,4 g", "≈1,7 g"]], [60, 50, 62]),
          P("Karar: kabin ön taban köşeleri, bölme köşeleri, burun–kabin geçişi, burun üst rayı ve çatı yan rayı–X düğümüne <b>uçları R≥10 mm "
            "yuvarlatılmış 3 mm köşebent</b>. Kaynakçıya: köşeleri dolduran düzgün iç köşe dikişi, uçta dikiş bitirmeme, penetrant muayenesi."),
          H3("Üretim planı (adım adım)"),
          adim([["Ş1", "Atölye seçimi (Yep Metal / Yeşilova / okul)", "Teklif karşılaştırma tablosu; 6061 TIG deneyimi kanıtı", "Kaptan · 14–21 Ara"],
                ["Ş2", "Malzeme: Ø30×2 6061-T6, 6 m boy", "56,9 m + %15 fire → 11 boy; taban sacı 1 mm ≈2,3 m²", "Mekanik · 21 Ara"],
                ["Ş3", "Kesim + balık ağzı (lazer boru ya da freze)", "105 boru, uç açıları kesim listesinden (CSV)", "Atölye · 4–10 Oca"],
                ["Ş4", "Fikstür (MDF/çelik tabla, düğüm blokları)", "Düğümler ±1 mm", "Mekanik · 4–10 Oca"],
                ["Ş5", "Punta → sıralı TIG kaynak (simetrik, çarpılmaya karşı)", "Köşegen farkı ≤3 mm", "Atölye · 11–24 Oca"],
                ["Ş6", "Köşebentler ve bütün braketler (salıncak, amortisör, kemer, kapı…)", "Braket listesi (Bölüm 3.2)", "Atölye · 25–31 Oca"],
                ["Ş7", "Muayene: ölçü + gözle + penetrant", "Hardpoint ±1,5 mm, çatlak yok", "Test · 1–3 Şub"],
                ["Ş8", "Fiziksel testler: burulma 500 N·m, 700 N, koltuk 2×850 N, kanca 2,9 kN", "Burulma ≥535 N·m/° (model −%20)", "Test · 3–7 Şub"]]),
          PageBreak()]

    # 4.3 süspansiyon
    v5 = json.loads((R / "out/susp_kinematik_v5.json").read_text())
    hp = v5["on"]["hardpoint"]
    h += [H2("3.3 Süspansiyon"),
          *ozet("Dört köşede çift salıncak + coilover; ön ve arka aynı köşe geometrisi (parça ortaklığı).",
                "İz 1080 mm'ye göre yeniden çözüldü (v5): salıncaklar 230 / 199 mm, KPI 7,15°, kaster 4°, bump steer ≈0°.",
                "Amortisör oranı 0,372 / 0,367'ye düştüğü için aynı teker rijitliğini (8,5 / 11,2 kN/m) korumak için yaylar <b>350 / 475 lb/in</b> "
                "olmalı [Hesap]. Doğal frekans ≈2,3 Hz (konforlu, kararlı).",
                "G1'de: v5 boylarıyla salıncak yükleri yeniden kontrol edilecek, yay ve coilover siparişi verilecek."),
          detay(), ikili(MK / "on_kose.png", MK / "arka_kose.png", "Şekil 3.7 — Ön köşe ve arka köşe: salıncaklar, coilover, porya, göbek, 7\" disk ve kaliper (V12)", 62),
          img(V12G / "v12_yan.png", 150, "Şekil 3.8 — Yandan: Michelin 95/80 R16 ve 5 kollu jant merkezi, kabuk teker kanatçıklarıyla (V12)", 80),
          img(F["susp"], 170, "Şekil 3.9 — v5 kinematiği: kamber, roll merkezi ve iz değişimi [Hesap]", 52),
          H3("Hardpoint tablosu (sol ön köşe, mm; sağ taraf z → −z)"),
          tablo([["Nokta", "x", "y", "z"]] + [[k, f(v[0], 1), f(v[1], 1), f(v[2], 1)] for k, v in hp.items()], [60, 37, 37, 38]),
          P("LF/LR: alt salıncak ön/arka pivot · UF/UR: üst salıncak pivotları · LBJ/UBJ: alt/üst rotil · WC: teker merkezi · TRo/TRi: rot dış/iç · SH_L/SH_U: amortisör alt/üst gözü.", "small"),
          H3("Yay ve frekans hesabı"),
          P("Teker rijitliği k<sub>teker</sub> = k<sub>yay</sub> × MR². Köşe başına yaylanan kütle kütle tablosundan: ön ≈39,8 kg, arka ≈53,2 kg [Hesap]. "
            "Doğal frekans f = (1/2π)·√(k<sub>teker</sub>/m)."),
          tablo([["", "Ön", "Arka"], ["Amortisör oranı MR (v5)", "0,372", "0,367"], ["Önerilen yay", "350 lb/in (61,3 N/mm)", "475 lb/in (83,2 N/mm)"],
                 ["Teker rijitliği", "8,5 N/mm", "11,2 N/mm"], ["Yaylanan kütle / köşe", "≈39,8 kg", "≈53,2 kg"], ["Doğal frekans", "≈2,3 Hz", "≈2,3 Hz"],
                 ["Coilover", "DNM Burner RCP2S 190×51 (alternatif Cane Creek Kitsuma)", "aynı"]], [52, 60, 60]),
          H3("Yükler ve parça boyutları (v1 yük tablosu; v5 boyları için G1'de yeniden kontrol)"),
          tablo([["Durum", "Alt rotil (N)", "Amortisör (N)", "Alt pivot (N)", "Alt salıncak σ / SF"], ["Ön statik", "499", "1170", "760", "54 MPa / 6,6"],
                 ["Ön 3 g", "1497", "3307", "2027", "146 MPa / 2,44"], ["Ön viraj 1,2 g", "2052", "2014", "456", "95 MPa / 3,74"],
                 ["Arka 3 g", "1753", "4475", "4655", "179 MPa / 1,98"], ["Arka viraj 1,2 g", "2146", "2526", "1574", "105 MPa / 3,38"]], [38, 30, 32, 30, 42]),
          P("Salıncaklar: alt bacak Ø25×2,5 + ara bağ Ø20×2, üst Ø20×2, E355+N dikişsiz çelik. Mafsallar: SKF GE 10 E küresel yatak, SKF SIKAC 10 M rot başı (statik SF ≥2,6)."),
          H3("Montaj ve ayar planı"),
          adim([["S1", "v5 salıncak yük kontrolü (230/199 mm)", "Bütün durumlarda SF ≥2 (3 g'de ≥1,8)", "Mekanik · 14–21 Ara"],
                ["S2", "Coilover ve yay siparişi (4 + yedek yay seti)", "350/400 ön, 450/500 arka yay", "Kaptan · 21 Ara"],
                ["S3", "Salıncak kesim + fikstürde kaynak", "Boy ±0,5 mm, rotil ekseni paralel", "Atölye · Oca"],
                ["S4", "Montaj, kamber/toe ayarı (ön −0,3° / arka 0°, toe 0±0,1°)", "Ayar tutanağı", "Mekanik · Şub"],
                ["S5", "Tartı ile yaylanan kütle ölçümü → yay son seçimi", "Statik sürüş yüksekliği ±3 mm", "Test · Şub"]]),
          PageBreak()]

    # 4.4 direksiyon
    h += [H2("3.4 Direksiyon"),
          *ozet("Kremayer-pinyon, kolon ortadan gelir; önde tek kardan mafsal. Ackermann ≈%70.",
                "Kremayer ±48 mm'de iç teker 23,6°, dış teker 20,7°; dış teker dönüş yarıçapı <b>5,65 m</b> (hedef ≤6 m). Stoper ±24,5°.",
                "Otonom sürüş için kolona kayışla bağlı NEMA 34 step motor; elektromanyetik kavrama enerjisizken açık → arızada araç elle sürülür (Madde 32d)."),
          detay(), ikili(RS / "v12_direksiyon.png", MK / "direksiyon_hatti.png", "Şekil 3.10 — Kaz kremayeri: stroka göre teker açısı ve bump steer [Hesap]; direksiyon hattı (V12)", 58),
          tablo([["Parametre", "Değer", "Kaynak"], ["Kremayer stroku (çalışma / stoper)", "±48 / ±50,5 mm", "[Hesap]"],
                 ["İç / dış teker açısı", "23,6° / 20,7°", "[Hesap]"], ["Dönüş yarıçapı (dış teker)", "5,65 m", "[Hesap], sim: gövde merkezi 5,45 m"],
                 ["Direksiyon simidi", "Ø320 mm", "Tasarım"], ["Otonom aktüatör", "NEMA 34 + kayış + elektromanyetik kavrama", "Mimari v1"],
                 ["Aktüatör dinamiği", "τ 0,10 s, ≤60°/s teker", "[VARSAYIM] — donanımda ölçülecek"]], [62, 60, 50]),
          PageBreak()]

    # 4.5 göbek teker
    h += [H2("3.5 Teker, göbek ve rulman"),
          *ozet("Lastik Michelin 95/80 R16 (SEM UC; Ø558, 500 kPa, yuvarlanma direnci 1,3 kg/t). Jant 16×2.15 Al + CNC 5 kollu merkez.",
                "Göbek: sabit porya (7075-T6) içinde DAC35720033 çift sıra rulman; dönen 42CrMo4 flanş, 4×M10 PCD 80; disk Ø160×3,5.",
                "Bütün parçalar 1,2 g viraj / 3 g çukur / 1 g fren durumlarında <b>SF ≥3,1</b>; flanş yorulmada sonsuz ömür (SF 1,76). Köşe başına yaysız kütle ≈7,1 kg.",
                "CNC sipariş paketi hazır (çizimler + STEP)."),
          detay(), img(MK / "gobek.png", 150, "Şekil 3.11 — Ön göbek grubu (teker sökülü): CNC porya, DAC35720033 rulman, 42CrMo4 flanş ve disk taşıyıcı, 7\" disk, PS-1 kaliper (V12)", 88),
          tablo([["Parça", "Kritik durum", "σ maks", "SF"], ["Porya (7075-T6)", "1,2 g viraj", "149 MPa", "3,4"],
                 ["Kollu merkez + flanş (gerçek yük yolu)", "1,2 g viraj", "161 MPa", "3,1"], ["Göbek flanşı boyun R5 (42CrMo4)", "1,2 g viraj", "174 MPa", "3,7 (yorulma 1,76)"],
                 ["Rulman DAC35720033", "L10, tipik sürüş", "—", "≈4,5 milyon km"], ["Saplamalar 4×M10 10.9", "Fren torku kayma", "—", "4,2"]], [62, 40, 30, 40]),
          P("Bütün göbek parçalarının imalat resimleri (porya, flanş, kollu merkez, disk taşıyıcı) Bölüm 6'da."),
          PageBreak()]

    # 4.6 fren
    fj = json.loads((R / "out/elektrik_fren_hesap.json").read_text())["fren"]
    h += [H2("3.6 Fren"),
          *ozet("2027 kuralı fren-by-wire'a izin vermez; pedal ana silindiri rijit bağlı olmalı (Madde 51). Çözümümüz: pedal → tandem <b>MC1</b>, "
                "otonom → motorlu <b>MC2</b>, ikisi <b>mekik valfte</b> birleşir; pedal her zaman önceliklidir.",
                f"0,8 g tasarım yavaşlamasında toplam tork {fj['toplam_tork_Nm']:.0f} N·m; hat basıncı ön ≈{fj['hat_basinci_on_bar']:.0f}, arka ≈{fj['hat_basinci_arka_bar']:.0f} bar; "
                f"pedal kuvveti {fj['pedal_ayak_kuvveti_N']} N. Park freni %20 eğimde {fj['park_egim20_tork_toplam_Nm']:.0f} N·m.",
                "Kural yorumu riski (R3): organizatöre yazılı soru gönderilecek; yedek plan pedalı çeken aktüatör."),
          detay(), img(F["fren"], 170, "Şekil 3.12 — Teker başına fren torku ve hat basıncı ihtiyacı [Hesap]", 58),
          ikili(EL / "fren_v1.png", MK / "burun_mc2_kremayer.png", "Şekil 3.13 — Fren mimarisi (MC1 + MC2 + mekik valf) ve burun: pedal kutusu, MC1, enine otonom fren ünitesi (V12)", 62),
          tablo([["Hesap", "Değer", "Not"], ["Ön aks dinamik payı (0,8 g)", f"%{fj['on_aks_dinamik_pay']*100:.0f}", "Yük transferi dahil"],
                 ["Ana silindir itmesi", f"{fj['ana_silindir_itme_N']} N", "Pedal oranıyla"], ["Otonom aktüatör, pedal eşdeğeri", f"0,3 g: {fj['otonom_aktuator_pedal_kuvveti_03g_N']} N · 0,8 g: {fj['otonom_aktuator_pedal_kuvveti_08g_N']} N", "STM32 #2 kapalı döngü"],
                 ["Disk", fj["disk"], "Madde 51c"], ["Aktüatör dinamiği", "ölü zaman 0,15 s, τ 0,20 s", "[VARSAYIM] — ölçülecek"]], [58, 58, 56]),
          PageBreak()]

    # 4.7 tahrik
    h += [H2("3.7 Tahrik"),
          *ozet("48 V, 1 kW fırçasız (hall'lü) motor + diferansiyel tek ünite (alındı, tartıldı: 7,5 kg [Ölçüm]). Diferansiyel çıkışı 450 dev/dk → "
                "Michelin Ø558 ile ≈47 km/sa tepe hız; seyir 25 km/sa.",
                "Aks milleri: iki iğne yataklı kardan + kayar kamalı ara mil; en büyük mafsal açısı 5,4°, kayma sınırında ara mil SF 2,02.",
                "Motor asma plakası 6 mm 6061-T6; tepe tork ×1,5 + 3 g + 0,8 g yanal durumda SF 3,17 [Hesap]."),
          detay(), img(MK / "arka_tahrik.png", 160, "Şekil 3.14 — Arka tahrik: motor-diferansiyel, asma plakalar, DIN 808 kardanlı aks milleri, akü tepsisi, SEM-G4 (V12)", 92),
          img(R / "rapor/tahrik_hat/tahrik_hat_1_izometrik.png", 160, "Şekil 3.14b — Motor çıkışından göbek flanşına güç yolu, parça etiketli (V12)", 92),
          img(F["tahrik"], 100, "Şekil 3.15 — Hız–devir ilişkisi [Hesap]", 55),
          tablo([["Kontrol", "Değer", "Sonuç"], ["Teker kayma sınırı torku", "149,4 N·m / teker", "Tasarım yükü"],
                 ["Ara mil kama kökü Ø16 (kayma sınırı)", "185,8 MPa", "SF 2,02 ✓"], ["Aynı yer, motor tepe torku 32 N·m", "39,8 MPa", "Yorulma SF ≈3,4 ✓"],
                 ["Kayar kama yüzey basıncı", "6,6 / 30,8 MPa", "Kayarken sınır ≈20 MPa"], ["Kritik devir", "39 311 dev/dk", "Çalışma 450 ✓"],
                 ["Asma plaka FEA", "87 MPa", "SF 3,17 ✓"]], [66, 50, 56]),
          P("Ölçülmeyi bekleyen: motorun gerçek tork eğrisi (tezgâh testi G4 öncesi) ve ünitedeki mekanik disk frenin sökülmesi (Madde 51)."),
          PageBreak()]

    # 4.8 sürücü bölmesi
    h += [H2("3.8 Sürücü bölmesi ve pasif güvenlik"),
          *ozet("Ekibin 174 cm / 70 kg sürücü modeli araca yerleştirildi; ADC ve Mileage duruşları ayrı kontrol edildi.",
                "PFD yarış koltuğu + 5 noktalı kemer (FIA 8853), kulaklar şaseye kaynaklı; kask–boru ve kask–kabuk boşluğu 115 mm (≥50 ✓).",
                "Kapılar ≥500×800 mm; göğüs panelinde 7\" Nextion ekran."),
          detay(), ikili(MK / "kokpit.png", MK / "kabin_ust.png", "Şekil 3.16 — Kokpit: sürücü, koltuk, 5 noktalı kemer, direksiyon; kabin üstten (V12)", 64),
          ikili(MK / "kabuksuz_yan.png", OU / "oturma_basinci_adc.png",
                        "Şekil 3.17 — 174 cm sürücü yerleşimi ve oturma basıncı haritası [Hesap]", 58),
          
          PageBreak()]

    # 4.9 kabuk
    h += [H2("3.9 Dış kabuk"),
          *ozet("Çok parçalı karbon GT gövde. v8 CAD + STEP depoda; v9 (A direği, silecek, amber pençe sinyaller, gömme kapı kolu, aletsiz bagaj paneli) "
                "Blender'da kaptan onayı aldı ve CAD'e aktarılıyor.",
                "Kütle hedefi kabuk + camlar ≤18 kg: büyük panellerde 2 kat karbon + 3–5 mm köpük çekirdek (sandviç), bağlantı bölgeleri 3 mm monolitik, camlar 3 mm PC.",
                "Kalıp ve laminasyon Konya'da: A-yüzey, 2–3 mm derzler, 20 mm flanşlar, iç takviyeler ve LED cepleri devir paketiyle."),
          detay(), ikili(V9 / "gt_on_34.png", V9 / "gt_arka_34.png", "Şekil 3.18 — Ön ve arka üç çeyrek (Blender, son tasarım v10)", 60),
          ikili(V12G / "v12_on34.png", V12G / "v12_arka34.png", "Şekil 3.19 — Aynı tasarım mühendislik modelinde (V12 CAD): ışık bandı, pençeler, tampon, plaka, difüzör", 58),
          tablo([["v9 değişikliği", "Neden (kural)"], ["A direği (≈70 mm, mat karbon)", "Kapı ön-üst kenarı, karbon bağ, Madde 28a görüş"],
                 ["Ön cam sileceği", "Madde 46g, 52b–c"], ["Amber pençe sinyaller + ön sinyal; ışık bandı konum + fren", "Madde 50"],
                 ["Gömme kapı kolu (dıştan tek hareket)", "Madde 30c"], ["Aletsiz bagaj paneli (arka cam, 4 kelebek mandal)", "Madde 46h"]], [86, 86]),
          adim([["K1", "v9 CAD: tam montaj, çakışma 0, kural ölçüm betikleri", "out/*.json kayıtları", "Kabuk · 7–21 Ara"],
                ["K2", "Parça parça alan ve kütle tablosu", "Kabuk + cam ≤18 kg hedefiyle kıyas", "Kabuk · 21 Ara"],
                ["K3", "Konya devri: A-yüzey, derz, flanş, takviye, kalıp sırası", "Devir paketi + toplantı", "Kaptan · Oca"],
                ["K4", "Kalıp + laminasyon + kürleme", "Parça ölçü kontrolü", "Konya · Oca–Mar"],
                ["K5", "Montaj: Dzus, menteşe, camlar, lambalar, silecek", "Madde 46/50/52 listesi", "Kabuk · Mar"]]),
          PageBreak()]

    # 4.10 malzeme listesi mekanik
    h += [H2("3.10 Mekanik malzeme listesi ve tedarik"),
          *ozet("Üretilecek parçalar (şase, salıncak, porya, göbek, aks milleri, braketler) ve satın alınacaklar ayrıldı. Uzun teslimli kalemler "
                "(coilover, Michelin lastik, rulman, kardan mafsal) G2'den önce sipariş edilir.",
                "Malzeme, standart, ısıl işlem ve yüzey işlemiyle tam liste depoda (out/malzeme_listesi.csv, 130 kalem)."),
          detay(),
          tablo([["Kalem", "Adet", "Özellik", "Yöntem", "Teslim [VARSAYIM]"],
                 ["6061-T6 boru Ø30×2", "11 boy × 6 m", "Şase, 56,9 m + fire", "Satın alma", "1–2 hafta"],
                 ["5754 / 6061 sac", "≈2,5 m²", "Taban 1 mm, bölme, kulaklar", "Lazer kesim", "1 hafta"],
                 ["E355+N dikişsiz boru", "Ø25×2,5 / Ø20×2", "Salıncaklar", "Kesim + kaynak", "2 hafta"],
                 ["Coilover DNM RCP2S 190×51", "4 (+yay seti)", "350 / 475 lb/in", "Satın alma", "3–6 hafta"],
                 ["Michelin 95/80 R16", "4 + 2 yedek", "SEM UC lastiği", "Satın alma", "4–8 hafta"],
                 ["Jant 16×2.15 Al", "4", "BSD 406", "Satın alma", "2–4 hafta"],
                 ["Rulman DAC35720033", "4 + 1", "Çift sıra açısal", "Satın alma", "1–2 hafta"],
                 ["Porya, kollu merkez (7075-T6)", "4 + 4", "CNC paketi", "CNC fason", "3–4 hafta"],
                 ["Göbek flanşı, aks parçaları (42CrMo4 +QT)", "4 + set", "Islah + kama", "CNC fason", "3–4 hafta"],
                 ["Rotil SKF GE 10 E / rot başı SIKAC 10 M", "16 / 8", "Salıncak ve rot", "Satın alma", "1–2 hafta"],
                 ["Kardan mafsal DIN 808 iğne yataklı", "4", "Delik 20, Ø40", "Satın alma", "2–3 hafta"],
                 ["Fren: disk Ø160, kaliper, tandem MC1, MC2, mekik valf, hatlar", "4 / 4 / 1 / 1 / 1", "DOT 4, ≥100 bar", "Satın alma", "2–4 hafta"],
                 ["Kremayer-pinyon + kolon + simit Ø320", "1", "Merkez girişli", "Satın alma + uyarlama", "2–3 hafta"],
                 ["PFD koltuk + 5 noktalı kemer", "1 + 1", "FIA 8853", "Satın alma", "2–4 hafta"]], [56, 22, 40, 26, 28]),
          P("Genel görünüş ve parça resimleri Bölüm 6'da (en son STEP'ten üretildi)."), PageBreak()]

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
                 ["NEMA 34 + sürücü + kavrama", "1", "Direksiyon", "Seçilecek"], ["MC2 motorlu ana silindir + basınç sensörü", "1 + 1", "0–100 bar", "Seçilecek"],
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

    # ============================================================ 6 teknik resimler
    def cizim(pdf, sayfa=None, cap=""):
        yol = pdf_sayfalari(pdf, Path(pdf).stem, dpi=150)
        if sayfa is not None: yol = [yol[sayfa]] if len(yol) > sayfa else []
        return [img(y, 172, cap, 236) for y in yol]
    h += [H1("6. Teknik resimler"),
          *ozet("Resimler V12 CAD modelinden projeksiyonla üretildi: model değişince resim de aynı kaynaktan yeniden üretilir. Tam set "
                "<b>V12 çizim paketi</b>nde (34 sayfa: genel görünüş, şase, salıncaklar, rot, kremayer braketi, otonom fren ünitesi, kemer kulakları, "
                "tahrik, göbek CNC). Burada sunum için seçilmiş paftalar var.",
                "Bütün resimler ISO 2768-m genel toleransla, üçüncü açı izdüşümle; ölçüler mm. Tam boy PDF'ler depoda: rapor/plan/cizim/ ve cizim/."),
          PageBreak()]
    for png, cap in ((CZ / "VCN-v12-000_genel_dikey.png", "VCN-v12-000 Rev A — Genel görünüş (kabuksuz), V12 CAD, 1:15"),):
        if Path(png).exists(): h += [img(png, 172, cap, 236), PageBreak()]
    h += cizim(CZ / "VCN-v8-100_sase.pdf", 0, "VCN-v8-100 Rev B — Kaynaklı şase v4 + 46h sökülebilir boru") + [PageBreak()]
    for pdf, sf, cap in ((CZ / "VCN-v11-210_alt_salincak_v11_on_sol.pdf", None, "VCN-v11-210 Rev C — Ön sol alt salıncak Ø25×3,5 (coilover gözü pivota)"),
                         (CZ / "VCN-v11-220_ust_salincak_v11_on_sol.pdf", None, "VCN-v11-220 Rev B — Ön sol üst salıncak"),
                         (CZ / "VCN-v12-430_kremayer_braketi.pdf", None, "VCN-v12-430 Rev A — Kremayer braketi"),
                         (CZ / "VCN-v12-445_mc2_aktuator_unitesi.pdf", None, "VCN-v12-445 Rev B — Otonom fren (MC2) aktüatör ünitesi, montaj"),
                         (CZ / "VCN-v12-445_mc2_aktuator_parcalari.pdf", 0, "VCN-v12-445-A1 — Aktüatör kabı parçası"),
                         (CZ / "VCN-v12-440_mc2_besik_braketi.pdf", None, "VCN-v12-440 Rev B — MC2 ünitesi taban plakası (enine)"),
                         (CZ / "VCN-v12-500_arka_tahrik_montaji.pdf", None, "VCN-v12-500 Rev A — Arka tahrik montajı (balonlu, parça listeli)"),
                         (CZ / "VCN-v12-505_kardan_mafsal.pdf", None, "VCN-v12-505 Rev A — Kardan mafsal DIN 808 20/42/82")):
        if Path(pdf).exists(): h += cizim(pdf, sf, cap) + [PageBreak()]
    for i, cap in ((0, "Göbek CNC — Porya ön (7075-T6)"), (2, "Göbek CNC — Göbek flanşı ön (42CrMo4)"), (4, "Göbek CNC — Kollu merkez (7075-T6)"),
                   (5, "Göbek CNC — Disk taşıyıcı ön")):
        h += cizim(R / "cizim/gobek_cnc_parcalari.pdf", i, cap) + [PageBreak()]

    # ============================================================ 7 web sitesi
    FW = FO
    h += [H1("7. Web sitesi"),
          *ozet("Vaccino'nun tanıtım ve mühendislik platformu: araç 3B olarak döndürülüp parça parça incelenebiliyor; mekanik, elektrik ve yazılım "
                "sayfaları, sezon kartları ve v8 tasarım galerisi yayında.",
                "Yazılım bölümü 6 Aralık'ta tamamlandı: mimari ve yol haritası panosu, simülasyon, konumlama, algılama, planlama ve güvenlik sekmeleri.",
                "Sıradaki güncelleme: sitedeki 3B model hâlâ v3.1 mekanik montajı; v8 montajı (PFD koltuk, v5 süspansiyon, v4 şase) GLB olarak siteye alınacak. [Plan: G1 sonrası]"),
          ikili(FW / "site_ana.png", FW / "site_yazilim.png", "Şekil 7.1 — Ana sayfa (3B araç) ve yazılım bölümü: mimari ve yol haritası", 52),
          ikili(FW / "site_mekanik.png", FW / "site_elektrik.png", "Şekil 7.2 — Mekanik ve elektrik sayfaları: 3B yerleşim üzerinde parça parça inceleme", 52),
          img(FW / "site_galeri.png", 150, "Şekil 7.3 — Tasarım v8 galerisi", 70), PageBreak()]

    # ============================================================ 8 test
    h += [H1("8. Entegrasyon ve test planı"),
          *ozet("Testler V-modelinin sağ kolunu izler: birim → alt sistem → araç → yarış. Her testin bir geçme ölçütü ve kapı bağlantısı var.",
                "Fiziksel testler simülasyon varsayımlarını (aktüatör gecikmeleri, yay oranları, enerji tüketimi) ölçümle değiştirir; ölçülen her değer "
                "simülasyon paketine geri yazılır."),
          detay(),
          tablo([["Test", "Neyi doğrular", "Geçme ölçütü", "Kapı"], ["Hücre gerilimi", "Akü kimyası, 60 V", "LFP 3,3–3,4 V dinlenmiş", "G1"],
                 ["Şase ölçü + burulma + 700 N", "FEM ve Madde 26d", "≥535 N·m/°, kalıcı iz <0,5 mm", "G3"], ["Süspansiyon tartı + ayar", "Yay seçimi", "Sürüş yüksekliği ±3 mm", "G3"],
                 ["Fren tek pedal + %20 eğim", "Madde 51", "Kilitlenme yok, eğimde durur", "G3"], ["Acil durdurma zinciri", "Madde 37", "Her butonda kontaktör açılır", "G4"],
                 ["SEM-G4 tezgâh", "Akım kontrolü, korumalar", "T06/T10/T12 gerçek donanımda", "G4"], ["Aktüatör gecikmesi", "Sim varsayımları", "Ölçülen değerler sim'e yazıldı", "G4"],
                 ["Enerji turu", "Joulemetre, güç bütçesi", "Seyir ≤250 W [hedef]", "G6"], ["Otonom senaryolar", "ADC görevleri", "3 tam tur, durma 20/20", "G6"],
                 ["Muayene provası", "Bütün kurallar", "Bölüm 11 eksiksiz", "G7"]], [40, 42, 60, 30]),
          ikili(R / "export/minyatur_v8/gorseller/minyatur_kabuksuz.png", R / "export/minyatur_v8/gorseller/minyatur_montaj.png",
                "Şekil 8.1 — Masa üstü minyatür (1:10): tanıtım ve eğitim için şase, alt takım ve kabuk", 54),
          PageBreak()]

    # ============================================================ 8 bütçe tedarik
    h += [H1("9. Tedarik, bütçe ve sponsorluk"),
          *ozet("Bütçe kalem bazında izlenir; kesinleşen tek kalem bugün SEM-G4 (≈23 300 ₺, 5 kart). Diğer kalemler için teklif toplanıyor.",
                "Şase üretimi için Yep Metal ve Yeşilova ile görüşülüyor; kompozit (Kordsa, DowAksa) ve OİB üyeleri öncelikli sponsor adayları.",
                "Uzun teslimli kalemler (Jetson, LiDAR, coilover, lastik) G2'den önce sipariş edilmeli; aksi hâlde takvimi en çok bunlar kaydırır."),
          detay(),
          tablo([["Bütçe kalemi", "Kapsam", "Durum"], ["Şase üretimi", "Malzeme + kesim + kaynak + braket", "Teklif bekleniyor (Yep Metal, Yeşilova)"],
                 ["Süspansiyon + direksiyon", "Coilover, mafsallar, kremayer", "Katalog fiyatları toplanıyor"], ["Teker / göbek / fren", "Lastik, jant, CNC, fren seti", "CNC teklifi bekleniyor"],
                 ["Kabuk", "Kalıp, karbon, reçine, camlar, lambalar", "Konya ile görüşülecek"], ["Elektrik", "Hücreler, BMS, kontaktör, kablo, DC-DC", "Seçim G1"],
                 ["SEM-G4", "5 kart PCB + SMT + bileşen", "≈23 300 ₺ [VARSAYIM birim fiyat]"], ["Otonom donanım", "Jetson, LiDAR, ZED, GPS-RTK", "Sponsor/tedarik"],
                 ["Yarış ve lojistik", "Kayıt, ulaşım, konaklama", "Resmî takvim bekleniyor"]], [40, 68, 64]),
          tablo([["Sponsor adayı", "İhtiyaç", "Gerekçe"], ["OİB", "Nakdi, üye firmalar", "Takımın adı; mevcut destekçi"], ["Kordsa / DowAksa", "Karbon kumaş / elyaf", "Öğrenci araç takımlarına kompozit desteği geçmişi"],
                 ["Yeşilova / Yep Metal", "Şase üretimi", "Alüminyum işleme; masadaki seçenekler"], ["Michelin", "SEM lastikleri", "Yarışın lastik markası [doğrulanacak]"],
                 ["Anthropic", "Claude planı / API kredisi", "Mühendislik süreçlerinde kullanılan araç"]], [40, 50, 82]),
          PageBreak()]

    # ============================================================ 9 risk
    h += [H1("10. Riskler ve önlemler"),
          *ozet("Dokuz risk izleniyor; üçü kırmızı bölgede (R1 video, R2 kabuk kütlesi, R3 fren kural yorumu). Her riskin sahibi ve tetik ölçütü var; "
                "haftalık toplantıda gözden geçirilir."),
          detay(), img(F["risk"], 110, "Şekil 10.1 — Risk matrisi (olasılık × etki)", 80),
          tablo([["No", "Risk", "Önlem", "Sahibi"], ["R1", "Robotaksi videosu geç kalır", "Sim'de erken olgunluk; video planı Mart'ta; şablon tarihinden 3 hafta önce çekim", "Kaptan"],
                 ["R2", "Kabuk kütlesi ≈32 kg'a çıkar", "Sandviç laminat; parça parça kütle tablosu K2; hedef ≤18 kg", "Kabuk"],
                 ["R3", "Mekik valf kural yorumu (51c)", "Organizatöre yazılı soru; yedek: pedalı çeken aktüatör", "Mekanik"],
                 ["R4", "Hücre kimyası LFP değil", "G1'de ölçüm; gerekirse 14s dizilim", "Elektronik"],
                 ["R5", "Şase atölyesi gecikir", "İki atölyeden teklif; okul atölyesi yedek", "Kaptan"],
                 ["R6", "SEM-G4 ilk kart hatası", "5 kart partisi; adım adım bring-up; ticari yedek sürücü", "Elektronik"],
                 ["R7", "Sensör tedariki gecikir", "Sipariş G2 öncesi; sim'de geliştirme sürer", "Kaptan"],
                 ["R8", "Kabuk üretimi uzar", "Yürür şaseyle testler kabuksuz sürer", "Kabuk"],
                 ["R9", "Açık alanda konumlama zayıf", "RTK + LiDAR füzyonu; pist haritası", "Yazılım"]], [10, 46, 92, 24]),
          H2("10.1 Kararı bekleyen konular"),
          tablo([["Konu", "Seçenekler", "Karar tarihi [Plan]"], ["Şase üretim yeri", "Yep Metal · Yeşilova · okul atölyesi", "21 Ara"],
                 ["Coilover markası", "DNM RCP2S · Cane Creek Kitsuma", "21 Ara"], ["Hücre kimyası / dizilim", "15s3p LFP · 14s NMC", "21 Ara (ölçümle)"],
                 ["STM32 modeli ve BMS", "F103/F4/G4 · BMS modeli", "21 Ara"], ["Kabuk laminatı", "Sandviç · monolitik", "K2 kütle tablosuyla"]], [48, 76, 48]),
          PageBreak()]

    # ============================================================ 10 kural
    h += [H1("11. Teknik muayene kontrol listesi"),
          *ozet("Muayeneyi ilk denemede geçmek için kurallar madde madde araca bağlandı; açık kalanlar v9 kabukla kapanıyor."),
          detay(),
          tablo([["Madde", "Şart", "Vaccino'daki karşılığı", "Durum"],
                 ["26b / 26d", "Kask ≥50 mm; 700 N kalıcı iz yok", "115 mm; SF 1,70", "✓ (test G3)"], ["27", "Sürücü–akü/motor bölmesi", "Bölme sacı", "✓"],
                 ["28a", "±90° doğrudan görüş", "v9 A direği ile göz noktası taraması", "v9 CAD"], ["30c", "Kapı tek hareketle içten/dıştan", "Gömme kol", "v9 CAD"],
                 ["32d", "Otonom direksiyon arızada elle", "Kavrama enerjisizken açık", "✓"], ["37", "Acil durdurma seri döngü", "Kontaktör", "✓ (test G4)"],
                 ["45", "Ölçüler", "3250 × 1219 × 1210", "✓"], ["46", "Kapı, bagaj, gövde, çeki kancası", "v9: bagaj paneli, kapı şablonu", "v9 CAD"],
                 ["48b", "Teker hiçbir şeye değmez", "Min. 32,9 mm (v3.2); v9 liner ile yeniden", "v9 CAD"], ["50", "Aydınlatma", "Far, sinyal, konum, fren, dörtlü ikaz", "v9 CAD"],
                 ["51", "Fren", "4 disk, MC1 + MC2 + mekik valf", "✓ / R3"], ["52", "Silecek", "v9'da tek kol", "v9 CAD"],
                 ["56–57", "Elektrik güvenliği", "60 V / 1000 Wh, BMS, çelik tepsi", "✓ (ölçüm G1)"], ["IV-412", "Otonom güvenlik", "Pedal sensörü, turuncu lamba", "✓"]],
                [16, 50, 70, 36]),
          Spacer(1, 4 * mm), img(V9 / "gt_on.png", 120, "Şekil 11.1 — Vaccino önden (son tasarım v10)", 70), PageBreak()]

    # ============================================================ 11 sonuç
    h += [H1("12. Sonuç"),
          alinti("“Her parçası hesaplanmış, her işi takvime bağlanmış, her riski sahiplenilmiş bir araç.”"),
          P("Vaccino sezona tasarımı büyük ölçüde tamamlanmış ve hesaplarla doğrulanmış olarak giriyor. Bu plan, kalan yolu yedi kalite kapısına "
            "böler ve her kapının neyle geçileceğini önceden yazar. Kritik yol açıktır: şase üretimi, yürür şase, ilk sürüş ve otonom tam tur. "
            "Kabuk ve otonom yazılım bu yola paralel ilerler; biri gecikse bile diğerleri durmaz."),
          P("İdareden beklentimiz dört başlıkta toplanır: şase üretim yerinin onayı, kompozit kabuk için kalıp ve malzeme desteği, otonom donanımın "
            "tedariki ve güvenli bir test alanı. Bu dördü sağlandığında plan, Mayıs başında muayeneye hazır bir araç üretir."),
          H1("Ekler"),
          tablo([["Ek", "Belge", "Depodaki yeri"], ["A", "Şase analiz raporu", "RAPOR_sase_analiz.md"], ["B", "Süspansiyon raporu", "RAPOR_suspansiyon.md, out/susp_kinematik_v5.json"],
                 ["C", "Göbek / teker / fren raporu ve CNC resimleri", "RAPOR_gobek.md, cizim/"], ["C2", "v8 teknik resim seti (bu rapordan)", "rapor/plan/cizim/, araclar/teknik_resim_v8.py"], ["D", "Tahrik raporu", "RAPOR_tahrik.md"], ["E", "Elektrik mimarisi ve hesaplar", "elektrik/, out/elektrik_fren_hesap.json"],
                 ["F", "Malzeme listesi (130 kalem) ve kesim listesi (105 boru)", "out/malzeme_listesi.csv, export/kesim_listesi_v32.csv"],
                 ["G", "v8 STEP, v9 tasarım notu", "export/vaccino_v8/, DEVIR/12_V9_KABUK_TASARIM_NOTU.md"], ["H", "Simülasyon paketi", "sim_v7/"],
                 ["I", "SEM-G4 paketi", "girdiler/SEM-G4_Surucu_rev0.2.zip"]], [10, 80, 82])]
    return h

if __name__ == "__main__":
    yol = ROOT / "rapor" / "plan" / "Vaccino_Sezon_Planlama_Raporu.pdf"; yol.parent.mkdir(parents=True, exist_ok=True)
    yap(yol, META, hikaye()); print(yol)
