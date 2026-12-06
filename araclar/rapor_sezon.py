"""Vaccino 2026–2027 sezon durum raporu (idareye). Şablon altyapısı: rapor_ortak.py.
Çalıştır: python3 araclar/rapor_sezon.py  →  rapor/sezon/Vaccino_Sezon_Durum_Raporu_2026-12.pdf"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from rapor_ortak import *

R = ROOT
V8 = R / "tasarim/gt3d/render/v8"
CAD8 = R / "export/vaccino_v8/goruntu"
META = dict(baslik="Sezon Durum Raporu 2026–2027",
            alt="Shell Eco-marathon 2027 (Urban Concept · ADC + Mileage) ve TEKNOFEST Robotaksi 2027 (Özgün Araç) — "
                "mekanik, dış kabuk, elektrik-elektronik ve otonom yazılımın 6 Aralık 2026 itibarıyla durumu",
            no="VCN-RPT-010", rev="A", tarih="6 Aralık 2026")
ONAY = [["Hazırlayan", "OİB VACCİNO mekanik · elektronik · yazılım ekipleri", "06.12.2026", ""],
        ["Kontrol", "Takım kaptanı", "06.12.2026", ""],
        ["Onay", "Hasan Aras Aslan · Takım Kaptanı", "", ""]]
REV = [["A", "06.12.2026", "İlk yayın: sezon başı durum, tasarım dondurma (v8), takvim, ihtiyaçlar"]]
DAG = [["Okul idaresi", "Sezon planının ve ilerlemenin onayı, kaynak ve izin talepleri"],
       ["Takım içi (mekanik, elektronik, yazılım)", "Ortak referans: güncel araç sürümü, arayüzler, açık işler"],
       ["Sponsor / tedarikçi görüşmeleri (özet bölümler)", "Projenin olgunluğunu gösterme"]]

def img(p, w=170, cap=None, maxh=110):
    return resim(p, w, cap, maxh)

def ilk_var(*yollar):
    for p in yollar:
        if Path(p).exists(): return p
    return yollar[-1]

def hikaye():
    h = [NextPageTemplate("normal")] + kapak_icerik(META, ONAY, REV, DAG) + [PageBreak()]
    h += [P("İçindekiler", "h1")] + icindekiler()[1:] + [PageBreak()]

    # ------------------------------------------------------------------ 0. Yönetici özeti
    h += [H1("0. Yönetici özeti"),
          P("Vaccino, OİB VACCİNO takımının 2027 sezonu için baştan tasarladığı, batarya-elektrikli, sürücülü ve otonom sürüşe hazır "
            "bir şehir aracıdır. Aynı araç iki yarışmaya girecek: <b>Shell Eco-marathon 2027</b> Urban Concept sınıfı (Otonom Sürüş "
            "Görevi <i>ADC</i> ve verimlilik koşusu <i>Mileage</i>) ve <b>TEKNOFEST Robotaksi 2027</b> Özgün Araç kategorisi."),
          P("Sezonun ilk üç ayında aracın bütün mekanik sistemleri dijital ortamda tasarlandı, hesaplandı ve birbirine bağlandı. "
            "Bugün elimizde <b>her parçası bir yere bağlı, çakışma kontrolünden geçmiş, 3250 × 1232 × 1210 mm (aynalar dahil) boyutlarında tam bir araç "
            "modeli</b> var. Bu modelden üretim çizimleri, CNC sipariş paketi, kesim listesi, simülasyon modeli ve 3B baskı minyatürü "
            "doğrudan üretiliyor. Elektrik mimarisi kural maddeleriyle eşleştirilerek kuruldu; motor sürücü kartı (SEM-G4) takımın "
            "kendi tasarımı. Yazılım ekibi, Polonya'daki yarışma pistini 1:1 ölçekte simülasyona aktardı ve aracımızın gerçek "
            "ölçülerindeki dijital ikizini sensörleriyle birlikte sürüyor."),
          tablo([["Alan", "Durum (6 Aralık 2026)", "Olgunluk"],
                 ["Şase", "v4: 6061-T6 Ø30×2 boru kafes, 25,65 kg; FEM: 1 g SF 3,93, burulma 706 N·m/°, 700 N tavan SF 1,70", "Tasarım bitti · üretime hazır"],
                 ["Süspansiyon / direksiyon", "v5: çift salıncak, iz 1080 mm; bump steer ≈0; dönüş yarıçapı 5,65 m (kural ≤6 m)", "Tasarım bitti · yay seçimi güncellenecek"],
                 ["Göbek / teker / fren", "v2: CNC göbek, 16\" Michelin; 4 disk hidrolik, pedal MC1 + otonom MC2 + mekik valf", "CNC paketi hazır"],
                 ["Tahrik", "48 V 1 kW motor + diferansiyel, kardan mafsallı aks milleri", "Motor alındı · montaj tasarımı bitti"],
                 ["Dış kabuk", "v8: GT tarzı çok parçalı karbon kabuk, tasarım onaylandı, CAD'e aktarıldı", "Kalıp/üretim hazırlığına geçiş"],
                 ["Elektrik", "Mimari v1: 15s3p LiFePO₄ (≤54,75 V, ≈864 Wh), kontaktörlü acil durdurma, joulemetre", "Mimari bitti · demet çizimi sürüyor"],
                 ["Motor sürücü (SEM-G4)", "Takımın kendi kartı; rev0.2, kutu 150×110×40 mm", "Son düzeltmeler"],
                 ["Otonom yazılım", "Gazebo'da 1:1 pist, sensör simülasyonu, FAST-LIO2, Lanelet2, ROS 2", "Altyapı hazır · konumlama sürüyor"],
                 ["Robotaksi raporları", "2027 TYF ve KTR taslakları yazıldı", "Şubat şablonlarını bekliyor"],
                 ["Web sitesi", "Etkileşimli 3B araç, kinematik ve elektrik animasyonları, yazılım bölümü", "Yayında"]],
                [34, 104, 40]),
          Spacer(1, 3 * mm),
          NOT("<b>Önemli:</b> Bu rapordaki sayısal değerlerin kaynağı her yerde belirtilmiştir: <b>[Hesap]</b> CAD/FEM/kinematik çıktısı, "
              "<b>[Ölçüm]</b> fiziksel ölçüm, <b>[Beyan]</b> üretici ya da ekip bilgisi, <b>[VARSAYIM]</b> doğrulanacak tahmin. Hesap sonuçları "
              "fiziksel test yerine geçmez; fiziksel doğrulama planı Bölüm 8'dedir."),
          PageBreak()]

    # ------------------------------------------------------------------ 1. Takım ve hedefler
    h += [H1("1. Takım, yarışmalar ve sezon hedefleri"),
          H2("1.1 Yarışmalar"),
          tablo([["Yarışma", "Kategori", "Ne isteniyor", "Bizim hedefimiz"],
                 ["Shell Eco-marathon 2027", "Urban Concept · batarya elektrikli",
                  "Kurallara uygun, teknik muayeneden geçen şehir aracı; en az enerjiyle en uzun yol (km/kWh)",
                  "Teknik muayeneyi ilk denemede geçmek; Mileage'da geçerli koşu"],
                 ["", "Autonomous Driving Challenge (ADC)", "Pistte otonom görevler: rota takibi, engel, STOP ve turuncu çizgide 3,5 m içinde durma",
                  "1,33 km'lik pisti tamamen otonom bitirmek"],
                 ["TEKNOFEST Robotaksi 2027", "Özgün Araç", "TYF → KTR → test videosu → final parkur",
                  "2026'da test videosu aşamasında elendik; bu yıl videoyu erken ve sağlam hazırlamak"]],
                [36, 36, 58, 48]),
          H2("1.2 Takım yapısı"),
          P("Takım üç teknik ekip ve kaptanlıktan oluşur. Kişisel bilgiler yarışma kuralları gereği raporlarda yer almaz."),
          tablo([["Ekip", "Sorumluluk", "Bu sezonki ana çıktılar"],
                 ["Kaptanlık", "Takvim, kararlar, idare ve sponsor ilişkileri, tasarım onayı", "Sezon planı, tasarım kararları, tedarikçi görüşmeleri"],
                 ["Mekanik", "Şase, süspansiyon, direksiyon, fren, tahrik, kabuk, üretim", "Tam araç CAD (v8), FEM, kinematik, CNC paketi, kesim listesi"],
                 ["Elektrik-elektronik", "Akü, güç zinciri, acil durdurma, SEM-G4 motor sürücü, STM32 düğümleri", "Mimari v1, SEM-G4 rev0.2, fren/direksiyon aktüatör mimarisi"],
                 ["Yazılım", "Algılama, konumlama, planlama, kontrol, simülasyon", "Gazebo pisti, sensör füzyonu, FAST-LIO2, Lanelet2 haritası"]],
                [32, 70, 76]),
          H2("1.3 Çalışma yöntemi"),
          P("Tasarımı dijital bir ana modelde topladık. Şase, süspansiyon, kabuk ve elektronik parçaları aynı koordinat sistemindeki tek bir "
            "montajda bir araya gelir; her değişiklikten sonra çakışma, boşluk ve bağlantı kontrolü yeniden çalıştırılır. Böylece:"),
          *B(["Aynı ana modelden masa üstü 3B baskı minyatürü (1:10 ve 1:13) de üretildi: şase, salıncaklar, göbekler, alt takım ve "
              "içi boş kabuk ayrı parçalar hâlinde; tanıtım ve eğitim için.",
              "Bir ekibin değişikliği (ör. izin 1010'dan 1080 mm'ye çıkması) diğer ekiplere otomatik yansır: süspansiyon noktaları, kabuk genişliği "
              "ve yazılımın simülasyon modeli aynı kaynaktan yeniden üretilir.",
              "Kural uyumu madde numarasıyla izlenir (Bölüm 6).",
              "Tasarım kararları önce eskiz ve görsel üzerinde verilir, onaydan sonra CAD'e tek seferde aktarılır; zaman ve emek boşa gitmez.",
              "Her sürüm numaralanır (şase v4, süspansiyon v5, kabuk v8); geri dönüş ve karşılaştırma mümkündür."]),
          PageBreak()]

    # ------------------------------------------------------------------ 2. Araç genel
    h += [H1("2. Araç genel bakış"),
          img(ilk_var(CAD8 / "v8_-50_18.png", V8 / "gt_ref_34.png"), 170, "Şekil 2.1 — Vaccino v8: GT tarzı çok parçalı karbon kabuk, tam araç modeli", 95),
          tablo([["Ölçü", "Vaccino v8", "Kural (Bölüm I, Md. 45)", "Durum"],
                 ["Uzunluk", "3250 mm (v8 tamponla)", "2200–3500 mm", "✓"],
                 ["Genişlik", "1232 mm aynalar dahil (kabuk 1219 mm)", "1200–1300 mm", "✓ (68 mm pay)"],
                 ["Yükseklik (LiDAR dahil)", "1210 mm", "1000–1300 mm", "✓"],
                 ["Ön / arka iz", "1080 / 1080 mm", "ön iz ≥1000 mm", "✓"],
                 ["Dingil mesafesi", "2000 mm", "—", ""],
                 ["Dönüş yarıçapı (dış teker)", "5,65 m", "≤6 m (hedef)", "✓"],
                 ["Yerden yükseklik", "şase ≈144 mm, kabuk alt kenarı ≈119 mm", "≥100 mm", "✓"],
                 ["Toplam kütle (70 kg sürücü dahil)", "≈203 kg [Hesap, v3.2 tablosu]", "—", "v8 kabukla güncellenecek"],
                 ["Ağırlık dağılımı", "ön %45 / arka %55 [Hesap]", "—", ""],
                 ["Ağırlık merkezi yüksekliği", "411 mm [Hesap]", "—", ""]],
                [52, 56, 42, 28], vurgu=(2,)),
          PageBreak(),
          H2("2.1 Sürümlerin gelişimi"),
          tablo([["Tarih", "Sürüm", "Ne değişti", "Neden"],
                 ["30 Kas", "Şase v3.1", "Ø30×2 6061-T6 boru kafes, dingil 2000, iz 1010; ilk FEM", "Başlangıç tasarımı"],
                 ["2 Ara", "v3.2", "Kapı için D6 kaldırıldı, D16 eklendi; sürücü ve koltuk modeli; ilk simülasyon modeli", "Kapı ≥500×800 kuralı"],
                 ["3 Ara", "Fren Rev D", "Pedal MC1 + motorlu MC2 + mekik valf", "Brake-by-wire yasak, pedal rijit bağlı olmalı"],
                 ["4 Ara", "Şase v4", "Kabin kafesi GT kabuğa uyduruldu, 25 düğüm taşındı; FEM yeniden geçti", "Kabuğun içine sığmak"],
                 ["5 Ara", "Süspansiyon v5", "İz 1080, salıncaklar 230/199 mm, genişlik 1222", "Genişlik payı (1295 → 1222 mm)"],
                 ["5 Ara", "Kabuk v7", "Onaylı Blender tasarımı CAD'e aktarıldı (478 parça)", "Tasarım onayı"],
                 ["6 Ara", "Kabuk v8", "Yeni arka: oval maske, ışık bandı, aslan pençesi stoplar, ayrı tampon, içeri çekilmiş difüzör", "Arka görünüm bütünlüğü"]],
                [14, 24, 92, 48]),
          PageBreak()]

    # ------------------------------------------------------------------ 3. Mekanik
    h += [H1("3. Mekanik sistemler"),
          H2("3.1 Şase (v4)"),
          P("Şase, 6061-T6 alüminyum Ø30×2 mm borulardan kaynaklı bir uzay kafestir. Taban 1 mm alüminyum sacla tamamen kaplanır. Kabin kafesi, "
            "takla koruması (Madde 26) görevini de üstlenir. Analiz, Timoshenko kiriş elemanlarıyla yazdığımız FEM koduyla yapıldı ve bağımsız bir "
            "çözücüyle (PyNite) 10⁻¹¹ mm farkla doğrulandı. Altı borunun birleştiği kritik düğümler ayrıca katı model FEA ile incelendi."),
          tablo([["Durum", "v3.1", "v4 (güncel)", "Kabul ölçütü", "Sonuç"],
                 ["Şase kütlesi", "27,01 kg", "25,65 kg", "—", ""],
                 ["1 g işletme, güvenlik faktörü", "3,77", "3,93", "≥2,0", "✓"],
                 ["3 g çukur darbesi, SF", "1,26", "1,31", "≥1,0", "✓"],
                 ["Burulma rijitliği", "591 N·m/°", "706 N·m/°", "≥600 N·m/°", "✓"],
                 ["700 N tavan yükü (Md. 26d), en kötü SF", "1,29", "1,70", ">1 (kalıcı şekil değişimi yok)", "✓"],
                 ["Koltuk bağlantısı çökmesi", "3,69 mm", "2,82 mm", "—", ""],
                 ["Kask–boru / kask–kabuk boşluğu (Md. 26b)", "—", "115 / 115 mm", "≥50 mm", "✓"]],
                [58, 22, 26, 42, 30]),
          img(R / "rapor/sekil_v2/sase_sf.png", 150, "Şekil 3.1 — Şase FEM: yük durumlarına göre güvenlik faktörleri [Hesap]", 70),
          P("Kritik düğümlerde yerel gerilme yığılması görüldü; köşebent eklenince %67 azalıyor. Köşebentler kesim listesine eklenecek. "
            "Kaynak yöntemi (okulda MIG/TIG ya da dış atölye) ve üretim seçenekleri Bölüm 7'de."),
          PageBreak(),
          H2("3.2 Süspansiyon ve direksiyon (v5)"),
          P("Dört tekerde çift salıncaklı (double wishbone) bağımsız süspansiyon ve coilover amortisör kullanılıyor. Genişlik sınırına pay bırakmak "
            "için iz 1080 mm'ye ayarlandı ve bütün bağlantı noktaları kinematik olarak yeniden çözüldü; şaseye dokunulmadı."),
          tablo([["Parametre", "Değer", "Kaynak"],
                 ["Salıncak boyları (alt / üst)", "230 / 199 mm", "[Hesap] kinematik çözüm"],
                 ["King-pin eğimi / kaster", "7,15° / 4°", "[Hesap]"],
                 ["Scrub yarıçapı / mekanik iz", "6,2 mm / 17,2 mm", "[Hesap]"],
                 ["Bump steer (±25 mm yaylanma)", "≈0°", "[Hesap]"],
                 ["Kamber değişimi (−25 / +25 mm)", "+0,62° / −0,71°", "[Hesap]"],
                 ["Amortisör oranı (ön / arka)", "0,372 / 0,367", "[Hesap]"],
                 ["Önerilen yay (ön / arka)", "350 / 475 lb/in → teker oranı 8,5 / 11,2 kN/m", "[Hesap] eski teker oranını korur"],
                 ["Direksiyon", "Kremayer-pinyon, Ackermann ≈%70, simit Ø320", "[Hesap]"],
                 ["Dönüş açıları / yarıçap", "iç 23,6° / dış 20,7°, R = 5,65 m", "[Hesap] kremayer ±48 mm"],
                 ["Mafsallar", "SKF GE 10 E rotil, SKF SIKAC 10 M rot başı", "[Beyan] katalog"]],
                [58, 70, 50]),
          img(R / "rapor/sekil_v2/kinematik.png", 150, "Şekil 3.2 — Yaylanmaya göre kamber, toe ve iz değişimi [Hesap]", 70),
          PageBreak(),
          H2("3.3 Göbek, teker ve fren"),
          P("Lastik Michelin 95/80 R16 (Shell Eco-marathon UC lastiği). Jant 16×2.15 alüminyum, 5 kollu CNC merkezle. Telli jant, direksiyon "
            "geometrisini bozduğu için bırakıldı. Göbek ve porya CNC'de işlenecek; sipariş paketi (teknik resimler + STEP) hazır."),
          tablo([["Parça", "Seçim", "Not"],
                 ["Teker rulmanı", "DAC35720033", "[Beyan] katalog"],
                 ["Porya", "7075-T6, CNC", "FEA ile kontrol edildi"],
                 ["Flanş", "4×M10, PCD 80", ""],
                 ["Fren diski", "Ø160 × 3,5 mm", "Md. 51: disk ≥3 mm ✓"],
                 ["Köşe başına yaysız kütle", "≈7,1 kg", "[Hesap]"]],
                [50, 60, 68]),
          H3("Fren mimarisi (Rev D)"),
          P("2027 kuralları fren-by-wire'a izin vermez: sürücü pedalı ana silindiri rijit bağlantıyla sürmelidir (Madde 51). Otonom frenleme için "
            "ikinci bir hidrolik kaynak gerekir. Çözümümüz: pedal → tandem ana silindir <b>MC1</b>; otonom sistem → motorlu ana silindir <b>MC2</b>; "
            "iki hat bir <b>mekik (shuttle) valf</b> bloğunda birleşir. Hangi kaynak daha yüksek basınç verirse fren onu kullanır; pedal her "
            "zaman otonom sistemi geçersiz kılar. Pedaldaki potansiyometre ve hat basınç sensörü, emniyet sürücüsü frene bastığında otonom modu "
            "kapatır (Bölüm IV, 412c). İlk düşünülen \"ABS pompası\" fikri kurala aykırı bulunup elendi."),
          tablo([["Boyutlandırma", "Değer"], ["Tasarım yavaşlaması", "0,8 g"], ["Toplam fren torku", "473 N·m"],
                 ["Hat basıncı ön / arka", "≈53 / ≈36 bar"], ["Park freni (%20 eğim)", "toplam 116 N·m gerekli, karşılanıyor"]], [80, 98]),
          img(R / "elektrik/fren_v1.png", 160, "Şekil 3.3 — Fren mimarisi: MC1 (pedal) + MC2 (otonom) + mekik valf", 80),
          PageBreak(),
          H2("3.4 Tahrik"),
          P("Arka aksta 48 V, 1000 W fırçasız (hall sensörlü) motor ve diferansiyel tek ünite hâlinde. Ünite alındı ve ölçüldü; montaj "
            "parçaları bu ölçülere göre tasarlandı. Diferansiyel çıkışından tekerlere iki kardan mafsallı, kayar ara milli aks milleri gider "
            "(mafsal merkezleri arası 354 mm, en büyük açı 3,9°). Ünitedeki mekanik disk fren sökülecek (Madde 51)."),
          img(R / "rapor/sunum/arka_aks.png", 150, "Şekil 3.4 — Arka aks: motor-diferansiyel ünitesi, aks milleri, göbek ve fren", 75),
          H2("3.5 Sürücü bölmesi"),
          P("Ekibin 174 cm / 70 kg sürücü modeli araca yerleştirildi; ADC (eller kucakta) ve Mileage (eller simitte) duruşları ayrı kontrol edildi. "
            "Koltuk olarak PFD yarış koltuğu seçildi; 5 noktalı kemerin bütün kulakları şaseye kaynaklı. Kapılar kabukta, iki menteşe ve kilitle; "
            "kapı açıklığı ≥500×800 mm (Madde 46). Göğüs panelinde 7\" Nextion ekran var."),
          yan_yana([R / "rapor/sunum/koltuk_kemer.png", R / "rapor/panel/kokpit_dis.png"], 170,
                   "Şekil 3.5 — Koltuk, 5 noktalı kemer ve göğüs paneli (7\" ekran)", 65),
          PageBreak()]

    # ------------------------------------------------------------------ 4. Kabuk
    h += [H1("4. Dış kabuk (v8)"),
          P("Kabuk, kalıplanabilir parçalara ayrılmış karbon fiber bir GT gövdedir. Tasarım önce eskiz ve 3B görselleştirmede olgunlaştırıldı "
            "(2B eskizler → Blender v1–v8), onaylanan sürüm CAD'e aktarıldı. Ön yüzde altın çerçeveli ızgara ve \"pençe\" farlar; arkada "
            "ducktail dudağının altında oval koyu bir maske, onun üst kenarında aracın genişliğince uzanan ve yanlara dönen ışık bandı, iki "
            "ucunda dikey \"aslan pençesi\" stop bıçakları, altın çizgi ve VACCINO yazısı var. Maskenin altında ayrı bir tampon, plaka ve "
            "Robotaksi acil durdurma butonu yer alıyor."),
          yan_yana([V8 / "gt_on_34.png", V8 / "gt_ref_34.png"], 170, "Şekil 4.1 — v8 tasarım görselleri: ön ve arka üç çeyrek", 70),
          yan_yana([V8 / "gt_yan.png", V8 / "gt_arka.png"], 170, "Şekil 4.2 — v8 yan ve arka görünüş", 60),
          tablo([["Konu", "Değer / karar"],
                 ["Malzeme", "Karbon fiber, 3 mm (CAD kalınlığı); camlar füme polikarbonat [VARSAYIM: kat planı Konya'da kesinleşecek]"],
                 ["Parçalar", "Ön tampon, ön clamshell, kaput, kabin, kapılar (sol/sağ), tavan + sensör tacı, arka clamshell, arka panel, ayrı arka tampon, valans, difüzör"],
                 ["Şase ile boşluk", "Her yerde ≥10,2 mm [Hesap] (ölçüt ≥5 mm)"],
                 ["Sensör yerleşimi", "LiDAR tavanda sensör tacının üstünde (yerden 1,18 m), ZED 2i tavanın önünde, iki ayna kamerası A direği diplerinde"],
                 ["STEP uyumu", "Bütün yüzeyler B-spline'a çevrildi; her CAD programında açılır"],
                 ["Üretim", "Kalıp ve laminasyon Konya'da; A-sınıfı yüzey, ayrım derzleri ve flanşlar devir paketiyle hazırlanacak"]],
                [36, 142]),
          PageBreak()]

    # ------------------------------------------------------------------ 5. Elektrik-elektronik
    h += [H1("5. Elektrik ve elektronik"),
          H2("5.1 Güç zinciri"),
          P("Akü (BMS içinde) → ana sigorta → <b>acil durdurma kontaktörü</b> → <b>joulemetre</b> → sigortalı 48 V dağıtım barası. Araçta "
            "aksesuar aküsü yoktur; bilgisayar, sensörler ve aktüatörler dahil her şey çekiş aküsünden beslenir ve joulemetreden geçer "
            "(Madde 56–57). Kontaktör normalde açıktır; bobini iç acil durdurma butonu, dış acil durdurma butonu ve dead-man anahtarından oluşan "
            "seri döngüden beslenir. Araya hiçbir mantık devresi girmez (Madde 37); yazılım hatası acil durdurmayı engelleyemez."),
          img(R / "elektrik/mimari_v1.png", 170, "Şekil 5.1 — Elektrik mimarisi v1", 120),
          PageBreak(),
          H2("5.2 Akü"),
          tablo([["Parametre", "Değer", "Kaynak"],
                 ["Hücre", "HDA Power 32700, 6000 mAh", "[Beyan]"],
                 ["Kimya", "LiFePO₄ (3,2 V nominal)", "[VARSAYIM] dolu hücre gerilimi ölçülerek doğrulanacak"],
                 ["Dizilim", "15s3p", "Takım planı"],
                 ["En yüksek gerilim", "≈54,75 V (kural ≤60 V)", "[Hesap] ✓"],
                 ["Enerji", "≈864 Wh (kural ≤1000 Wh)", "[Hesap] ✓"],
                 ["BMS", "Paket içinde, hücre dengeleme ve kendiliğinden ayırma; paketten tek (+) ve tek (−)", "Md. 57"],
                 ["Yerleşim", "Arka bölmede kesintisiz çelik tepside (x 2575–2795)", "Md. 57"]],
                [36, 82, 60]),
          H2("5.3 Motor sürücü: SEM-G4 (takımın kendi tasarımı)"),
          P("Motor sürücü kartı ticari bir ürün değil, takımımızın tasarımıdır. Shell Eco-marathon kurallarına uygun olarak tasarlandı; "
            "mühendis değerlendirme rehberi ve yönetici özeti hazırlandı. Kart rev0.2 düzeyinde, son küçük düzeltmeler yapılıyor. Mekanik kutu "
            "150×110×40 mm; araçta yeri ve bağlantıları CAD montajında ayrıldı."),
          yan_yana([R / "rapor/elektronik/pcb_on_yuz.png", R / "rapor/elektronik/pcb_arka_yuz.png"], 150,
                   "Şekil 5.2 — SEM-G4 motor sürücü kartı (ön ve arka yüz)", 60),
          H2("5.4 Otonom donanım ve aktüatörler"),
          tablo([["Bileşen", "Seçim", "Görev"],
                 ["Ana bilgisayar", "NVIDIA Jetson AGX Orin 64 GB", "Algılama, konumlama, planlama. i7 + RTX 5060 seçeneği ≈180 W fazla çektiği için verimlilik gereği elendi"],
                 ["LiDAR", "Hesai JT128", "360° nokta bulutu, haritalama ve engel algılama"],
                 ["Stereo kamera", "ZED 2i", "STOP tabelası, turuncu çizgi, şerit"],
                 ["Ayna kameraları", "2 adet, A direği diplerinde", "Yan görüş"],
                 ["GNSS / IMU", "GPS/RTK + IMU", "Konumlama füzyonu"],
                 ["Gaz düğümü", "STM32 #1", "Pedal potansiyometresi → CAN → SEM-G4"],
                 ["Fren düğümü", "STM32 #2", "MC2 aktüatörü; pedal potansiyometresi + 0–100 bar basınç sensörü geri beslemesi"],
                 ["Direksiyon düğümü", "STM32 #3", "NEMA 34 step motor, kolona kayış + elektromanyetik kavrama: enerjisizken açık, araç elle sürülebilir (Md. 32d)"],
                 ["Haberleşme", "CAN hattı", "Jetson ↔ 3× STM32 ↔ SEM-G4"]],
                [32, 50, 96]),
          PageBreak()]

    # ------------------------------------------------------------------ 6. Yazılım
    h += [H1("6. Otonom sürüş yazılımı ve simülasyon"),
          P("Yazılım ekibinin stratejisi: gerçek sensörler ve araç hazır olana kadar yazılımı olabildiğince <b>simülasyonda</b> geliştirip test "
            "etmek. Donanım geldiğinde sıfırdan yazmak yerine doğrudan entegrasyon ve saha testine geçilecek. Simülasyondaki araç, mekanik ekibin "
            "CAD modelinden otomatik üretilen dijital ikizdir: aynı iz, dingil, kütle, süspansiyon sertliği, direksiyon sınırları ve sensör konumları."),
          H2("6.1 Mimari"),
          tablo([["Katman", "Yöntem / araç", "Durum"],
                 ["Ara katman", "ROS 2, RViz2, rosbag kayıtları", "✓ Hazır"],
                 ["Simülasyon", "Gazebo: Polonya yarışma pisti 1:1; Vaccino URDF modeli (CAD'den üretilen v7); MuJoCo modeli", "✓ Hazır"],
                 ["Sensör simülasyonu", "LiDAR, IMU, GPS/RTK, kamera, teker enkoderleri", "✓ Hazır"],
                 ["Haritalama", "FAST-LIO2 LiDAR-ataletsel odometri, SLAM, harita optimizasyonu; manuel sürüşle PCD harita", "✓ Altyapı hazır · tam pist haritası sürüyor"],
                 ["Yol haritası", "Lanelet2 (otomatik oluşturuluyor)", "✓ Hazır"],
                 ["Konumlama", "Sensör füzyonu; PCD + Lanelet2 üzerinde kendi konumunu bulma", "↻ Üzerinde çalışılıyor"],
                 ["Dayanıklılık", "GPS kesintisi ve hatalı konum testleri", "✓ Yapıldı"],
                 ["Planlama ve kontrol", "Otonom rota takibi", "◻ Sıradaki"],
                 ["Algılama", "LiDAR ile engel algılama ve kaçınma; kamera ile STOP tabelası ve turuncu çizgi", "◻ Sıradaki"],
                 ["Görev mantığı", "Çizgiden önceki 3,5 m içinde tam durma ve yeniden kalkış", "◻ Sıradaki"],
                 ["Güvenlik", "Acil durdurma ve güvenlik sistemleri (yazılım tarafı; donanım tarafı kontaktörde)", "◻ Sıradaki"],
                 ["Verimlilik", "Enerji optimal hız profili", "◻ Sıradaki"]],
                [32, 110, 36]),
          H2("6.2 Tamamlananlar"),
          *B(["Polonya'daki yarışma pisti 1:1 ölçekli olarak Gazebo'ya aktarıldı.",
              "Vaccino'nun mekanik ve fiziksel sistemleri simülasyona entegre edildi.",
              "LiDAR, IMU, GPS/RTK, kamera ve teker enkoderlerinin simülasyonu kuruldu.",
              "Sensör füzyonu ve konumlama algoritmaları yazıldı.",
              "FAST-LIO2, SLAM ve harita optimizasyonu altyapısı kuruldu.",
              "Araç manuel sürülerek LiDAR ile PCD haritası çıkarıldı.",
              "Lanelet2 yol haritası otomatik oluşturuluyor.",
              "ROS 2 ve RViz2 ile sensör verileri kaydediliyor.",
              "GPS kesintisi ve hatalı konum verisi senaryoları test edildi."]),
          H2("6.3 Üzerinde çalışılanlar"),
          *B(["Pistin tamamının PCD haritasının çıkarılması.", "Açık alanlarda konumlama doğruluğunun iyileştirilmesi.",
              "PCD ve Lanelet2 üzerinden aracın kendi konumunu bulması.", "Sensör verilerindeki gecikmelerin azaltılması."]),
          H2("6.4 Sıradaki adımlar"),
          *B(["Otonom rota takibi.", "LiDAR ile engel algılama ve engellerden kaçınma.", "Kamera ile STOP tabelası ve turuncu çizginin algılanması.",
              "Çizgiden önceki 3,5 metrelik alanda tam durup yeniden harekete geçme.", "Acil durdurma ve güvenlik sistemleri.",
              "Enerji verimliliği optimizasyonu.", "1,33 km'lik pistin tamamen otonom bitirilmesi."]),
          PageBreak(),
          H2("6.5 Mekanik–yazılım arayüzü: dijital ikiz (sim v7)"),
          P("Mekanik ekip, yazılım ekibine aracın güncel hâliyle bire bir aynı bir simülasyon paketi verdi. Paket CAD'den betikle üretilir; araç "
            "değiştikçe yeniden üretilir."),
          tablo([["İçerik", "Değer"],
                 ["Dosyalar", "URDF (ROS 2 / Gazebo), MJCF (MuJoCo), araç parametreleri JSON, gövde/kabuk/teker meshleri"],
                 ["Geometri", "İz 1,080 m, dingil 2,0 m, kabuklu dış ölçüler 3,232 × 1,222 × 1,210 m"],
                 ["Süspansiyon", "Teker oranı ön 8,5 / arka 11,2 kN/m; dönüş yarıçapı 5,65 m, direksiyon stoperi ±24,5°"],
                 ["Sensör çerçeveleri (base_link'e göre)", "lidar_link (0,705; 0; 1,178) · zed2i_link (0,872; 0; 1,103) · ayna kameraları (1,348; ±0,584; 0,719) m"],
                 ["Aktüatör dinamiği [VARSAYIM]", "Direksiyon τ = 0,10 s, en fazla 60°/s; fren ölü zamanı 0,15 s, τ = 0,20 s"],
                 ["Aerodinamik [VARSAYIM]", "CdA ≈ 0,30 m²"],
                 ["Sağlamlık testi (MuJoCo, 6 Aralık)", "Statik oturma −0,3 mm · tam direksiyonda gövde merkezi dönüş yarıçapı 5,45 m (dış teker 5,65 m ile tutarlı) · "
                  "15 km/sa'dan 60 N·m/teker frenle 3,04 m'de duruş · sayısal olarak kararlı [Hesap]"]],
                [52, 126]),
          NOT("<b>Neden önemli:</b> \"Çizgiden önceki 3,5 m'de tam dur\" görevi aktüatör gecikmelerine doğrudan bağlıdır. 15 km/sa hızda yalnızca "
              "0,15 s fren ölü zamanı ≈0,6 m ek yol demektir. Bu yüzden gecikmeler simülasyona baştan kondu; donanım geldiğinde ölçülüp güncellenecek."),
          PageBreak()]

    # ------------------------------------------------------------------ 7. Kural uyumu
    h += [H1("7. Şartname uyumu (Shell Eco-marathon 2027, Bölüm I ve IV)"),
          tablo([["Madde", "Şart", "Vaccino'daki karşılığı", "Durum"],
                 ["45", "Boyutlar, ön iz ≥1000, yerden yükseklik ≥100 mm", "3250 × 1232 × 1210 (aynalar dahil), iz 1080, ≈119 mm", "✓"],
                 ["46", "Teker örtülü, kapı ≥500×800, sabit tavan, ön cam + silecek, bagaj 500×400×200", "Kapılar ≥500×800, bagaj arka bölmede; silecek modellenecek", "✓ / silecek açık"],
                 ["46j", "Çeki kancası", "Ön kanca, SF 5,56 [Hesap]", "✓"],
                 ["26b", "Kask ile her boru/panel arasında ≥50 mm", "115 mm", "✓"],
                 ["26d", "Takla kafesi 700 N'da kalıcı şekil değişimi yok", "En kötü SF 1,70 [Hesap]", "✓"],
                 ["27", "Sürücü ile akü/motor bölmesi arasında bölme", "Bölme sacı", "✓"],
                 ["32d", "Otonom direksiyon arızada elle sürülebilmeli", "Enerjisizken açılan elektromanyetik kavrama", "✓"],
                 ["37", "İç + dış acil durdurma + dead-man; normalde açık kontaktör; araya mantık devresi yok", "Seri döngü, kontaktör", "✓"],
                 ["48b", "Teker hiçbir şeye değmemeli", "En küçük açıklık 32,9 mm (v3.2); v8 iç çamurluk kontrolü planlı", "✓ / kontrol"],
                 ["51", "4 disk hidrolik, tek pedal, pedal MC rijit bağlı, disk ≥3 mm, park freni, %20 eğim", "MC1 + MC2 + mekik valf, disk 3,5 mm", "✓"],
                 ["56–57", "≤60 V, ≤1000 Wh, tek paket, BMS içeride, aksesuar aküsü yok, çelik tepsi", "54,75 V, 864 Wh, çelik tepsi", "✓"],
                 ["IV-412c", "Emniyet sürücüsü frene basınca otonom mod kapanmalı", "Pedal potansiyometresi + basınç sensörü", "✓"]],
                [14, 64, 70, 30]),
          PageBreak()]

    # ------------------------------------------------------------------ 8. Takvim
    h += [H1("8. Takvim, üretim ve test planı"),
          P("Aşağıdaki tarihler takımın hedef planıdır. Yarışma organizasyonlarının resmî takvimleri (Shell Eco-marathon Avrupa etkinlik tarihi, "
            "TEKNOFEST rapor teslim tarihleri) yayımlandıkça güncellenecektir."),
          tablo([["Dönem", "Mekanik", "Elektrik-elektronik", "Yazılım"],
                 ["Aralık 2026", "Tasarım dondurma (v8). Şase üretim teklifleri. Göbek CNC siparişi. Kabuk için Konya devri", "Kablo demeti çizimi. STM32 ve BMS modellerinin kesinleşmesi. Hücre kimyası ölçümü", "Tam pist PCD haritası, konumlama"],
                 ["Ocak 2027", "Şase kesim ve kaynak. Süspansiyon, direksiyon parçaları", "SEM-G4 son revizyon ve üretim. Akü paketi", "Rota takibi, engel algılama"],
                 ["Şubat 2027", "Süspansiyon, fren, tahrik montajı. Yürür şase", "Güç zinciri ve acil durdurma montajı, ilk enerji verme", "STOP / turuncu çizgi, 3,5 m durma. Robotaksi şablonlarıyla KTR"],
                 ["Mart 2027", "Kabuk parçalarının gelmesi ve montajı", "Otonom donanım entegrasyonu (Jetson, sensörler, aktüatörler)", "Simülasyondan araca geçiş, saha testleri"],
                 ["Nisan–Mayıs 2027", "Test ve düzeltme", "Test ve düzeltme", "Tam tur otonom sürüş, Robotaksi test videosu"]],
                [24, 52, 52, 50]),
          H2("8.1 Şase üretimi: masadaki seçenekler"),
          P("Şase için iki dış atölyeyle görüşülüyor: <b>Yep Metal</b> ve <b>Yeşilova</b>. Her iki firmaya kesim listesi, düğüm çizimleri ve kaynak "
            "şartnamesiyle teklif talebi gönderilecek; teklifler fiyat, süre, 6061 alüminyum TIG kaynak deneyimi ve fikstür imkânına göre "
            "karşılaştırılacak. Okulda üretim seçeneği de değerlendirmede tutuluyor."),
          H2("8.2 Fiziksel doğrulama planı"),
          tablo([["Test", "Neyi doğrular", "Ne zaman"],
                 ["Hücre gerilimi ölçümü", "Akü kimyası (LFP) ve 60 V sınırı", "Aralık 2026"],
                 ["Şase burulma testi", "FEM'in 706 N·m/° sonucu", "Şase kaynaklandıktan sonra"],
                 ["700 N tavan yükü", "Madde 26d", "Şase sonrası"],
                 ["Fren testi (%20 eğim, tek pedal)", "Madde 51 ve teknik muayene", "Yürür şase"],
                 ["Aktüatör gecikme ölçümü", "Simülasyondaki direksiyon/fren gecikme varsayımları", "Aktüatörler gelince"],
                 ["Acil durdurma zinciri", "Madde 37: kontaktörün her butonda açılması", "İlk enerji verme"],
                 ["Otonom saha testleri + video", "ADC görevleri, Robotaksi test videosu", "Mart–Mayıs 2027"]],
                [52, 80, 46]),
          PageBreak()]

    # ------------------------------------------------------------------ 9. İhtiyaçlar ve riskler
    h += [H1("9. Riskler, ihtiyaçlar ve sonraki adımlar"),
          H2("9.1 Riskler"),
          tablo([["Risk", "Etkisi", "Önlem"],
                 ["Test videosunun geç kalması (2026'daki eleme nedeni)", "Robotaksi'de elenme", "Yazılım simülasyonda erken olgunlaşıyor; video planı Mart'ta başlıyor"],
                 ["Kabuk üretim süresi", "Araç geç tamamlanır", "Kabuk olmadan yürür şaseyle test; kabuk Konya'da paralel"],
                 ["Akü kimyasının farklı çıkması", "15s dizilim 60 V'u aşabilir", "Ölçümle erken doğrulama; gerekirse 14s"],
                 ["Yay sertliğinin güncellenmemesi", "Sürüş konforu, yol tutuş", "v5 amortisör oranına göre yeni yay listesi"],
                 ["Tedarik gecikmeleri", "Montaj takvimi kayar", "Uzun teslimli kalemler (LiDAR, Jetson, coilover) önce"]],
                [58, 44, 76]),
          H2("9.2 İdareden ve sponsorlardan ihtiyaçlarımız"),
          *B(["Şase üretimi için atölye seçimi onayı ve bütçe (Yep Metal / Yeşilova teklifleri gelince sunulacak).",
              "Kompozit kabuk üretimi için kalıp ve karbon malzeme desteği.",
              "Otonom donanım (LiDAR, Jetson AGX Orin, ZED 2i) tedariki.",
              "Test alanı: otonom testler için kapalı, güvenli bir saha.",
              "Yarışma ulaşım ve kayıt planlaması."]),
          H2("9.3 Sonuç"),
          P("Vaccino, sezonun başında tasarım aşamasını büyük ölçüde tamamlamış, mühendislik hesapları ve kural uyumu belgelenmiş, üç ekibin "
            "çalışmasını tek bir dijital modelde birleştiren bir projedir. Önümüzdeki dönemin odağı üretim ve test: şasenin üretilmesi, "
            "elektronik ve yazılımın araca entegre edilmesi ve otonom sürüşün sahada doğrulanması. Takım, 2026'da kaçırdığı test videosu "
            "aşamasını bu yıl erken ve sağlam bir planla geçmeyi hedefliyor."),
          H1("Ekler"),
          tablo([["Ek", "Belge"],
                 ["A", "Teknik Rapor Cilt 1 — Mekanik (şase, süspansiyon, göbek, tahrik, fren, sürücü)"],
                 ["B", "Teknik Rapor Cilt 2 — Elektronik"],
                 ["C", "Teknik resimler VCN-000 … VCN-500, göbek CNC sipariş paketi"],
                 ["D", "Vaccino v8 tam araç STEP ve görseller"],
                 ["E", "Simülasyon paketi sim v7 (URDF, MJCF, parametreler)"],
                 ["F", "Robotaksi 2027 TYF ve KTR taslakları"]],
                [14, 164])]
    return h

if __name__ == "__main__":
    yol = ROOT / "rapor" / "sezon" / "Vaccino_Sezon_Durum_Raporu_2026-12.pdf"; yol.parent.mkdir(parents=True, exist_ok=True)
    yap(yol, META, hikaye()); print(yol)
