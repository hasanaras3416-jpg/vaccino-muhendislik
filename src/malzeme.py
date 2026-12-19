"""Vaccino malzeme kaydı (2 Ara 2026) — her parça için tek kaynak: standart, temper, yarı mamul, ısıl işlem, yüzey, dayanım.
Dayanım değerleri ilgili standardın EN KÜÇÜK garanti değerleridir (tasarım bunlarla kontrol edilir); tipik değer değil.
Kullanım: malzeme.ata(parca) → parça etiketine göre kayıt; malzeme.cad_malzemesi(anahtar) → build123d malzemesi (STEP/kütle)."""
import re

M = {
    "AL6061_T6_BORU": dict(ad="EN AW-6061-T6 dikişsiz çekme boru", std="EN 754-7 (çekme boru), EN 755-2 (özellikler)", rho=2700,
        Rp02=240, Rm=260, ek="Kaynak bölgesi (TIG, 4043/5356 tel): Rp0,2 ≈ 103 MPa (Aluminum Design Manual Ftyw) — şase hesabı bununla",
        yari_mamul="Ø30×2 mm, 6 m boy", isil="T6 (kaynak sonrası yaşlandırma yok)", yuzey="Kaynak sonrası fırça + astar/boya"),
    "AL6061_T651_LEVHA": dict(ad="EN AW-6061-T651 levha", std="EN 485-2", rho=2700, Rp02=240, Rm=290,
        yari_mamul="3 / 5 / 6 mm levha (kalınlık parçaya göre)", isil="T651 (gerilim giderilmiş)", yuzey="Çapak alma; kaynaklı parçalar boyalı, cıvatalı parçalar anodize (Tip II)"),
    "AL7075_T651_BLOK": dict(ad="EN AW-7075-T651 levha/blok", std="EN 485-2, EN 573-3", rho=2810, Rp02="440 (t 50–60 mm) / 460 (t 25–50 mm)",
        Rm="525 / 530", yari_mamul="Blok — parça başına stok ölçüsü CNC paketinde", isil="T651 (germe ile gerilim giderilmiş) — KAYNAK YAPILMAZ",
        yuzey="Anodize Tip II (siyah veya doğal) 10–15 µm; rulman yuvası ve rotil gözleri maskelenir"),
    "42CRMO4_QT": dict(ad="42CrMo4 +QT ıslah çeliği (1.7225)", std="EN 10083-3", rho=7850,
        Rp02="750 (Ø16–40) / 650 (Ø40–100)", Rm="1000–1200 / 900–1100", yari_mamul="Islahlı çubuk (Ø ve boy parçaya göre)",
        isil="+QT, 28–34 HRC (malzeme belgesi EN 10204 3.1 istenir) — KAYNAK YAPILMAZ", yuzey="Rulman/kama yüzeyleri taşlanmış; diğer yüzeyler siyah oksit veya çinko-nikel"),
    "E355_N_BORU": dict(ad="E355+N dikişsiz hassas çelik boru", std="EN 10305-1", rho=7850, Rp02=355, Rm="490–630",
        yari_mamul="Ø25×2,5 ve Ø20×2", isil="+N (normalize)", yuzey="Kaynak sonrası kumlama + toz boya veya galvaniz"),
    "S355J2_LEVHA": dict(ad="S355J2 yapı çeliği levha", std="EN 10025-2", rho=7850, Rp02=355, Rm="470–630",
        yari_mamul="4–5 mm levha (salıncak çatal ve kulakları)", isil="—", yuzey="Salıncakla birlikte boyanır"),
    "S235JR_SAC": dict(ad="S235JR çelik sac", std="EN 10025-2 / EN 10130", rho=7850, Rp02=235, Rm="360–510",
        yari_mamul="1,5 mm sac", isil="—", yuzey="Toz boya; akü tarafı yalıtım kaplaması (Madde 57: kesintisiz metal tepsi)"),
    "AL5754_H22_SAC": dict(ad="EN AW-5754-H22 sac", std="EN 485-2", rho=2670, Rp02=130, Rm="220–270",
        yari_mamul="1 mm sac", isil="H22", yuzey="Doğal / boyalı"),
    "X30CR13_DISK": dict(ad="X30Cr13 (1.4028) paslanmaz fren diski", std="EN 10088-2", rho=7700, Rp02="≥600 (sertleştirilmiş)",
        Rm="≥800", yari_mamul="Ø160×3,5 hazır disk (katalog) ya da 4 mm levhadan lazer + taşlama", isil="38–42 HRC", yuzey="Yüzey taşlama Ra ≤ 0,8"),
    "GFRP": dict(ad="Cam elyaf / epoksi kompozit (el yatırması, %35–40 elyaf)", std="—", rho=1800, Rp02="—", Rm="≈200 (çekme)",
        yari_mamul="600 g/m² dokuma + epoksi; 3 mm kabuk (koltuk), 2 mm (kapı)", isil="Oda sıcaklığında kür + 60 °C son kür", yuzey="Jelkot"),
    "EPP_KOPUK": dict(ad="EPP köpük 45 g/L", std="—", rho=45, Rp02="—", Rm="—", yari_mamul="Kalıp ya da kesilmiş blok", isil="—", yuzey="Kumaş kaplama"),
    "PC_LEVHA": dict(ad="Polikarbonat levha (UV korumalı)", std="—", rho=1200, Rp02="—", Rm="≈65", yari_mamul="3 mm levha, ısıl şekillendirme", isil="—", yuzey="Sert kaplamalı"),
    "NEOPREN": dict(ad="Neopren (CR) körük", std="katalog", rho=1230, Rp02="—", Rm="—", yari_mamul="Hazır kardan körüğü", isil="—", yuzey="—"),
    "KATALOG": dict(ad="Hazır ürün (üretici malzemesi)", std="katalog", rho=None, Rp02="—", Rm="—", yari_mamul="Satın alma", isil="—", yuzey="—"),
}

# etiket öneki → (malzeme anahtarı, imalat, not)
KURAL = [
    # 12 Ara kaptan kararları (A1, B1): özel desenler genel desenlerden önce
    (r"^rot_on_ic_rot_basi", "KATALOG", "QA1 GMR4T rot başı, 1/4\" delik, 1/4-28 sağ erkek, paslanmaz + PTFE (16 Ara onaylı)", "İç rot başı"),
    (r"^rot_on_kaz_catali", "KATALOG", "Kaz kremayer çatalı 6061-T6 (ETG-0234, kremayerle gelir)", "Kremayer çatalı"),
    (r"^rot_on_catal_civatasi", "KATALOG", "1/4\" cıvata + top hat + somun (Kaz, kremayerle gelir)", "Çatal cıvatası"),
    (r"^rot_on_adaptor", "42CRMO4_QT", "Rot iç adaptörü VCN-v11-410 (1/4-28 ↔ M10×1,25 sol)", "Rot adaptörü"),
    (r"^rot_on_kontra", "KATALOG", "Kontra somun 1/4-28 / M10×1,25 sol", "Kontra somun"),
    (r"^(rot|toe)_ara_burc", "42CRMO4_QT", "Yüksek açılı konik ara burç (CNC, Ø17→Ø12 × 7), rot başı çift kesme (B1)", "Rot başı ara burcu"),
    (r"^(rot|toe)_basi_ic_bilezik", "KATALOG", "Rot başı iç bileziği (SIKAC 10 M ürününün parçası, temsili)", "Rot başı bileziği"),
    (r"^civata_M8_46h", "KATALOG", "ISO 4017 M8 10.9 + ISO 10511 nyloc, 46h flanşı (A1); yarış öncesi tork kontrol listesi", "Cıvata takımı"),
    (r"^sase_46h", "AL6061_T6_BORU", "Ø30×2 boru + Ø64×6 6061-T651 flanş; manşon şaseye, flanşlar boruya TIG (A1, madde 46h)", "46h sökülebilir boru"),
    (r"^bagaj_kabi_ayagi", "AL6061_T651_LEVHA", "20×20×2 Al köşebent, boruya perçinli kelepçe", "Bagaj kabı ayağı"),
    (r"^bagaj_kabi", "AL5754_H22_SAC", "1 mm sac, bükülmüş tava + perçin (madde 46h taban ve yan duvar)", "Bagaj kabı"),
    (r"^B\d{3}", "AL6061_T6_BORU", "Kesim (balık ağzı) + TIG kaynak", "Şase borusu"),
    (r"^(alt|ust)_salincak", "E355_N_BORU", "Boru kesim + fikstürde MAG/TIG kaynak; çatal/kulaklar S355J2", "Salıncak"),
    (r"^(rot|toe_kolu)", "E355_N_BORU", "Boru + kaynaklı dişli uç; SIKAC 10 M rot başı katalog", "Rot / toe kolu"),
    (r"^amortisor_ust_braketi", "AL6061_T651_LEVHA", "Lazer kesim 5 mm + şaseye TIG kaynak", "Amortisör üst braketi"),
    (r"^salincak_kulagi", "AL6061_T651_LEVHA", "Lazer kesim 5 mm + şase borusuna TIG kaynak (çift kesme)", "Salıncak şase kulağı"),
    (r"^toe_kulagi", "AL6061_T651_LEVHA", "Lazer kesim 5 mm + D5 borusuna TIG kaynak (çift kesme)", "Toe kolu şase kulağı"),
    (r"^cekme_kancasi", "AL6061_T651_LEVHA", "10 mm göz plakası + 2× 5 mm takviye, burun B001/D14 altına TIG kaynak (Madde 46j)", "Çekme kancası"),
    (r"^on_darbe_plakasi", "AL5754_H22_SAC", "1,5 mm sac, x=0 çerçevesine 6× M6 perçin somun", "Ön darbe plakası"),
    (r"^on_darbe_emici", "KATALOG", "5052 Al bal peteği 3/8\"-0,0010 (≈37 kg/m³, σ_ez ≈0,55 MPa), 380×200×150, plakaya yapıştırma", "Ön darbe emici"),
    (r"^gosterge_paneli_muhafaza", "GFRP", "3B baskı ASA/PETG-CF muhafaza (prototip) veya GFRP el yatırması; güneşlikli, 4× M3 ekran dikmesi", "Gösterge paneli muhafazası"),
    (r"^nextion_7in", "KATALOG", "Nextion 7\" HMI (referans NX8048P070, 800×480, UART); ölçü VARSAYIM, tedarikte teyit", "Gösterge ekranı"),
    (r"^panel_butonu", "KATALOG", "Ø22 IP65 basmalı buton (korna / sayfa / mod; kırmızı: acil durdurma tekrarlayıcı yeri)", "Panel butonu"),
    (r"^gosterge_kirisi", "AL6061_T6_BORU", "Ø20×1,5 6061-T6 boru, uçlar kelepçe soketine 2× M5", "Gösterge kirişi"),
    (r"^gosterge_(kelepcesi|braketi)", "AL6061_T651_LEVHA", "İki parçalı cıvatalı dikme kelepçesi (talaşlı) / 3 mm lazer braket; ŞASEYE KAYNAK YOK", "Gösterge bağlantısı"),
    (r"^kemer_kulagi", "AL6061_T651_LEVHA", "6 mm lazer, üstü R20, Ø11 delik + 3 mm takviye levhasıyla taban borusuna TIG (A2, 12 Ara), 7/16\"-20 UNF kemer cıvatası", "Kemer bağlantı kulağı"),
    (r"^kemer_", "KATALOG", "5 noktalı yarış kemeri, FIA 8853-2016, 2\" kayışlar, döner kilitli toka (Madde 29)", "5 noktalı kemer"),
    (r"^civata_M10", "KATALOG", "ISO 4017 M10 10.9 çinko lamel + ISO 10511 nyloc; iç mafsallarda 2× ara burç (S355, Zn)", "Cıvata takımı"),
    (r"^coilover", "KATALOG", "DNM Burner RCP2S 190×51 (16 Ara onaylı) + ürünle gelen 550 lb/in çelik yay, dört köşe (19 Ara kaptan kararı; ön 2,13 / arka 2,04 Hz (coilover A))", "Coilover"),
    (r"^porya", "AL7075_T651_BLOK", "5 eksen CNC (CNC paketi)", "Porya (dingil)"),
    (r"^gobek_flansi", "42CRMO4_QT", "Torna + freze (CNC paketi)", "Göbek flanşı (dönen)"),
    (r"^disk_tasiyici_on", "42CRMO4_QT", "Torna + kama kanalı (19 Ara Rev D: çelik, DIN 6885 B 10×8×22)", "Disk taşıyıcı ön"),
    (r"^disk_tasiyici", "AL7075_T651_BLOK", "Torna", "Disk taşıyıcı"),
    (r"^fren_diski", "X30CR13_DISK", "Hazır Ø160 disk / lazer + taşlama", "Fren diski"),
    (r"^kaliper", "KATALOG", "Hazır kaliper (seçim açık)", "Kaliper"),
    (r"^kollu_merkez", "AL7075_T651_BLOK", "3/4 eksen CNC (CNC paketi)", "Kollu merkez (spider)"),
    (r"^jant", "KATALOG", "16×2,15 Al jant (6061-T6 ekstrüzyon)", "Jant"),
    (r"^lastik", "KATALOG", "Michelin 95/80 R16 (Shell Eco-marathon)", "Lastik"),
    (r"^kremayer_braketi", "AL6061_T651_LEVHA", "Kelepçe halkası (torna) + 6 mm ayak, D10a taban borusuna TIG kaynak; halka 2× M6 ile sıkılır", "Kremayer ayağı"),
    (r"^kremayer_pinyon", "KATALOG", "Kremayerle birlikte (pinyon girişi kolon ekseninde)", "Pinyon gövdesi"),
    (r"^direksiyon_cabuk_sokme", "KATALOG", "Çabuk sökmeli simit göbeği (Madde: sürücü çıkışı), 6×M5 simit flanşı", "Simit göbeği"),
    (r"^rulman_", "KATALOG", "DAC35720033 çift sıra eğik bilyeli teker rulmanı, 100Cr6", "Teker rulmanı"),
    (r"^civata_M6_jant", "KATALOG", "5× ISO 4762 M6×20 10.9 + Loctite 243 (kollu merkez–jant)", "Jant vidaları"),
    (r"^direksiyon_kardan", "KATALOG", "DIN 808 tek kardan mafsal Ø24, delik 16, iğne yataklı", "Direksiyon kardanı"),
    (r"^direksiyon_kolon_yatagi", "AL6061_T651_LEVHA", "Yatak gövdesi (torna, Ø20 kolon, DU burç) + 6 mm askı, B014'e TIG kaynak", "Kolon yatağı"),
    (r"^kremayer", "KATALOG", "Kremayer (ürün seçimi açık)", "Kremayer"),
    (r"^motor_diferansiyel", "KATALOG", "48 V 1000 W diferansiyelli motor (satıcıdan)", "Motor + diferansiyel"),
    (r"^P1_", "AL6061_T651_LEVHA", "6 mm lazer / su jeti (DXF)", "Motor asma plakası"),
    (r"^P2_", "AL6061_T651_LEVHA", "5 mm lazer + şaseye TIG kaynak", "Asma plaka kulağı"),
    (r"^P3_", "AL6061_T651_LEVHA", "3 mm bant + 5 mm askı, kaynaklı", "Motor kelepçesi"),
    (r"^P[4678]_", "42CRMO4_QT", "Torna + kama (broş/azdırma)", "Aks mili parçası"),
    (r"^P5_", "KATALOG", "DIN 808 tipi iğne yataklı kardan, delik 20", "Kardan mafsal"),
    (r"^P9_", "KATALOG", "DIN 935 M20×1,5 taçlı somun 8, kopilya", "Taçlı somun"),
    (r"^P13_", "KATALOG", "ISO 8734 Ø6×14 sertleştirilmiş pim", "Fren torku pimi"),
    (r"^KM6_", "KATALOG", "SKF KM 6 (M30×1,5) + MB 6 tırnaklı pul", "Ön göbek kilit somunu"),
    (r"^P10_", "NEOPREN", "Hazır körük", "Kardan körüğü"),
    (r"^P11_", "AL5754_H22_SAC", "1 mm sac abkant", "Mil muhafazası"),
    (r"^kapi_alt", "GFRP", "Kalıpta el yatırması 2 mm + iç kiriş", "Kapı paneli"),
    (r"^kapi_cam", "PC_LEVHA", "3 mm ısıl şekillendirme", "Kapı camı"),
    (r"^(mentese_kulagi|kilit_karsiligi)", "AL6061_T651_LEVHA", "5 mm lazer + kaynak", "Kapı menteşe / kilit"),
    (r"^koltuk_kabuk", "GFRP", "Sürücü kalıbından el yatırması 3 mm, alev yalıtımlı kumaş kaplı", "Koltuk kabuğu"),
    (r"^koltuk_kopuk", "EPP_KOPUK", "Kalıplanmış / kesilmiş", "Koltuk köpüğü"),
    (r"^koltuk_(on_ayak|arka_dikme|yan_plaka)", "AL6061_T651_LEVHA", "4 mm 6061 yan plaka (lazer) + Ø20×2 arka dikme, rayaya cıvatalı", "Koltuk bağlantısı"),
    (r"^direksiyon_simidi", "KATALOG", "Ø320 simit (çabuk sökmeli göbek)", "Direksiyon simidi"),
    (r"^direksiyon_kolonu", "E355_N_BORU", "Ø20×2 boru + tek kardan + yatak", "Direksiyon kolonu"),
    (r"^fren_pedal", "AL6061_T651_LEVHA", "6 mm lazer + kaynak; ana silindir katalog", "Pedal kutusu"),
    (r"^bolme_saci", "AL5754_H22_SAC", "1 mm sac + seramik yünü yangın bariyeri (Madde 27)", "Bölme sacı"),
    (r"^taban_saci", "AL5754_H22_SAC", "1 mm sac, perçinli", "Taban sacı"),
    (r"^aku_celik_tepsi", "S235JR_SAC", "1,5 mm kesintisiz çelik tepsi, kenarlı (57d-vi); borulara yalıtımlı cıvata", "Akü tepsisi"),
    (r"^aku_kutu_saydam", "PC_LEVHA", "3 mm saydam PC kutu (57j), yalnız (+)/(−) rakoru (57a-i)", "Akü kutusu"),
    (r"^aku_hucreler", "KATALOG", "45× HDA Power 32700 6000 mAh LiFePO₄, 15s3p (48 V, 864 Wh)", "Akü hücreleri"),
    (r"^aku_hucre_tutucu", "KATALOG", "ABS hücre tutucu + 0,15 mm saf nikel şerit (punta)", "Hücre tutucu / nikel"),
    (r"^aku_BMS", "KATALOG", "15s LiFePO₄ BMS, metal kasa (aşırı/eksik gerilim, aşırı akım → otomatik ayırma)", "BMS"),
    (r"^(fren_pedali|gaz_pedali|park_freni|pedal_kutusu|fren_motorlu_mc_braketi|fren_mekik_valf_braketi|fren_oransal_valf_braketi)", "AL6061_T651_LEVHA", "Lazer kesim + kaynak / talaşlı", "Pedal kutusu / braket"),
    (r"^fren_itme_cubugu", "E355_N_BORU", "Ø8 çelik çubuk, M8 uç, ayarlı (rijit, 51b)", "Fren itme çubuğu"),
    (r"^fren_ana_silindir", "KATALOG", "Wilwood 260-14957 tandem 7/8\" (14 Ara onay, sipariş yok)", "Ana silindir"),
    (r"^fren_oransal_valf", "KATALOG", "Wilwood 260-8419 ayarlı oransal valf (arka devre, 14 Ara)", "Oransal valf"),
    (r"^fren_motor", "KATALOG", "12 V DC dişli motor + bilyalı vidalı mil (seçim açık)", "Motorlu MC sürücüsü"),
    (r"^fren_mekik_valf_blogu", "KATALOG", "2× fren sınıfı mekik valf (DOT 4, ≥100 bar)", "Mekik valf bloğu"),
    (r"^(fren_pedal_pot|gaz_pedal_pot)", "KATALOG", "Döner potansiyometre / Hall açı sensörü", "Pedal sensörü"),
    (r"^aku", "S235JR_SAC", "Akü katalog; tepsi 1,5 mm çelik", "Akü + tepsi"),
]
ELEKTRIK = r"^(P12_|kablolar|fren_hatlari|semg4|BMS|joulemetre|ADC_|isik_korna|surucu_)"   # mekanik STEP'te yer almaz

def ata(etiket):
    for desen, anahtar, imalat, ad in KURAL:
        if re.match(desen, etiket or ""):
            return dict(anahtar=anahtar, imalat=imalat, parca_adi=ad, **M[anahtar])
    return None

GORUNUM = {   # (renk, opaklık, pürüzlülük): gerçek yüzeye yakın
    "AL6061_T6_BORU": ("#c9ced6", 1.0, 0.45), "AL6061_T651_LEVHA": ("#b8bec7", 1.0, 0.5), "AL7075_T651_BLOK": ("#2b2f36", 1.0, 0.35),
    "42CRMO4_QT": ("#3d4148", 1.0, 0.4), "E355_N_BORU": ("#2a2d32", 1.0, 0.55), "S355J2_LEVHA": ("#2a2d32", 1.0, 0.55),
    "S235JR_SAC": ("#4b5563", 1.0, 0.6), "AL5754_H22_SAC": ("#d4d8de", 1.0, 0.5), "X30CR13_DISK": ("#9aa1a8", 1.0, 0.25),
    "GFRP": ("#7f1d1d", 1.0, 0.5), "EPP_KOPUK": ("#374151", 1.0, 0.9), "PC_LEVHA": ("#a9cfff", 0.35, 0.1), "NEOPREN": ("#111111", 1.0, 0.9)}

OZEL_GORUNUM = {   # etiket öneki → görünüm (malzeme aynı, yüzey kaplaması farklı)
    "koltuk_kabuk": ("#18181b", 1.0, 0.9), "koltuk_kopuk": ("#26262b", 1.0, 0.95)}   # kumaş kaplı koltuk

def cad_malzemesi(anahtar, gorunum=None):
    """build123d malzemesi (STEP'e ad ve yoğunluk taşır, görünümü gerçeğe yakın). Katalog parçalarda None."""
    m = M[anahtar]
    if not m["rho"]:
        return None
    from bd_materials import metals
    from bd_materials.finished import FinishedMaterial
    import build123d as bd
    try:
        base = metals.custom_metal(m["ad"], m["rho"])
        renk, opak, puruz = gorunum or GORUNUM.get(anahtar, ("#9ca3af", 1.0, 0.5))
        return FinishedMaterial(base.material, color=bd.Color(renk), opacity=opak, roughness=puruz)
    except Exception:
        return None
