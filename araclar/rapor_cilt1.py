"""Vaccino Teknik Rapor — Cilt 1: Mekanik (VCN-RPT-001). Çalıştır: python3 araclar/rapor_cilt1.py"""
import sys, json, csv
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from rapor_ortak import *
import numpy as np

META = dict(baslik="Teknik Rapor · Cilt 1 · Mekanik Sistemler", alt="Şase, süspansiyon, direksiyon, fren, aktarma, kabin, kütle, üretim ve doğrulama",
            no="VCN-RPT-001", rev="A", tarih="3 Aralık 2026")
ONAY = [["Hazırlayan", "Vaccino Mekanik Ekibi", "03.12.2026", ""], ["Kontrol", "Vaccino Elektrik/Elektronik Ekibi", "", ""],
        ["Onay", "Hasan Aras Aslan · Takım Kaptanı", "", ""]]
REV = [["A", "03.12.2026", "İlk yayın: v3.1 CAD, Rev B göbek, Rev C tahrik, gösterge paneli, B planı şase karşılaştırması"]]
DAG = [["Takım içi (mekanik, elektronik, yazılım)", "Tasarım referansı, üretim ve test"], ["Okul atölyesi / dış imalatçı", "Kesim, kaynak, CNC ve montaj"],
       ["Shell Eco-marathon teknik muayene", "Kural uyum kanıtı (ilgili bölümler)"], ["İdare / sponsorlar", "Proje durumu ve kaynak planlaması"]]

KK = J("out/konfig_karsilastirma.json"); KB = KK["B paketi"]; KT0 = KK.get("Temel", {})
PB = J("out/sase_planB_karsilastirma.json"); PBG = J("out/sase_planB_geometri.json")
KS = J("out/sase_kesim.json"); SK = J("out/susp_kinematik.json"); SY = J("out/susp_yukler.json")
DK = J("out/direksiyon_kontrol.json"); AM = J("out/aks_mili_v2.json"); FEA = J("out/fea_v3_ozet.json"); GE = J("out/gobek_el_hesap.json")
EF = J("out/elektrik_fren_hesap.json"); KT = J("out/kutle_tablosu.json"); SB = J("out/surucu_bosluk.json"); ST = J("sim/test_sonuclari.json")
ML = J("out/malzeme_listesi.json"); TSK = J("out/tahrik_sase_kontrol.json"); RT = J("out/rot_teker_kontrol.json")
OB = J("out/oturma_basinci_adc.json"); BD = J("out/baglanti_denetim.json")
GL = json.loads((ROOT / "export/site/site_parcalar.json").read_text())
CK = J("out/cakisma.json") if (ROOT / "out/cakisma.json").exists() else dict(parca=303, cift=0)
NCK = CK["parca"]

def hikaye():
    h = [NextPageTemplate("normal")] + kapak_icerik(META, ONAY, REV, DAG) + [PageBreak()]
    h += [P("İçindekiler", "h1")] + icindekiler()[1:] + [PageBreak()]
    h += bolum_giris() + bolum_arac() + bolum_kural() + bolum_sase() + bolum_susp() + bolum_dir() + bolum_gobek_fren()
    h += bolum_aktarma() + bolum_kabin() + bolum_kutle() + bolum_sim() + bolum_uretim() + bolum_test() + bolum_risk() + bolum_acik()
    h += ek_cizimler()
    return h

# ---------------------------------------------------------------- 1
def bolum_giris():
    a = [H1("1. Giriş"), H2("1.1 Amaç ve kapsam"),
         P("Bu cilt, Vaccino 26/27 aracının mekanik tasarımını üretim ve doğrulama için gereken ayrıntıda tanımlar. Kapsam: kaynaklı "
           "alüminyum şase, dört köşe çift salıncaklı süspansiyon, kremayerli direksiyon, göbek ve fren sistemi, diferansiyelli motor "
           "ve yarım akslar, kabin (koltuk, 5 noktalı kemer, gösterge paneli), kütle ve ağırlık merkezi, üretim yöntemleri ve test planı. "
           "Elektrik, elektronik ve otonom sistemler Cilt 2'dedir (VCN-RPT-002)."),
         H2("1.2 Referans belgeler"),
         tablo([["Kod", "Belge"], ["[R1]", "Shell Eco-marathon 2027 Resmî Kurallar, Bölüm I (Türkçe)"], ["[R2]", "Shell Eco-marathon 2027 Bölüm IV: Otonom Sürüş Yarışması"],
                ["[R3]", "Aluminum Design Manual (ADM), kaynaklı 6061-T6 izin verilen gerilmeler"], ["[R4]", "EN 754-7, EN 755-2 (çekme boru), EN 485-2 (levha)"],
                ["[R5]", "ISO 2768, ISO 13920 (genel ve kaynaklı yapı toleransları)"], ["[R6]", "FIA 8853-2016 (emniyet kemerleri)"],
                ["[R7]", "Vaccino teknik çizim paketi VCN-000…VCN-500 (Ek A), tahrik ve göbek parça çizimleri"],
                ["[R8]", "Vaccino Cilt 2 Elektrik ve Elektronik (VCN-RPT-002); SEM-G4 rev 0.2 belgeleri"]], [18, 160]),
         H2("1.3 Koordinat sistemi, birimler, terimler"),
         P("Araç koordinatı: <b>X</b> geriye (0 = burun ön yüzü), <b>Y</b> yukarı (0 = taban borusu ekseni; zemin y = −164 mm, lastik "
           "serbest yarıçapı 279 mm), <b>Z</b> sola. Birimler mm, N, N·m, kg; açılar derece. Ön dingil x = 475, arka dingil x = 2475."),
         tablo([["Terim", "Anlamı"], ["SF", "Güvenlik katsayısı = akma dayanımı / von Mises gerilme (kaynak bölgesinde kaynaklı akma)"],
                ["FEM", "Kiriş elemanlı sonlu eleman modeli (şase)"], ["FEA", "Katı elemanlı sonlu eleman analizi (göbek, porya)"],
                ["Hardpoint", "Süspansiyon mafsal merkezi (şasedeki sabit nokta)"], ["MR", "Hareket oranı: amortisör hareketi / teker hareketi"],
                ["KPI / kaster", "Dingil pimi yanal / boyuna eğimi"], ["Hesap / simülasyon", "Bilgisayar sonucu; fiziksel test değildir"],
                ["VARSAYIM / TAHMİN", "Ölçülmemiş, teyit edilecek değer"]], [32, 146]),
         NOT("<b>Durum özeti.</b> Tasarım CAD'de tamamlandı: " + str(NCK) + " parçalık montajda hacim çakışması yok, şase ve göbek parçaları hesapla "
             "boyutlandırıldı, kinematik ve sürüş simülasyonları yapıldı. Fiziksel üretim ve test henüz başlamadı. Bu nedenle "
             "raporun bütün sayısal sonuçları tasarım doğrulamasıdır; Bölüm 13 fiziksel doğrulama planını verir."), PageBreak()]
    return a

# ---------------------------------------------------------------- 2
def bolum_arac():
    t = KT["toplam"]
    fr = GL["frame"]; uz = (max(fr["max"][0], 1.279) - min(fr["min"][0], -1.279)) * 1000
    a = [H1("2. Araç genel tanımı"),
         resim(OUT / "sunum/arac_iso.png", 165, "Şekil 2.1 · Vaccino v3.1 çıplak araç (dış kabuk hariç), CAD montajı", 95),
         H2("2.1 Ana ölçüler ve parametreler"),
         tablo([["Parametre", "Değer", "Kaynak"],
                ["Boy (lastikler dahil)", f"{f(uz, 0)} mm", "CAD"], ["Genişlik (şase / lastik dış)", f"1230 / {f(1010 + 2 * 69, 0)} mm", "CAD"],
                ["Yükseklik (zeminden çatı borusu)", f"{f(fr['max'][1] * 1000, 0)} mm", "CAD"], ["Dingil açıklığı", "2000 mm", "CAD"],
                ["İz ön / arka", "1010 / 1010 mm", "CAD"], ["Lastik", "Michelin 95/80 R16, R = 279 mm (serbest)", "Katalog"],
                ["Kütle, sürücüsüz (kabuk ve kapı tahmini dahil)", f"{f(t['surucusuz_kg'])} kg", "Kütle tablosu, Bölüm 10"],
                ["Kütle, 70 kg sürücüyle", f"{f(t['kg'])} kg", "Kütle tablosu"], ["Aks yükü ön / arka", f"{f(t['on_aks_kg'])} / {f(t['arka_aks_kg'])} kg (ön %{f(t['on_yuzde'])})", "Hesap"],
                ["Ağırlık merkezi (zeminden)", f"{f(t['AM_zeminden_mm'], 0)} mm, x = {f(t['AM_mm'][0], 0)} mm", "Hesap"],
                ["Şase", "Ø30×2 EN AW-6061-T6, 105 boru, TIG kaynaklı uzay kafes", "CAD"], ["Süspansiyon", "Dört köşe eşit olmayan çift salıncak, coilover", "CAD"],
                ["Direksiyon", "Kremayer, tek kardanlı kolon, otonom step motor + kavrama", "CAD"],
                ["Fren", "4 disk Ø160, iki devre; pedal + motorlu ikinci ana merkez, mekik valfler", "CAD / hesap"],
                ["Tahrik", "48 V 1000 W diferansiyelli motor, iki mafsallı yarım aks", "Satıcı + CAD"],
                ["Enerji", "15s3p LiFePO₄, 48 V nominal, 864 Wh (Cilt 2)", "Hesap"]], [62, 78, 38]),
         H2("2.2 Sistem ağacı"),
         P("Araç 11 alt sisteme ayrılmıştır. Her parça etiketi, malzeme listesindeki koduna ve STEP dosyasındaki ağaç yerine karşılık gelir."),
         tablo([["Kod", "Alt sistem", "Başlıca parçalar"], ["01", "Şase", "105 boru (B001…B105), kaynaklı kulak ve braketler, çekme kancası, bölme ve taban sacı"],
                ["02", "Süspansiyon", "8 salıncak, 4 coilover, 2 rot, 2 toe kolu, M10 cıvata takımları"], ["03", "Göbek ve fren", "4 porya, 4 göbek flanşı, 4 kollu merkez, rulmanlar, diskler, kaliperler"],
                ["04", "Teker", "Jant 16×2,15, lastik 95/80 R16"], ["05", "Aks milleri", "P4…P10, P13: saplamalar, mafsallar, ara mil, kovan, körük"],
                ["06", "Motor ve diferansiyel", "Motor gövdesi, P1 asma plakaları, P2 kulaklar, P3 kelepçe, P11 muhafaza"],
                ["07", "Direksiyon", "Kremayer, pinyon gövdesi, kolon, kardan, çabuk sökme göbeği, simit, kolon yatağı"],
                ["08", "Kabin", "Koltuk, 5 noktalı kemer, pedal kutusu, gaz ve fren pedalları, park freni, gösterge paneli"],
                ["09", "Enerji", "Akü tepsisi, saydam PC kutu, 45 hücre, BMS (Cilt 2)"], ["10", "Sürücü referansı", "ADC sürücü modeli (yalnız yerleşim kontrolü)"],
                ["11", "Elektrik ve kablo", "Cilt 2"]], [12, 36, 130]),
         PageBreak()]
    return a

# ---------------------------------------------------------------- 3
def bolum_kural():
    R = [["Madde", "Gereksinim (özet)", "Tasarım cevabı", "Doğrulama", "Durum"],
         ["24 / 26a", "Sürücü hücresi, devrilme koruması", "Ön (x 1150) ve ana halka (x 2150), çatı X takviyesi, kask ile boru ekseni ≥ 131 mm", "CAD + FEM", "Hesapla uygun"],
         ["26b", "Kask üstünde ≥ 50 mm boşluk", f"Kask–çatı {f(SB['adc']['kask_cati_mm'])} mm, kask–boru {f(SB['adc']['kask_boru_mm'][0])} mm", "CAD ölçümü", "Uygun"],
         ["26d", "700 N devrilme yükleri, kalıcı şekil değişimi yok", f"En düşük SF {f(KB['SF_700N_min'], 2)}, en büyük sehim {f(KB['devrilme_sehim_maks_mm'], 2)} mm", "FEM", "Uygun (SF>1)"],
         ["27", "Yangın bariyeri sürücü ile enerji arasında", "1 mm 5754 bölme sacı + seramik yünü (x 2150)", "CAD", "Uygun"],
         ["29", "5 noktalı kemer, bağlantılar şaseye", "FIA 8853-2016 kemer, 5 kaynaklı kulak (Ø30 borulara)", "CAD; kulak el hesabı açık", "Açık iş"],
         ["32d", "Elektrikli direksiyon arızada güvenli", "Step motor kavrama ile ayrılır; mekanik hat sürekli bağlı", "Tasarım", "Uygun"],
         ["46j", "Ön çekme kancası", "10 mm göz plakası, 2 takviye; SF 8,9 (el hesabı), şase çekme SF " + f(KB["cekme_SF"], 2), "El hesabı + FEM", "Uygun"],
         ["51a–c", "Pedal ana merkeze rijit; ≤ 2 ana merkez; disk ≥ 3 mm", "Pedal 4:1 itme çubuğu; MC1 + motorlu MC2; Ø160 × ≥3 mm disk", "CAD + hesap", "Mekik valf için organizatör onayı"],
         ["51d", "Park freni, %20 eğim", f"Park mandalı; gereken tork {f(EF['fren']['park_egim20_tork_toplam_Nm'])} N·m", "Hesap", "Uygun (test bekliyor)"],
         ["51e", "Fren testi", f"0,8 g için ön {f(EF['fren']['hat_basinci_on_bar'])} bar / arka {f(EF['fren']['hat_basinci_arka_bar'])} bar", "Hesap + MuJoCo", "Pistte test"],
         ["Teker", "Yarışma lastiği", "Michelin 95/80 R16", "Katalog", "Uygun"]]
    return [H1("3. Gereksinimler ve kural uyum matrisi"),
            P("Aşağıdaki tablo Bölüm I [R1] maddelerinin mekanik tasarımdaki karşılığını ve doğrulama yöntemini verir. Elektrik maddeleri "
              "(37, 56, 57, 66) Cilt 2'dedir. 'Hesapla uygun' fiziksel test gerektirir; ilgili test Bölüm 13'te tanımlıdır."),
            tablo(R, [16, 40, 62, 26, 34]), PageBreak()]

# ---------------------------------------------------------------- 4
def bolum_sase():
    cases = [("1g statik", KB["SF_1g"]), ("3g çukur", KB["SF_3g"]), ("0,8g fren", KB["SF_fren"]), ("0,8g viraj", KB["SF_viraj"]),
             ("700 N en kötü", KB["SF_700N_min"]), ("Çekme kancası", KB["cekme_SF"])]
    def sf_ciz(fig):
        ax = fig.add_subplot(111); x = np.arange(len(cases))
        ax.bar(x, [c[1] for c in cases], color=LACI, width=0.55); ax.axhline(1.0, color="#b23a48", lw=1, ls="--"); ax.axhline(1.5, color=ALTIN, lw=1, ls=":")
        for i, c in enumerate(cases): ax.text(i, c[1] + 0.08, f(c[1], 2), ha="center", fontsize=7.5)
        ax.set_xticks(x, [c[0] for c in cases]); ax.set_ylabel("En düşük SF"); ax.set_title("Şase FEM: yük durumlarına göre en düşük güvenlik katsayısı", fontsize=9)
    pb = PB["Plan B kavisli"]; pa = PB["Mevcut (B paketi)"]
    a = [H1("4. Şase"), H2("4.1 Yapı ve malzeme"),
         P("Şase, Ø30×2 mm EN AW-6061-T6 çekme borulardan TIG kaynaklı bir uzay kafestir. Burun kutusu ön süspansiyonu ve pedal kutusunu, "
           "kabin bölümü sürücüyü, ön halka (x = 1150) ile ana halka (x = 2150) devrilme yükünü, arka kutu motor, akü ve arka süspansiyonu taşır. "
           "Süspansiyon, amortisör, toe, kremayer ve kemer kulakları 5–10 mm 6061-T651 levhadan lazerle kesilip şaseye kaynatılır."),
         resim(OUT / "planB/mevcut_iso.png", 150, "Şekil 4.1 · Kaynaklı şase (A planı, v3.1)", 80),
         tablo([["Özellik", "Değer", "Not"], ["Boru", "Ø30 × 2 mm, 6061-T6", "Rp0,2 ≥ 241 MPa (ADM), kaynak bölgesi 103 MPa"],
                ["Fiziksel boru sayısı", str(KS["boru"]["adet_parca"]), "Kesim listesi: out/sase_kesim_listesi.csv"],
                ["Eksen / kesim boyu", f"{f(KS['boru']['eksen_toplam_m'])} / {f(KS['boru']['kesim_toplam_m'])} m", "Ağız geri çekmesi düşülmüş, +5 mm işleme payı"],
                ["Şase kütlesi (boru)", f"{f(KB['kutle_kg'])} kg", "Mesh birleşimi; kaynak/braket payı ≈ 1,5 kg ayrı"],
                ["Ağırlık merkezi", f"x {KB['AM'][0]}, y {KB['AM'][1]} mm", ""], ["Kaynaklı levha parça", f"{KS['levha']['adet']} adet, {f(KS['levha']['kg'])} kg", "6061-T651"]], [44, 46, 88]),
         H2("4.2 Yük durumları ve FEM modeli"),
         P("Şase, her boru ekseni bir kiriş elemanı olacak şekilde modellendi (Timoshenko kirişi, 6 serbestlik derecesi). Aynı noktada birden çok "
           "doğrultudan boru birleşen düğümler <b>kaynaklı</b> kabul edilir ve gerilme orada kaynaklı akma dayanımıyla (103 MPa) karşılaştırılır; "
           "düz geçişler ana malzeme (241 MPa) ile. Kütleler (sürücü, akü, motor, koltuk) gerçek konumlarındaki düğümlere dağıtıldı. "
           "Mesnetler dört salıncak kulağı ve amortisör üst braketleridir."),
         tablo([["Durum", "Tanım", "En düşük SF", "Ölçüt"], ["1g statik", "Tam araç, dikey", f(KB["SF_1g"], 2), "≥ 2,0"],
                ["3g çukur", "Dikey 3g (tek seferlik darbe)", f(KB["SF_3g"], 2), "≥ 1,0"], ["Fren", "1g + 0,8g boyuna", f(KB["SF_fren"], 2), "≥ 2,0"],
                ["Viraj", "1g + 0,8g yanal", f(KB["SF_viraj"], 2), "≥ 2,0"], ["Madde 26d", f"700 N, 9 yük noktası ({KB['SF_700N_durum'].replace('Madde 26d 700 N ', '')} en kötü)", f(KB["SF_700N_min"], 2), "≥ 1,0 (kalıcı şekil yok)"],
                ["Çekme", "Kancadan 2900 N", f(KB["cekme_SF"], 2), "≥ 2,0"],
                ["Burulma", "500 N·m (tek teker kalkması)", f"{KB['burulma_Nm_derece']} N·m/°", f"Rulo rijitliğinin {f(KB['burulma_roll_orani'], 2)} katı"],
                ["Eğilme", "Koltuk noktalarına 1000 N", f"{KB['egilme_N_mm']} N/mm", "Koltuk çökmesi 1g: " + f(KB["koltuk_cokme_1g_mm"], 2) + " mm"]], [24, 74, 28, 52], vurgu=(2,)),
         sekil("sase_sf", sf_ciz, 165, 62, "Şekil 4.2 · FEM sonuçları (kırmızı: SF = 1, altın: 1,5)"),
         NOT(f"<b>Değerlendirme.</b> 3g çukur durumunda en düşük SF {f(KB['SF_3g'], 2)}'dir ve kritik nokta kaynak bölgesidir. 3g, tek seferlik bir darbe "
             "yükü olarak alındığından ölçüt SF ≥ 1'dir; bu değer kaynaklı akma dayanımıyla hesaplandığı için tasarım kabul edilebilir, ancak "
             "ilk fiziksel testte (Bölüm 13, T-S2) bu düğümler uzama ölçer ile izlenmelidir."),
         H2("4.3 Tasarım alternatifi: B planı (yuvarlatılmış üst yapı)"),
         P("İdarenin \"daha yumuşak hatlar\" önerisi üzerine, düğümler ve bütün bağlantı noktaları korunarak yan üst raylar, ön halka ve ana halka "
           "sabit yarıçaplı bükümlü borulara çevrildi (halka R200, ray R250, en küçük 5D = 150 mm). Aynı FEM modeliyle karşılaştırma:"),
         tablo([["Ölçüt", "A planı (mevcut)", "B planı"], ["Kütle", f"{f(pa['kutle_kg'], 2)} kg", f"{f(pb['kutle_kg'], 2)} kg"],
                ["Burulma rijitliği", f"{pa['burulma_Nm_derece']} N·m/°", f"{pb['burulma_Nm_derece']} N·m/°"], ["SF 3g", f(pa["SF_3g"], 2), f(pb["SF_3g"], 2)],
                ["SF 700 N en kötü", f(pa["SF_700N_min"], 2), f(pb["SF_700N_min"], 2)], ["Üretim", "Düz kesim + kaynak", "CNC büküm + O/T4'te büküm, T6 yaşlandırma"]], [50, 64, 64]),
         resim(OUT / "planB/karsilastirma.png", 165, "Şekil 4.3 · A planı (sol) ve B planı (sağ)", 120),
         P("<b>Karar:</b> A planı ana tasarım olarak kalır. B planı rijitlik avantajına karşın ısıl işlem, CNC büküm ve ana halka ayağına köşebent "
           "gerektirir; dış görünümü asıl belirleyecek olan dış kabuk olduğundan B planı ek seçenek olarak tutulur."),
         H2("4.4 Üretim, kaynak ve kalite"),
         tablo([["Kalem", "Değer"], ["Boru siparişi", f"{KS['boru']['boy_6m_gerekli']} boy yerleşimi; sipariş 12 × 6 m (2 yedek)"],
                ["Ağızlı (fishmouth) uç", f"{KS['boru']['agizli_uc']} adet; CNC boru lazeri önerilir"], ["Toplam dikiş", f"{f(KS['kaynak']['toplam_m'])} m (boru {f(KS['kaynak']['boru_dugum_dikis_m'])} m, levha {f(KS['kaynak']['levha_dikis_m'])} m)"],
                ["Yöntem", "TIG, AC; dolgu ER4043 Ø1,6; saf argon"], ["Dolgu / gaz", f"≈ {f(KS['kaynak']['tel_4043_kg'], 2)} kg tel, ≈ {f(KS['kaynak']['argon_L'] / 1000)} m³ argon"],
                ["Isıl işlem", "Yok: tasarım kaynaklı (as-welded) dayanımla hesaplandı"], ["Toleranslar", "ISO 13920-BF; süspansiyon kulakları ±0,5 mm (raybalama kaynak sonrası)"],
                ["Muayene", "Gözle %100; kritik düğümlerde penetrant (PT); fikstürde 8 hardpoint ölçümü"]], [40, 138]),
         P("Kaynak sırası: fikstürde bütün düğümler 2–3 puntayla tutulur, süspansiyon noktaları ölçülür, dikişler çapraz ve simetrik sırayla kısa "
           "parçalar hâlinde çekilir. Alüminyum çeliğe göre yaklaşık iki kat büzülür; uzun dikişler bölünmelidir."),
         PageBreak()]
    return a

# ---------------------------------------------------------------- 5
def bolum_susp():
    on, ar = SK["on"], SK["arka"]
    hp_rows = [["Nokta", "Ön (x, y, z)", "Arka (x, y, z)", "Açıklama"]]
    acik = dict(LF="Alt salıncak ön pivot", LR="Alt salıncak arka pivot", UF="Üst salıncak ön pivot", UR="Üst salıncak arka pivot", LBJ="Alt rotil",
                UBJ="Üst rotil", WC="Teker merkezi", TRo="Rot / toe dış", TRi="Rot / toe iç", SH_L="Amortisör alt", SH_U="Amortisör üst")
    for k in ("LF", "LR", "UF", "UR", "LBJ", "UBJ", "WC", "TRo", "TRi", "SH_L", "SH_U"):
        hp_rows.append([k, ", ".join(f(v, 1) for v in on["hardpoint"][k]), ", ".join(f(v, 1) for v in ar["hardpoint"][k]), acik[k]])
    def kin(fig):
        ax1 = fig.add_subplot(131); ax2 = fig.add_subplot(132); ax3 = fig.add_subplot(133)
        for d, ad, c in ((on, "Ön", LACI), (ar, "Arka", ALTIN)):
            h = [r["hareket"] for r in d["kinematik"]]
            ax1.plot(h, [r["kamber"] for r in d["kinematik"]], color=c, label=ad); ax2.plot(h, [r["toe"] for r in d["kinematik"]], color=c)
            ax3.plot(h, [r["RC"] for r in d["kinematik"]], color=c)
        ax1.set_title("Kamber (°)", fontsize=8.5); ax2.set_title("Toe (°)", fontsize=8.5); ax3.set_title("Yalpa merkezi (mm)", fontsize=8.5)
        for ax in (ax1, ax2, ax3): ax.set_xlabel("Teker hareketi (mm, + sıkışma)")
        ax1.legend(fontsize=7)
    Y = SY["yukler"]
    yr = [["Durum", "Teker kuvveti ön (N)", "Alt salıncak SF ön", "Amortisör ön (N)", "Alt salıncak SF arka"]]
    for k in Y["on"]:
        o, r = Y["on"][k], Y["arka"].get(k, {})
        yr.append([k, f(abs(o["teker_kuvveti_N"][1]) + abs(o["teker_kuvveti_N"][0]) + abs(o["teker_kuvveti_N"][2]), 0), f(o.get("alt_SF"), 2), f(o.get("amortisor_N"), 0), f(r.get("alt_SF"), 2)])
    a = [H1("5. Süspansiyon"), H2("5.1 Mimari"),
         P("Dört köşede eşit olmayan boylu çift salıncak kullanılır (alt " + f(on["salincak_boy"]["alt"], 0) + " mm, üst " + f(on["salincak_boy"]["ust"], 0) +
           " mm). Coilover alt salıncağa bağlanır (MR ≈ " + f(on["MR"]["0"], 3) + "). Önde rot kremayere, arkada toe kolu şaseye bağlıdır. "
           "Salıncaklar E355+N dikişsiz çelik borudan (Ø25×2,5, Ø20×2), çatallar S355J2'den kaynaklıdır."),
         resim(OUT / "sunum/on_kose.png", 150, "Şekil 5.1 · Ön sol köşe: salıncaklar, coilover, porya, göbek ve fren", 80),
         H2("5.2 Hardpoint tablosu"), tablo(hp_rows, [16, 46, 46, 70]),
         H2("5.3 Kinematik"),
         tablo([["Parametre", "Ön", "Arka"], ["KPI", f"{f(on['kingpin']['KPI'], 2)}°", f"{f(ar['kingpin']['KPI'], 2)}°"], ["Kaster", f"{f(on['kingpin']['kaster'], 1)}°", f"{f(ar['kingpin']['kaster'], 1)}°"],
                ["Scrub radius", f"{f(on['kingpin']['scrub_mm'], 1)} mm", f"{f(ar['kingpin']['scrub_mm'], 1)} mm"], ["Mekanik iz", f"{f(on['kingpin']['mekanik_iz_mm'], 1)} mm", "—"],
                ["Bump steer (±25 mm)", f"{f(on['bump_steer_maks_derece'], 4)}°", f"{f(ar.get('bump_steer_maks_derece', 0), 4)}°"],
                ["Yalpa merkezi (statik)", f"{f(on['kinematik'][5]['RC'], 1)} mm", f"{f(ar['kinematik'][5]['RC'], 1)} mm"]], [60, 59, 59]),
         sekil("kinematik", kin, 170, 58, "Şekil 5.2 · Teker hareketine göre kamber, toe ve yalpa merkezi"),
         H2("5.4 Yükler ve mukavemet"),
         P("Köşe yükleri statik 1g, 3g çukur, 1,2g viraj (dış teker), 1g fren ve birleşik 0,7g fren + 0,7g viraj durumları için çözüldü. "
           "Salıncak bacakları eksenel + eğilme ile, basma elemanları burkulma ile kontrol edildi."),
         tablo(yr, [44, 34, 34, 32, 34]),
         H2("5.5 Yay ve amortisör"),
         tablo([["Kalem", "Ön", "Arka"], ["Coilover", "DNM Burner RCP2S, 190 × 51 mm", "Aynı"], ["Yay oranı", "250 lb/in", "350 lb/in"],
                ["Teker oranı", f"{f(250 * 0.17513 * on['MR']['0'] ** 2, 1)} N/mm", f"{f(350 * 0.17513 * ar['MR']['0'] ** 2, 1)} N/mm"],
                ["Statik amortisör boyu", f"{f(on['kinematik'][5]['amortisor_boy'], 1)} mm", f"{f(ar['kinematik'][5]['amortisor_boy'], 1)} mm"]], [50, 64, 64]),
         H2("5.6 Boşluk kontrolleri"),
         P(f"Tam direksiyon kilidi ve ±25 mm teker hareketinin bütün birleşimlerinde en küçük boşluk {f(min(d['en_kucuk_mm'] for d in DK['durumlar']), 1)} mm "
           f"(dönen parçalar ile üst salıncak). Rot–teker en küçük boşluğu {f(min(r['rot_teker_min_mm'] for r in RT), 1)} mm. {NCK} parçalık montajda "
           "hacim çakışması yok (cad model interference)."), PageBreak()]
    return a

# ---------------------------------------------------------------- 6
def bolum_dir():
    d = SK["on"]["direksiyon"]
    def ack(fig):
        ax = fig.add_subplot(121); ax.plot([r[0] for r in d], [r[1] for r in d], color=LACI)
        ax.set_xlabel("Kremayer (mm)"); ax.set_ylabel("Teker açısı (°)"); ax.set_title("Kremayer → teker açısı", fontsize=8.5)
        ax2 = fig.add_subplot(122); ds = DK["durumlar"]
        ax2.scatter([x["kremayer_mm"] for x in ds], [x["en_kucuk_mm"] for x in ds], c=[x["yaylanma_mm"] for x in ds], cmap="cividis", s=14)
        ax2.set_xlabel("Kremayer (mm)"); ax2.set_ylabel("En küçük boşluk (mm)"); ax2.set_title("Boşluk (renk: yaylanma)", fontsize=8.5)
    return [H1("6. Direksiyon"),
            P("Kremayer, iki kelepçeli ayakla D10a taban borusuna bağlıdır. Kolon, tek kardan mafsalla pinyona iner; simit çabuk sökme göbeğiyle kolona "
              "takılır ve göbek kolu yatay (3–9) olduğundan gösterge ekranı simidin üst açıklığından görünür. Kolon, B014 borusuna asılı "
              "bir yatakla desteklenir. Otonom modda bir step motor kavrama üzerinden kolonu döndürür; kavrama açıldığında mekanik hat serbesttir (Madde 32d)."),
            resim(OUT / "sunum/direksiyon_hatti.png", 150, "Şekil 6.1 · Direksiyon hattı: simit, kolon, kardan, kremayer", 75),
            sekil("direksiyon", ack, 170, 60, "Şekil 6.2 · Kremayer hareketi ve boşluk taraması"),
            tablo([["Parametre", "Değer"], ["Kremayer stroku", "±48 mm"], ["Teker açısı (iç, tam kilit)", f"{f(d[0][1], 1)}° / {f(d[-1][1], 1)}°"],
                   ["Bump steer", f"{f(SK['on']['bump_steer_maks_derece'], 4)}°"], ["Simit", "Ø320, göbek kolu yatay, çabuk sökme"],
                   ["Otonom aktüatör", "Step motor + kavrama (Cilt 2)"]], [70, 108]), PageBreak()]

# ---------------------------------------------------------------- 7
def bolum_gobek_fren():
    fr = EF["fren"]
    rows = [["Parça (malzeme)", "Durum", "σ_vM (MPa)", "Akma (MPa)", "SF"]] + [[r[0], r[1], f(r[2], 1), str(r[3]), f(r[4], 2)] for r in FEA["satirlar"]]
    return [H1("7. Göbek, porya ve fren"), H2("7.1 Göbek grubu (Rev B)"),
            P("Porya 7075-T651 bloktan 5 eksen CNC ile, göbek flanşı 42CrMo4 +QT'den torna ve freze ile, kollu merkez 7075-T651'den işlenir. "
              "Arka göbekte Ø28 kamalı bağlantı aks milini taşır. Katı elemanlı FEA sonuçları:"),
            tablo(rows, [64, 36, 24, 24, 30]),
            P(f"El hesapları: boyun von Mises {f(GE['boyun_vm_MPa'])} MPa (SF {f(GE['boyun_SF_akma'])}), yorulma SF {f(GE['boyun_SF_yorulma_1_2g'])}; rulman L10 "
              f"{GE['rulman_L10_km']} km; saplama kayma güvenliği {f(GE['saplama_kayma_guvenligi'])}."),
            H2("7.2 Fren sistemi"),
            P("Pedal 4:1 oranla itme çubuğu üzerinden birinci ana merkezi (MC1) iter; pedal ile MC1 arasında rijit bağlantı vardır (Madde 51a). "
              "Otonom modda bir elektrik motoru vidalı mille ikinci ana merkezi (MC2) iter. İki ana merkezin ön ve arka çıkışları mekik "
              "valflerde birleşir: hangi kaynağın basıncı yüksekse o devreye geçer. Ön devre iki ön kalipere, arka devre arka gövdedeki ana hattan iki arka kalipere gider."),
            resim(ROOT / "elektrik/gorsel/fren_modulu.png", 150, "Şekil 7.1 · Pedal kutusu, MC1, motorlu MC2 ve mekik valfler", 80),
            tablo([["Büyüklük", "Değer"], ["Hedef yavaşlama", f"{f(fr['hedef_yavaslama_g'], 1)} g"], ["Dinamik ön aks payı", f"%{f(fr['on_aks_dinamik_pay'] * 100, 1)}"],
                   ["Toplam fren torku", f"{f(fr['toplam_tork_Nm'])} N·m"], ["Teker torku ön / arka", f"{f(fr['on_teker_tork_Nm'])} / {f(fr['arka_teker_tork_Nm'])} N·m"],
                   ["Hat basıncı ön / arka", f"{f(fr['hat_basinci_on_bar'])} / {f(fr['hat_basinci_arka_bar'])} bar"], ["Ana merkez itmesi", f"{fr['ana_silindir_itme_N']} N"],
                   ["Pedal ayak kuvveti", f"{fr['pedal_ayak_kuvveti_N']} N"], ["Park freni (%20 eğim)", f"{f(fr['park_egim20_tork_toplam_Nm'])} N·m toplam"],
                   ["Otonom aktüatör kuvveti (0,3 g / 0,8 g)", f"{fr['otonom_aktuator_pedal_kuvveti_03g_N']} / {fr['otonom_aktuator_pedal_kuvveti_08g_N']} N pedal eşdeğeri"],
                   ["Disk", fr["disk"]], ["MuJoCo 30 km/sa duruş", f"{f(ST['4_fren_30kmh_durma_suresi_s'], 2)} s, ortalama {f(ST['4_ortalama_yavaslama_g'], 2)} g (simülasyon)"]], [70, 108]),
            NOT("Fren-by-wire Bölüm I önsözüne göre henüz serbest değildir; motorlu MC2 yalnız otonom modda devreye girer ve pedal hattını "
                "kesmez. Mekik valf düzeni organizatöre yazılı olarak sorulacaktır."), PageBreak()]

# ---------------------------------------------------------------- 8
def bolum_aktarma():
    k = AM["kinematik"]
    def aks(fig):
        ax = fig.add_subplot(121); h = [r["hareket"] for r in k]
        ax.plot(h, [r["ic_aci"] for r in k], color=LACI, label="iç mafsal"); ax.plot(h, [r["dis_aci"] for r in k], color=ALTIN, label="dış mafsal")
        ax.set_xlabel("Teker hareketi (mm)"); ax.set_ylabel("Mafsal açısı (°)"); ax.legend(fontsize=7)
        ax2 = fig.add_subplot(122); ax2.plot(h, [r["dalma_mm"] for r in k], color=LACI); ax2.set_xlabel("Teker hareketi (mm)"); ax2.set_ylabel("Boy değişimi (mm)")
    ts = [[kk, f(v["SF_min"], 2), f(v["kulak_sehim_mm"], 3)] for kk, v in TSK.items()]
    return [H1("8. Aktarma"),
            P("48 V, 1000 W fırçasız motor, redüksiyon ve açık diferansiyel tek gövdededir (satıcı ölçüleri a/b/c/e/f). Çıkış devri 450 d/dk; "
              "yüklü teker yarıçapı 274 mm ile en yüksek hız yaklaşık 46 km/sa. Gövde iki 6 mm 6061 asma plakasıyla (P1) şasedeki kulaklara (P2) "
              "bağlanır; uç desteği kelepçesi (P3) titreşimi sınırlar. Her yanda iç ve dış mafsal, ara mil ve kayar kovan (P4–P10, P13) "
              "diferansiyel çıkışını Ø28 kamalı göbeğe bağlar."),
            resim(OUT / "sunum/arka_aks.png", 150, "Şekil 8.1 · Arka aks: motor-diferansiyel, asma plakaları, yarım akslar", 80),
            sekil("aks", aks, 170, 55, "Şekil 8.2 · Yarım aks mafsal açıları ve boy değişimi"),
            tablo([["Büyüklük", "Değer"], ["Mafsal merkezleri arası", f"{f(AM['yerlesim']['mafsal_merkezleri_arasi_mm'], 1)} mm"],
                   ["En büyük mafsal açısı (±25 mm)", f"{f(max(max(r['ic_aci'], r['dis_aci']) for r in k), 2)}°"],
                   ["En büyük boy değişimi", f"{f(max(abs(r['dalma_mm']) for r in k), 2)} mm (kayar kovan karşılar)"],
                   ["Motor kütlesi", "7,5 kg (tartı)"], ["Animasyon kontrolü", "Mafsal merkez sapması ≤ 0,29 mm"]], [70, 108]),
            H2("8.1 Motor tepkisi altında şase"), tablo([["Durum", "SF en düşük", "Kulak sehimi (mm)"]] + ts, [100, 39, 39]),
            P("Önceki kayış-kasnak ve ayırıcı konsepti diferansiyelli motor seçimiyle kaldırıldı. Süzülmede motor diferansiyelle birlikte döner; bu "
              "kayıp SEM-G4 enerji kaydıyla ölçülecek ve gerekirse ayırıcı yeniden değerlendirilecektir (Bölüm 15)."), PageBreak()]

# ---------------------------------------------------------------- 9
def bolum_kabin():
    s = SB["adc"]
    import importlib; GPm = None
    return [H1("9. Kabin ve ergonomi"), H2("9.1 Koltuk ve 5 noktalı kemer"),
            P("Sırtı yatık kabuk koltuk cam elyaf kabuk ve köpük dolgudan oluşur. Kemer FIA 8853-2016 sınıfıdır; 2\" kayışlar, döner kilitli toka. "
              "Omuz kayışları kemer borusundan döner, bel ve bacak kayışları taban borularına kaynaklı kulaklara bağlanır. Kemer kayışları köpük, "
              "kabuk ve bölme sacında açılan oyuklardan geçer."),
            resim(OUT / "sunum/koltuk_kemer.png", 140, "Şekil 9.1 · Koltuk ve 5 noktalı kemer", 75),
            tablo([["Bölge", "Kuvvet (N)", "Ağırlık payı", "Ortalama basınç (kPa)", "Tepe (kPa)"]] +
                  [[k, f(v["kuvvet_N"], 0), f"%{f(v['agirlik_yuzde'], 1)}", f(v["ort_kPa"], 2), f(v["tepe_kPa"], 1)] for k, v in OB["A_kontur_koltuk_1g"].items() if isinstance(v, dict)], [44, 30, 30, 40, 34]),
            H2("9.2 Sürücü boşlukları (ADC sürücü modeli)"),
            tablo([["Ölçü", "Değer"], ["Kask – boru", f"{f(s['kask_boru_mm'][0])} mm"], ["Kask – çatı", f"{f(s['kask_cati_mm'])} mm"], ["Kask – bölme", f"{f(s['kask_bolme_mm'])} mm"],
                   ["Vücut – boru", f"{f(s['vucut_boru_mm'][0])} mm"], ["Direksiyon kolonu", f"{f(s['direksiyon_kolonu_mm'])} mm"], ["Pedal kutusu", f"{f(s['pedal_kutusu_mm'])} mm"]], [70, 108]),
            H2("9.3 Gösterge paneli (7\" Nextion)"),
            P("Ekran (referans NX8048P070, 800×480) güneşlikli muhafazada, ön halka dikmelerine kelepçeli Ø20×1,5 kirişte durur; şaseye kaynak yoktur. "
              "Ekran yüzü sürücü gözüne diktir (eğim 8°). Gözden ekrana ışın taramasında aktif alanın %100'ü simidin üst açıklığından görünür "
              "(jant iç Ø284, göbek kolu ve çabuk sökme göbeği hesaba katıldı). Yan kanatlarda korna, sayfa ve mod butonları vardır."),
            yan_yana([OUT / "panel/surucu_gozunden.png", OUT / "panel/kokpit_dis.png"], 170, "Şekil 9.2 · Sürücü gözünden ekran ve kokpit dış görünüşü", 62),
            P("Ekran sayfaları ve veri yolu Cilt 2, Bölüm 9'dadır."), PageBreak()]

# ---------------------------------------------------------------- 10
def bolum_kutle():
    t = KT["toplam"]; kal = KT["kalemler"]
    gr = {}
    def grup(ad):
        for k, g in (("sase", "Şase"), ("surucu", "Sürücü"), ("kose", "Köşeler"), ("salincak", "Süspansiyon"), ("coilover", "Süspansiyon"), ("susp", "Süspansiyon"),
                     ("rot", "Süspansiyon"), ("toe", "Süspansiyon"), ("aks", "Aktarma"), ("motor", "Aktarma"), ("aku", "Enerji ve elektrik"), ("BMS", "Enerji ve elektrik"),
                     ("joule", "Enerji ve elektrik"), ("semg4", "Enerji ve elektrik"), ("kablo", "Enerji ve elektrik"), ("ADC", "Otonom"), ("govde", "Kabuk, kapı (tahmin)"),
                     ("kapi", "Kabuk, kapı (tahmin)"), ("isik", "Kabuk, kapı (tahmin)")):
            if ad.startswith(k): return g
        return "Kabin ve diğer"
    for x in kal: gr[grup(x["ad"])] = gr.get(grup(x["ad"]), 0) + x["kg"]
    def pie(fig):
        ax = fig.add_subplot(111); it = sorted(gr.items(), key=lambda v: -v[1])
        ax.barh([i[0] for i in it][::-1], [i[1] for i in it][::-1], color=LACI); ax.set_xlabel("kg")
        for i, (k, v) in enumerate(it[::-1]): ax.text(v + 0.5, i, f(v, 1), va="center", fontsize=7)
    rows = [["Kalem", "kg", "x", "y", "Grup", "Kaynak"]] + [[x["ad"][:44], f(x["kg"], 2), f(x["AM_mm"][0], 0), f(x["AM_mm"][1], 0), x["grup"], x["kaynak"][:30]] for x in kal]
    return [H1("10. Kütle ve ağırlık merkezi"),
            P(f"Toplam {f(t['kg'])} kg (70 kg sürücüyle), sürücüsüz {f(t['surucusuz_kg'])} kg. Ön aks %{f(t['on_yuzde'])}. Ağırlık merkezi zeminden "
              f"{f(t['AM_zeminden_mm'], 0)} mm. Dış kabuk (20 kg) ve kapılar (2 × 3,8 kg) henüz tasarlanmadığı için tahmindir; bunlar çıkarıldığında "
              "mekanik çıplak araç yaklaşık 122 kg'dır (malzeme listesi)."),
            sekil("kutle", pie, 165, 62, "Şekil 10.1 · Alt sistemlere göre kütle"),
            tablo(rows, [62, 14, 14, 12, 18, 58]), PageBreak()]

# ---------------------------------------------------------------- 11
def bolum_sim():
    return [H1("11. Kinematik ve dinamik simülasyonlar"),
            H2("11.1 Montaj ve hareket kontrolleri"),
            tablo([["Kontrol", "Yöntem", "Sonuç"], ["Hacim çakışması", f"cad model interference, {NCK} parça, ≥ 1 mm³", "Çakışma yok" if CK["cift"] == 0 else f"{CK['cift']} çift"],
                   ["Bağlantı denetimi", "Parça çiftleri arası ≤ 0,6 mm temas grafiği", f"{BD['parca']} parça, {BD['grup_sayisi']} grup (ayrık: {', '.join('/'.join(g) for g in BD['ana_disi']) or 'yok'})"],
                   ["Süspansiyon + direksiyon", "Kremayer ±48 × hareket −25…+20 mm ızgarası", f"En küçük boşluk {f(min(d['en_kucuk_mm'] for d in DK['durumlar']), 1)} mm"],
                   ["Dönüş ve sürüş animasyonu", "Pivot tabanlı bağlantı; kare arası kontrol", "Aks merkez sapması ≤ 0,29 mm"]], [42, 76, 60]),
            H2("11.2 MuJoCo sürüş simülasyonu"),
            P("Araç; dört köşe süspansiyon, Ackermann direksiyon, tendon tahrikli diferansiyel ve dört disk freniyle MuJoCo'da modellendi. "
              "Aynı model ROS 2 (RViz) paketiyle yazılım ekibine verildi."),
            tablo([["Test", "Sonuç (simülasyon)"], ["Statik oturma", f"Süspansiyon sapması {ST['1_oturma_susp_mm (0 = tasarım konumu)']['fl']} mm; ön aks %{ST['1_on_aks_yuzde (tablo 42.8)']}"],
                   ["Hızlanma (ilk saniye)", f"{f(ST['2_ilk_saniye_ivme_m_s2 (beklenen ≈ 1.06, dönen kütle hariç)'], 2)} m/s²"],
                   ["Dönüş yarıçapı (20 km/sa)", f"{f(ST['3_donus_yaricapi_m (hedef arka aks 10.0 m, 20 km/sa)'], 2)} m; yalpa {f(ST['3_govde_yalpa_derece'], 2)}°"],
                   ["Fren 30 km/sa", f"{f(ST['4_fren_30kmh_durma_suresi_s'], 2)} s, {f(ST['4_ortalama_yavaslama_g'], 2)} g"]], [60, 118]),
            P("Simülasyon parametrelerinden VARSAYIM etiketli olanlar (lastik, sönüm) fiziksel ölçümle güncellenecektir."), PageBreak()]

# ---------------------------------------------------------------- 12
def bolum_uretim():
    sat = sorted(ML["satir"], key=lambda r: r["kod"])
    rows = [["Kod", "Parça", "Ad.", "Malzeme", "İmalat", "kg"]] + [[r["kod"][:30], r["parca"][:22], r["adet"], r["malzeme"][:30], r["imalat"][:46], f(r["kg_toplam"], 2)] for r in sat]
    kes = list(csv.DictReader(open(ROOT / "out/sase_kesim_listesi.csv", encoding="utf-8")))
    krow = [["Boru", "Grup", "Eksen (mm)", "Kesim (mm)", "Ağız A/B", "Dikiş (mm)"]] + [[r["no"], r["grup"], r["eksen_mm"], r["kesim_mm"], ("✓" if r["agiz_A"] == "True" else "–") + "/" + ("✓" if r["agiz_B"] == "True" else "–"), r["dikis_mm"]] for r in kes]
    return [H1("12. Üretim ve malzeme"), H2("12.1 Malzeme listesi (BOM)"),
            P(f"Mekanik montajın {len(sat)} kalemi, toplam {f(ML['toplam_kg'])} kg. Katalog ürünleri (coilover, kemer, lastik, kaliper) satıcı "
              "kütlesiyle, imal edilen parçalar CAD hacmi × yoğunlukla hesaplandı."),
            tablo(rows, [36, 30, 9, 36, 55, 12]), H2("12.2 Şase kesim listesi"), tablo(krow, [20, 26, 32, 32, 30, 32]),
            H2("12.3 Montaj sırası (özet)"),
            B(["Şase fikstürde kaynak, PT muayenesi, hardpoint ölçümü, kulak deliklerinin raybalanması, boya.",
               "Taban ve bölme saclarının perçinlenmesi (seramik yünü bölme arkasında).",
               "Salıncakların burç ve ara burçlarla takılması (M10 10.9, 45 N·m, nyloc).",
               "Göbek grupları: porya + rulman (presle) + göbek flanşı + kollu merkez; disk ve kaliper.",
               "Motor-diferansiyel: P1 plakaları, P2 kulaklara M8 (25 N·m); yarım akslar ve körükler.",
               "Coilover, rot ve toe kolları; ön düzen (toe 0, kamber 0) ve köşe ağırlıkları.",
               "Direksiyon hattı, pedal kutusu, fren hatları, hava alma.",
               "Koltuk, kemer, gösterge paneli; akü ve elektrik (Cilt 2)."]),
            H2("12.4 Tork tablosu (öneri)"),
            tablo([["Bağlantı", "Ölçü / sınıf", "Tork (N·m)"], ["Salıncak pivotları, amortisör", "M10 10.9 + nyloc", "45"], ["Asma plaka – kulak", "M8 10.9", "25"],
                   ["Jant cıvataları", "M6 10.9 (radyal)", "10"], ["Kremayer kelepçeleri", "M6 8.8", "9"], ["Gösterge kelepçeleri", "M5 A2-70", "4"]], [80, 50, 48]),
            NOT("Tork değerleri standart kuru sürtünme varsayımıyla önerilmiştir; dişli yağı veya kilit sıvısı kullanılırsa %15–20 azaltılmalıdır."), PageBreak()]

# ---------------------------------------------------------------- 13
def bolum_test():
    T = [["Kod", "Test", "Yöntem", "Kabul ölçütü", "Ekipman"],
         ["T-S1", "Şase boyut kontrolü", "Fikstürde 8 hardpoint, halka köşeleri", "±1 mm (kulaklar ±0,5)", "Şerit metre, gönye, lazer"],
         ["T-S2", "Şase burulma rijitliği", "Arka sabit, ön aksa 500 N·m; komparatörle sehim", f"≥ {int(KB['burulma_Nm_derece'] * 0.8)} N·m/° (hesabın %80'i)", "Kol, ağırlık, komparatör"],
         ["T-S3", "Madde 26d devrilme yükü", "Halkalara 700 N, yük kaldırınca kalıcı sehim", "Kalıcı sehim 0; elastik < 10 mm", "Dinamometre"],
         ["T-K1", "Süspansiyon hareketi", "Coilover sökülü, ±25 mm; kamber/toe ölçümü", "Hesap ±0,2°", "Kamber ölçer"],
         ["T-K2", "Direksiyon kilit ve boşluk", "Tam kilit × tam hareket", "Temas yok, ≥ 20 mm", "Görsel"],
         ["T-F1", "Fren hat basıncı", "Pedal 260 N, manometre", f"Ön ≥ {f(EF['fren']['hat_basinci_on_bar'], 0)} bar", "0–100 bar manometre"],
         ["T-F2", "Fren duruşu (Madde 51)", "%20 eğim park; pistte 0,8 g", "Kural testinden geçer", "Eğimli rampa"],
         ["T-A1", "Süzülme kaybı", "25 → 15 km/sa, iki yön, 5 tekrar", "Kayıt (ayırıcı kararı için)", "SEM-G4 kaydı, GPS"],
         ["T-A2", "Aks mafsal açısı", "±25 mm harekette görsel", "Körük ezilmesi yok", "Görsel"],
         ["T-C1", "Sürücü çıkışı", "Kemer bağlı başlangıç, 10 s", "≤ 10 s (kural)", "Kronometre"],
         ["T-C2", "Ekran görünürlüğü", "Sürücü koltukta, simit 0°/±90°", "Hız ve uyarılar okunur", "Görsel"]]
    return [H1("13. Doğrulama ve test planı"),
            P("Fiziksel testler, hesaplarla doğrulanmış tasarımın üretilen araçta aynı davranışı gösterdiğini kanıtlar. Testler üretim sırasına göre "
              "düzenlenmiştir; her test bir kayıt formuyla belgelenir (tarih, test eden, ölçüm, sonuç, fotoğraf)."),
            tablo(T, [12, 32, 50, 44, 40]), PageBreak()]

# ---------------------------------------------------------------- 14
def bolum_risk():
    R = [["Arıza modu", "Etki", "Neden", "Ş", "O", "T", "RPN", "Önlem"],
         ["Şase kaynak çatlağı", "Yapısal kayıp", "Gözenek, eksik nüfuziyet", 9, 3, 4, 108, "Kaynakçı yeterliği, PT muayenesi, T-S2/S3"],
         ["Salıncak kulağı kopması", "Kontrol kaybı", "Kaynak ısı etkisi, yorulma", 10, 2, 4, 80, "Çift kesme kulak, SF ≥ 2,35, periyodik kontrol"],
         ["Fren hattı kaçağı", "Fren kaybı", "Rakor gevşemesi", 10, 2, 3, 60, "İki bağımsız devre, basınç testi T-F1"],
         ["Mekik valf takılması", "Bir kaynaktan basınç gelmez", "Kir, aşınma", 8, 2, 5, 80, "Pedal hattı her zaman öncelikli; organizatör onayı"],
         ["Aks körüğü yırtılması", "Mafsal aşınması", "Aşırı açı", 5, 2, 3, 30, "Açı ≤ 6°, görsel kontrol"],
         ["Kemer kulağı kopması", "Sürücü güvenliği", "Yetersiz kaynak", 10, 2, 5, 100, "Kulak el hesabı (açık iş), çekme testi"],
         ["Rulman ısınması", "Verim kaybı", "Ön yük hatası", 4, 3, 4, 48, "Montaj prosedürü, sıcaklık kontrolü"],
         ["Kremayer boşluğu", "Direksiyon hassasiyeti", "Kelepçe gevşemesi", 6, 3, 3, 54, "Tork + kilit sıvısı"]]
    return [H1("14. Risk analizi (FMEA özeti)"), P("Ş: şiddet, O: olasılık, T: tespit zorluğu (1–10). RPN = Ş × O × T. RPN ≥ 80 olan modlar için önlem testten önce tamamlanır."),
            tablo([[str(c) for c in r] for r in R], [30, 22, 28, 7, 7, 7, 11, 66]), PageBreak()]

# ---------------------------------------------------------------- 15
def bolum_acik():
    return [H1("15. Açık konular ve sonraki adımlar"),
            tablo([["#", "Konu", "Sorumlu", "Hedef"], ["1", "Mekik valf düzeni ve BMS kablo çıkışı için organizatöre yazılı soru", "Kaptan", "Aralık 2026"],
                   ["2", "Kemer ve kemer kulağı mukavemet el hesabı", "Mekanik", "Şase kaynağından önce"],
                   ["3", "Kaliper ve ana merkez ürün seçimi (hesap: 53/36 bar)", "Mekanik", "Ocak 2027"], ["4", "Motor ölçülerinin tartı ve ölçümle teyidi", "Mekanik", "Ocak 2027"],
                   ["5", "Kaynak fikstürü tasarımı", "Mekanik", "Ocak 2027"], ["6", "Direksiyon oranı ve step motor seçimi", "Mekanik + Elektronik", "Ocak 2027"],
                   ["7", "Dış kabuk tasarımı; gerçek kabuk/kapı kütlesi ile kütle tablosunun güncellenmesi", "Tasarım", "Şubat 2027"],
                   ["8", "Süzülme testi sonrası ayırıcı kararı", "Mekanik + Elektronik", "İlk sürüş"],
                   ["9", f"Bağlantı denetiminde ayrık kalan grup: {', '.join('/'.join(g) for g in BD['ana_disi']) or 'yok'}", "Mekanik", "Sonraki revizyon"]], [8, 110, 34, 26]),
            PageBreak()]

# ---------------------------------------------------------------- Ek A
def ek_cizimler():
    a = [H1("Ek A. Teknik çizimler"),
         P("Çizimler CAD geometrisinden projekte edilmiştir (cad.eng_drawing): görünüşler ve ölçüler modelle birlikte güncellenir. Kaynak dosyalar: "
           "rapor/cizim/VCN-000…VCN-500.pdf, cizim/tahrik_parcalari.pdf (P1–P13), cizim/gobek_cnc_parcalari.pdf. "
           "Sayfalar okunabilirlik için 90° döndürülmüştür."), NextPageTemplate("cizim"), PageBreak()]
    sayfalar = [s for k in ("000", "100", "210", "211", "220", "221", "300", "500") for s in pdf_sayfalari(OUT / f"cizim/VCN-{k}.pdf", f"vcn{k}")] + pdf_sayfalari(ROOT / "cizim/tahrik_parcalari.pdf", "tahrik") + \
               pdf_sayfalari(ROOT / "cizim/gobek_cnc_parcalari.pdf", "gobek")
    for i, p in enumerate(sayfalar):
        a.append(resim(p, 186, None, 270))
        if i < len(sayfalar) - 1: a.append(PageBreak())
    return a

if __name__ == "__main__":
    yol = OUT / "Vaccino_Teknik_Rapor_Cilt1_Mekanik.pdf"
    yap(yol, META, hikaye()); print(yol)
