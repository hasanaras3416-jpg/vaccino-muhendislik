"""Vaccino Teknik Rapor — Cilt 2: Elektrik ve Elektronik (VCN-RPT-002). Çalıştır: python3 araclar/rapor_cilt2.py"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from rapor_ortak import *
import numpy as np

META = dict(baslik="Teknik Rapor · Cilt 2 · Elektrik ve Elektronik", alt="Enerji depolama, güç dağıtımı, motor sürücü, kontrol kartları, HMI, otonom sistem, kablo demeti ve doğrulama",
            no="VCN-RPT-002", rev="A", tarih="3 Aralık 2026")
ONAY = [["Hazırlayan", "Vaccino Elektrik/Elektronik Ekibi", "03.12.2026", ""], ["Kontrol", "Vaccino Mekanik Ekibi", "", ""], ["Onay", "Hasan Aras Aslan · Takım Kaptanı", "", ""]]
REV = [["A", "03.12.2026", "İlk yayın: 15s3p LFP, SEM-G4 rev 0.2, mimari v1, 7\" Nextion, kablo demeti ön tasarımı"]]
DAG = [["Takım içi (elektronik, yazılım, mekanik)", "Tasarım, devreye alma, test"], ["Shell Eco-marathon teknik muayene", "Madde 37, 56, 57, 66; Bölüm IV uyum kanıtı"],
       ["PCB üreticisi", "SEM-G4 üretim dosyaları (ayrı paket)"], ["İdare / sponsorlar", "Durum ve bütçe"]]
EL = ROOT / "elektrik"; EF = J("out/elektrik_fren_hesap.json"); SEM = ROOT / "rapor/elektronik"

# --------------------------------------------------------------- hücre ve paket
HUCRE = dict(ad="32700 LiFePO₄ 6000 mAh (HDA)", Vnom=3.2, Vmax=3.65, Vmin=2.5, C=6.0, R_mohm=10.0, kg=0.140, I_surekli=18.0)
S_, P_ = 15, 3
PAKET = dict(Vnom=S_ * HUCRE["Vnom"], Vmax=S_ * HUCRE["Vmax"], Vmin=S_ * HUCRE["Vmin"], Ah=P_ * HUCRE["C"], Wh=S_ * P_ * HUCRE["Vnom"] * HUCRE["C"],
             R=S_ * HUCRE["R_mohm"] / P_ / 1000 + 0.012, I_surekli=P_ * HUCRE["I_surekli"], hucre_kg=S_ * P_ * HUCRE["kg"])

from elektrik_demet import KONUM, DEMET, boy

GUC = [  # (tüketici, gerilim, sürekli W, tepe W, mod, not)
    ("Jetson AGX Orin 64 GB", "12 V", 30, 60, "ADC", "Güç modu 30 W önerilir (15/30/50/MAXN)"),
    ("Hesai JT128 LiDAR", "12 V", 10, 15, "ADC", "TAHMİN, datasheet teyidi"),
    ("ZED 2i", "5 V (USB)", 2, 2.5, "ADC", "USB üzerinden Jetson'dan"),
    ("Nextion 7\"", "5 V", 2, 2.5, "Her iki", "Arka ışık parlaklığıyla değişir"),
    ("STM32F103 kartları (3)", "12→3,3 V", 1.5, 2, "Her iki", "Kart başı ≈ 0,5 W"),
    ("Step sürücü + kavrama", "12 V", 8, 25, "ADC", "Tutma akımı azaltılmış"),
    ("Fren motoru MC2", "12 V", 1, 90, "ADC", "Yalnız fren anında"),
    ("SEM-G4 lojik", "48 V", 1.5, 2, "Her iki", "SEM-G4 belgesi"),
    ("BMS + joulemetre + K1 bobini", "48 V", 2.5, 3, "Her iki", "Bobin joulemetre dışı olabilir (56c-i)"),
    ("Turuncu lamba", "12 V", 0, 6, "ADC", "Yalnız otonom durumda"),
]

def hikaye():
    h = [NextPageTemplate("normal")] + kapak_icerik(META, ONAY, REV, DAG) + [PageBreak()]
    h += [P("İçindekiler", "h1")] + icindekiler()[1:] + [PageBreak()]
    for b in (b_giris, b_mimari, b_kural, b_enerji, b_guc, b_semg4, b_kontrol, b_fren_dir, b_hmi, b_otonom, b_demet, b_test, b_risk, b_acik): h += b()
    return h

def b_giris():
    return [H1("1. Giriş"), H2("1.1 Amaç ve kapsam"),
            P("Bu cilt Vaccino'nun elektrik ve elektronik sistemlerini tanımlar: enerji depolama, güç dağıtımı ve acil durdurma, takımın kendi "
              "motor sürücüsü SEM-G4, üç STM32F103 kontrol kartı, motorlu fren ve direksiyon aktüatörleri, sürücü göstergesi, otonom sürüş "
              "bilgisayarı ve sensörleri, kablo demeti, test ve devreye alma. Mekanik bölümler Cilt 1'dedir (VCN-RPT-001)."),
            H2("1.2 Referanslar"),
            tablo([["Kod", "Belge"], ["[R1]", "Shell Eco-marathon 2027 Bölüm I: Madde 24, 31, 32, 37, 56, 57, 66"], ["[R2]", "Shell Eco-marathon 2027 Bölüm IV: Madde 402, 410–413"],
                   ["[R3]", "SEM-G4 rev 0.2: Yönetici Özeti, Tasarım Planı, Test Raporu, Yazılım, Mekanik Veriler (takım belgeleri)"],
                   ["[R4]", "Vaccino Cilt 1 Mekanik (VCN-RPT-001)"], ["[R5]", "32700 LFP 6000 mAh tedarikçi verileri (HDA markalı datasheet bekleniyor)"]], [18, 160]),
            NOT("<b>Durum.</b> Mimari, kural uyumu ve hesaplar tamamlandı. SEM-G4 üretime hazır, simülasyonda 41/41 kontrol geçti, fiziksel kart "
                "üretilmedi. Hücre datasheet'i, DC-DC, LiDAR güç değeri ve step motor ürün seçimleri 'TAHMİN' olarak işaretlidir ve tedarikte teyit edilecektir."),
            PageBreak()]

def b_mimari():
    return [H1("2. Sistem mimarisi"),
            resim(EL / "mimari_v1.png", 160, "Şekil 2.1 · Güç ve kontrol mimarisi (v1)", 220),
            P("Enerji akışı: akü → paket içi BMS → ana sigorta F1 → acil durdurma kontaktörü K1 → joulemetre → (a) SEM-G4 ve motor, (b) 48→12 V "
              "DC-DC ve bütün yardımcı sistemler. K1 açıldığında tahrik bataryası araç elektrik sisteminin tamamından ayrılır (Madde 37e); "
              "yalnız korna aküden doğrudan beslenebilir (Madde 31d, 56c-iii)."),
            P("Kontrol: araç kartı (STM32F103 #1) sürücü girdilerini (pedal, dead-man, 412f düzenekleri) ve otonom bilgisayarın komutlarını "
              "birleştirir; SEM-G4'e UART ile tork komutu, fren ve direksiyon kartlarına CAN ile hedef verir. Sürücü pedalı her zaman önceliklidir."), PageBreak()]

def b_kural():
    R = [["Madde", "Gereksinim", "Tasarım cevabı", "Durum"],
         ["37a/b", "Acil durdurma enerjiyi ve tahriki keser, fail-safe", "NC seri bobin zinciri; tel kopunca K1 açılır", "Uygun"],
         ["37e", "Tahrik bataryası fiziksel ayrılır, sigortadan sonra; mantık yok; röle NO", "K1 normalde açık kontaktör, bobin yalnız anahtar zinciriyle", "Uygun"],
         ["37g/h", "İç ve dış acil durdurma; dış: arkada, kilitlenen kırmızı düğme", "Panelde iç düğme; arka gövdede kilitlenen kırmızı düğme", "Kabuk tasarımıyla kesinleşir"],
         ["37i", "Dead-man (Mileage); ADC'de muaf (402b-iii)", "Araç kartı girişi; SEM-G4 enable'ı koşullar", "Uygun"],
         ["56a–d", "Bütün enerji joulemetreden; görülebilir ve erişilebilir", "K1 sonrası tek joulemetre; motor bölmesinde", "Uygun"],
         ["57a", "≤ 60 V, tek paket, tek (+)/(−), BMS içerde, ≤ 1000 Wh", f"{f(PAKET['Vmax'], 2)} V maks, {f(PAKET['Wh'], 0)} Wh, BMS paket içinde", "Uygun; BMS kablo çıkışı sorulacak"],
         ["57b-ii", "Aksesuar bataryası yok", "Yardımcı sistemler DC-DC ile ana paketten", "Uygun"],
         ["57d-vi", "Batarya çelik tepsi", "1 mm çelik tepsi", "Uygun"], ["57e", "Sigorta + kutbuna ≤ 300 mm", "F1 kontaktör kutusunda, ≈ 275 mm", "Uygun"],
         ["57j", "Saydam muhafaza", "3 mm saydam PC kutu", "Uygun"], ["66a", "Yarışa özel motor sürücü (ADC'de muaf, 402b-vi)", "SEM-G4 takım tasarımı", "Uygun"],
         ["411", "ICS enerjisini araçtan alır, sağlam sabitlenir", "Jetson 12 V DC-DC'den; braketli", "Uygun"],
         ["412c", "Sürücü fren/gaz verince otonom durum biter", "Pedal pot + basınç sensörü → araç kartı → HOST kesilir", "Uygun"],
         ["412d", "Turuncu lamba, yalnız ICS kontrolünde", "Jetson GPIO + MOSFET; elle anahtar yok", "Ürün seçilecek"],
         ["412e", "ICS otonom durumu NO röleyle verir", "Jetson'a bağlı röle kartı", "Uygun"], ["412f", "İki el için iki bağımsız düzenek, direksiyonda değil", "Koltuk yanlarında iki buton/tutamak", "Konum kabukla kesinleşir"]]
    return [H1("3. Kural uyum matrisi"), tablo(R, [16, 56, 66, 40]), PageBreak()]

def b_enerji():
    def egri(fig):
        ax = fig.add_subplot(121); soc = np.linspace(0, 1, 60)
        v = 2.9 + 0.35 * soc ** 0.15 + 0.06 * np.clip((soc - 0.92) / 0.08, 0, 1) ** 2 * 5 - 0.25 * np.clip((0.08 - soc) / 0.08, 0, 1) ** 2
        ax.plot(soc * 100, v * S_, color=LACI); ax.set_xlabel("Şarj durumu (%)"); ax.set_ylabel("Paket gerilimi (V)"); ax.set_title("Tipik LFP deşarj eğrisi (temsili)", fontsize=8.5)
        ax2 = fig.add_subplot(122); I = np.linspace(0, 40, 50)
        ax2.plot(I, I ** 2 * PAKET["R"], color=ALTIN); ax2.set_xlabel("Paket akımı (A)"); ax2.set_ylabel("İç kayıp (W)"); ax2.set_title("Paket iç direnç kaybı", fontsize=8.5)
    return [H1("4. Enerji depolama"), H2("4.1 Hücre"),
            tablo([["Özellik", "Değer", "Kaynak"], ["Hücre", HUCRE["ad"], "Takım"], ["Nominal / maks / kesme gerilimi", f"{HUCRE['Vnom']} / {HUCRE['Vmax']} / {HUCRE['Vmin']} V", "LFP tipik"],
                   ["Kapasite", f"{HUCRE['C']} Ah", "Takım"], ["AC iç direnç", f"≤ {HUCRE['R_mohm']:.0f} mΩ", "TAHMİN (benzer 32700 verileri)"], ["Kütle", f"≈ {HUCRE['kg'] * 1000:.0f} g", "TAHMİN"],
                   ["Sürekli deşarj", f"≈ 3C ({HUCRE['I_surekli']:.0f} A)", "TAHMİN"], ["Şarj", "CC-CV, 3,65 V, ≤ 1C, 0–45 °C", "LFP tipik"]], [62, 60, 56]),
            NOT("HDA markalı datasheet bulunamadı. Değerler aynı boyuttaki 32700 6000 mAh LFP hücrelerin yayımlanmış verilerine dayanır ve tedarikçiden "
                "datasheet alınınca güncellenmelidir. İlk partiden en az 5 hücrede kapasite ve iç direnç ölçümü (T-E1) yapılacaktır."),
            H2("4.2 Paket (15s3p)"),
            tablo([["Büyüklük", "Değer"], ["Dizilim", "15 seri × 3 paralel = 45 hücre"], ["Gerilim nominal / maks / min", f"{f(PAKET['Vnom'], 1)} / {f(PAKET['Vmax'], 2)} / {f(PAKET['Vmin'], 1)} V"],
                   ["Kapasite / enerji", f"{f(PAKET['Ah'], 0)} Ah / {f(PAKET['Wh'], 0)} Wh (≤ 1000 Wh)"], ["İç direnç (hücre + bağlantı)", f"≈ {f(PAKET['R'] * 1000, 0)} mΩ"],
                   ["Sürekli akım", f"≈ {f(PAKET['I_surekli'], 0)} A (SEM-G4 tepe 40 A'in üstünde)"], ["Hücre kütlesi / paket (tepsi dahil)", f"{f(PAKET['hucre_kg'], 1)} kg / ≈ 9,8 kg"],
                   ["Yerleşim", "x 2575–2795, y 15–105, z ±158 (arka bölme, motorun arkası)"], ["Bağlantı", "Nikel şerit, punta kaynak; hücre tutucular"], ["BMS", "15s LFP, metal muhafaza, paket içinde (57a)"]], [70, 108]),
            yan_yana([EL / "gorsel/aku_paketi.png"], 140, "Şekil 4.1 · Akü paketi yerleşimi (CAD)", 80),
            sekil("aku", egri, 170, 56, "Şekil 4.2 · Paket gerilimi (temsili) ve iç direnç kaybı"),
            P(f"Yarış akımında (≈ 6 A) iç kayıp {f(36 * PAKET['R'], 1)} W, tepe akımda (40 A) {f(1600 * PAKET['R'], 0)} W'tır. Uygun sürüşte paket ısıl olarak zorlanmaz; "
              "BMS sıcaklık sensörleri yine de en sıcak hücre bölgesine (orta sıra) konacaktır."), PageBreak()]

def b_guc():
    top_s = sum(g[2] for g in GUC); top_m = sum(g[2] for g in GUC if g[4] != "ADC")
    rows = [["Tüketici", "Gerilim", "Sürekli (W)", "Tepe (W)", "Mod", "Not"]] + [[g[0], g[1], f(g[2], 1), f(g[3], 0), g[4], g[5]] for g in GUC]
    rows.append(["<b>Toplam (ADC)</b>", "", f"<b>{f(top_s, 1)}</b>", f(sum(g[3] for g in GUC), 0), "", "DC-DC verimi %92 ile girişte ≈ " + f(top_s / 0.92, 0) + " W"])
    rows.append(["<b>Toplam (Mileage)</b>", "", f"<b>{f(top_m, 1)}</b>", "", "", "Otonom donanım kapalı"])
    v = 25.0
    return [H1("5. Güç dağıtımı ve acil durdurma"), H2("5.1 Güç bütçesi"), tablo(rows, [44, 20, 18, 16, 16, 64], vurgu=(len(rows) - 2, len(rows) - 1)),
            P(f"25 km/sa'te yardımcı tüketim ADC modunda {f(top_s / 0.92 / v, 2)} Wh/km, Mileage modunda {f(top_m / 0.92 / v, 2)} Wh/km eder. SEM-G4 simülasyonunda "
              "tahrik tüketimi 7,15 Wh/km'dir; yani ADC'de otonom donanım toplam enerjinin önemli bir payıdır ve Mileage denemelerinde bu donanımın "
              "fiziksel olarak ayrılması (ayrı sigorta/anahtar) önerilir."),
            H2("5.2 Sigorta tablosu"),
            tablo([["Kod", "Devre", "Değer", "Tip", "Not"], ["F1", "Ana 48 V", "40 A", "DC ≥ 80 V, ANL/MEGA", "+ kutbuna ≤ 300 mm (57e)"], ["F2", "DC-DC girişi", "5 A", "DC 80 V, bıçak", ""],
                   ["F3", "Jetson", "7,5 A", "12 V bıçak", ""], ["F4", "LiDAR", "3 A", "12 V bıçak", ""], ["F5", "Fren motoru", "10 A", "12 V bıçak", ""], ["F6", "Step sürücü", "5 A", "12 V bıçak", ""],
                   ["F7", "Araç kartı + Nextion", "2 A", "12 V bıçak", ""], ["F8", "K1 bobin zinciri", "1 A", "DC 80 V", "Bobin akımına göre"], ["F9", "Korna", "3 A", "", "Doğrudan aküden"]], [12, 40, 16, 50, 60]),
            H2("5.3 Acil durdurma zinciri"),
            B(["K1 normalde açık bir DC kontaktördür; bobini seri bağlı normalde kapalı (NC) kontaklardan geçer: ana anahtar, iç acil durdurma (panel), dış acil durdurma (arka, kilitlenen kırmızı), BMS izin kontağı.",
               "Zincirde mantık devresi yoktur (37e). Herhangi bir kontak açılır ya da tel koparsa bobin enerjisiz kalır ve K1 açılır (37b fail-safe).",
               "SEM-G4'ün ESTOP_IN girişi ek katmandır: aynı zincirin ayrı bir kontağından beslenir, kablo koparsa 6 kapı sinyali donanımla düşer.",
               "K1 açılınca DC-DC ve dolayısıyla fren motoru, direksiyon step motoru ve bilgisayar da enerjisiz kalır. Duruşu sürücü pedalla yapar; pedal hattı mekaniktir (Cilt 1, Bölüm 7)."]),
            PageBreak()]

def b_semg4():
    return [H1("6. Motor sürücü SEM-G4"),
            P("SEM-G4, takımın tasarladığı 48 V / 1 kW üç fazlı sürücüdür (rev 0.2). Hall destekli alan yönelimli kontrol (FOC) ile çalışır ve her sürüşün "
              "akım, sıcaklık, hız ve enerji verisini kaydeder."),
            yan_yana([SEM / "pcb_on_yuz.png", SEM / "pcb_arka_yuz.png"], 170, "Şekil 6.1 · SEM-G4 rev 0.2 kart üst ve alt yüz (KiCad)", 70),
            tablo([["Özellik", "Değer"], ["MCU", "STM32G474RET6 (3 dahili OPAMP akım ölçümü, komparatör + DAC ile donanım aşırı akım kesmesi)"],
                   ["Güç katı", "6× BSC035N10NS5 (100 V, 3,5 mΩ), 3× LM5109B yarım köprü sürücü, 3× 1 mΩ Kelvin şönt"],
                   ["Besleme", "LM5164 48→12 V, AP63205 12→5 V, TLV75733 5→3,3 V; TVS SMCJ58A"], ["Kontrol", "Hall destekli FOC, 20 kHz merkez hizalı PWM, 300 ns ölü zaman"],
                   ["Haberleşme", "UART 230400 (COBS + CRC16), CAN (TJA1051), I2C; yükleme SWD"],
                   ["Koruma", "Faz akımı 40 A (ilk denemede 25 A), donanım kesme ~60 A; aşırı gerilim 58 V; düşük gerilim 32 V; MOSFET 105 °C; haberleşme bekçisi 200 ms"],
                   ["Kart / kutu", "140 × 100 mm, 4 katman; kutu 150 × 110 × 40 mm, bölme sacının arkasında; ≈ 300 g"],
                   ["Kayıp", "Nominal ~6 A'de ≈ 1,5 W (soğutucu gerekmez)"]], [36, 142]),
            H2("6.1 Batarya uyumu"),
            P(f"SEM-G4 belgeleri 13S Li-ion (39–54,6 V) için yazılmıştır. Vaccino paketi 15s LFP'dir: {f(PAKET['Vmin'], 1)}–{f(PAKET['Vmax'], 2)} V. Tam dolu paket "
              "aşırı gerilim eşiğinin (58 V) ve TVS çalışma geriliminin (58 V) altında, boş paket düşük gerilim eşiğinin (32 V) üstündedir; ayar değişikliği "
              "gerekmez. Rejeneratif frenlemede paket tam doluyken gerilim 58 V'a yaklaşabilir; bu nedenle %95 SoC üstünde rejenerasyon firmware'de kapatılmalıdır."),
            H2("6.2 Doğrulama durumu (simülasyon)"),
            tablo([["Test", "Araç", "Sonuç"], ["Netlist doğrulama", "verify.py", "Geçti (228 bileşen)"], ["DRC", "KiCad 7", "0 ihlal"], ["SPICE", "ngspice 42", "20/22 (2'si bu motora gereksiz 30 A rms yükte)"],
                   ["Protokol / birim", "C testleri", "612/612, 23/23"], ["Sanal sürüş", "16 senaryo", "41/41; pulse-and-glide 7,15 Wh/km, MOSFET ≤ 34 °C"]], [44, 40, 94]),
            NOT("Kart fiziksel olarak üretilmedi. İlk 5 prototip siparişi ve akım sınırlı tezgâh testi (T-D1…T-D4) sonrası bu bölüm ölçülmüş değerlerle güncellenecektir."),
            PageBreak()]

def b_kontrol():
    io = [["Kart", "Girişler", "Çıkışlar", "Haberleşme"],
          ["#1 Araç (gaz)", "Gaz pedal pot (ADC), dead-man, 412f iki el düzeneği, sayfa/mod butonları, kontak", "SEM-G4 ESTOP_IN izin, korna rölesi", "UART-SEM-G4, UART-Nextion, CAN (omurga)"],
          ["#2 Fren", "Fren pedal pot, 2 basınç sensörü (0–100 bar, 0,5–4,5 V), motor akımı, sınır anahtarı", "H-köprü PWM (MC2 motoru), stop lambası", "CAN"],
          ["#3 Direksiyon", "Kolon enkoderi, kremayer konum (yedek pot)", "STEP/DIR/EN, kavrama rölesi", "CAN"]]
    can = [["ID", "Mesaj", "Yön", "Hız", "İçerik"], ["0x100", "HOST_CMD", "Jetson → #1", "20 Hz", "gaz ‰, fren hedefi (bar), direksiyon açısı, enable"],
           ["0x101", "HOST_MODE", "Jetson → #1", "olay", "0 manuel / 1 otonom"], ["0x110", "VC_STATUS", "#1 → Jetson", "20 Hz", "mod, hatalar, müdahale, pedal, fren"],
           ["0x120", "FREN_HEDEF", "#1 → #2", "50 Hz", "basınç hedefi, izin"], ["0x121", "FREN_DURUM", "#2 → hepsi", "50 Hz", "basınç ön/arka, motor akımı, hata"],
           ["0x130", "DIR_HEDEF", "#1 → #3", "50 Hz", "açı hedefi, kavrama"], ["0x131", "DIR_DURUM", "#3 → hepsi", "50 Hz", "açı, kavrama, hata"],
           ["0x140", "SEM_TLM", "#1 → hepsi", "10 Hz", "SEM-G4 TLM_FAST özeti (Vbus, I, rpm, durum)"], ["0x180", "BMS", "BMS → #1", "1 Hz", "SoC, hücre min/maks, sıcaklık (BMS CAN'i varsa)"]]
    return [H1("7. Kontrol kartları ve haberleşme"), P("Üç STM32F103CBT6 kartı görevlerine göre ayrılmıştır; her biri CAN omurgasına bağlıdır. Omurga 500 kbit/s, iki uçta 120 Ω sonlandırma (Jetson ve direksiyon kartı)."),
            tablo(io, [24, 70, 48, 36]), H2("7.1 CAN mesaj sözlüğü (taslak)"), tablo(can, [14, 26, 26, 14, 98]),
            H2("7.2 SEM-G4 UART protokolü"),
            tablo([["Kod", "Mesaj", "Yön", "Hız", "İçerik"], ["0x01", "DRIVE", "#1 → SEM-G4", "50 Hz", "mod (kapalı/tork/hız/duty), bayraklar (ENABLE, REGEN, REVERSE), hedef"],
                   ["0x02", "SET_PARAM", "#1 → SEM-G4", "olay", "akım sınırları, rampa, maks. devir, PI, hall öğrenme"], ["0x81", "TLM_FAST", "SEM-G4 → #1", "her DRIVE'a", "durum, hatalar, Vbus, I_bat, Iq, Iq_ref, rpm, duty"],
                   ["0x82", "TLM_SLOW", "SEM-G4 → #1", "5 Hz", "T_MOSFET, T_motor, enerji (mWh), şarj (mAh), süre, sürüm"]], [12, 22, 26, 18, 100]),
            H2("7.3 Güvenlik mantığı"),
            B(["Kontak açılırken gaz basılıysa enable reddedilir (kaçak çalışma önleme).", "UART 200 ms kesilirse köprü kapanır; bağlantı dönse bile pedal bırakılana kadar yeniden başlamaz.",
               "Fren pedalı (pot veya basınç > eşik) gazı sıfırlar ve otonom durumu bitirir (412c).", "412f düzeneklerinden biri bırakılırsa otonom durum derhâl biter; ICS komutları yok sayılır.",
               "Pedal kablosu koparsa (ADC değeri bant dışı) hata, sıfır gaz."]), PageBreak()]

def b_fren_dir():
    fr = EF["fren"]
    return [H1("8. Fren ve direksiyon aktüatörleri"), H2("8.1 Motorlu ikinci ana merkez (MC2)"),
            P(f"Otonom modda fren kartı, hedef basınca göre H-köprüyle bir DC motoru sürer; motor vidalı mille MC2'yi iter. 0,8 g için ön {f(fr['hat_basinci_on_bar'])} bar gerekir; "
              f"bu, pedal eşdeğeri {fr['otonom_aktuator_pedal_kuvveti_08g_N']} N, 0,3 g için {fr['otonom_aktuator_pedal_kuvveti_03g_N']} N'dir. İki basınç sensörü kapalı çevrim kontrolü ve hata tespiti sağlar."),
            resim(EL / "fren_v1.png", 160, "Şekil 8.1 · Fren sistemi şeması (v1)", 110),
            H2("8.2 Direksiyon step motoru"),
            P("Step motor kolon üzerinde bir kavrama ile çalışır. Kavrama elektrikle kapanır; enerji kesilince açılır ve sürücü direksiyonu serbestçe kullanır "
              "(Madde 32d). Kolon enkoderi mutlak açıyı verir; kayıp adım tespit edilirse kavrama açılır ve otonom durum biter. Motor ve sürücü ürün seçimi açık iştir."),
            PageBreak()]

def b_hmi():
    return [H1("9. Sürücü göstergesi (7\" Nextion)"),
            P("Tek 7\" Nextion ekran (800×480) gösterge panelinde, sürücünün gözüne dik ve simidin üst açıklığından tamamen görünür (Cilt 1, Bölüm 9.3). Araç "
              "kartı ekranı ikinci UART'tan 115200 bit/s ile 10 Hz'de günceller; yalnız değişen alanlar gönderilir. Sayfa değiştirme panel butonuyladır (eldivenle dokunma gerekmez)."),
            yan_yana([EL / "nextion/nextion_1_surus.png", EL / "nextion/nextion_2_enerji.png"], 170, "Şekil 9.1 · Sürüş ve Enerji sayfaları (taslak, örnek veri)", 60),
            yan_yana([EL / "nextion/nextion_3_sistem.png", EL / "nextion/nextion_4_otonom.png"], 170, "Şekil 9.2 · Sistem ve Otonom sayfaları", 60),
            yan_yana([EL / "nextion/nextion_5_uyari.png", EL / "nextion/nextion_6_acil.png"], 170, "Şekil 9.3 · Uyarı (sarı) ve acil durdurma (kırmızı) şeritleri", 60),
            tablo([["Sayfa", "İçerik", "Kaynak"], ["Sürüş", "Hız, hedef ortalama ve fark, tur, tur süresi, Wh/km, batarya %, anlık güç", "TLM_FAST, BMS, tur sayacı"],
                   ["Enerji", "Harcanan/kalan Wh, ortalama Wh/km, paket V/A, hücre min/maks, sıcaklık", "TLM_SLOW, BMS"],
                   ["Sistem", "SEM-G4 durum, Iq, rpm, sıcaklıklar, UART, fren basıncı, kavrama, 12 V, acil stop zinciri, hata", "TLM, kartlar"],
                   ["Otonom", "Otonom durum, Jetson/LiDAR/kamera yayın hızları, organizatör kutusu", "VC_STATUS, HOST_CMD"]], [20, 108, 50]), PageBreak()]

def b_otonom():
    return [H1("10. Otonom sistem (Bölüm IV)"),
            tablo([["Bileşen", "Seçim", "Arayüz", "Not"], ["ICS", "NVIDIA Jetson AGX Orin 64 GB (alternatif RTX 5060 + i7)", "CAN (USB-CAN), GPIO", "12 V, 30 W modu"],
                   ["LiDAR", "Hesai JT128", "Ethernet", "Çatı; güç ve PPS teyidi"], ["Kamera", "ZED 2i stereo", "USB 3", "Çatı / ön cam"],
                   ["Lamba", "Turuncu, 50 m'den görünür", "ICS GPIO + MOSFET", "412d"], ["Organizatör rölesi", "NO kontak", "ICS GPIO", "412e"], ["El düzenekleri", "İki buton/tutamak", "Araç kartı", "412f"]], [26, 64, 40, 48]),
            P("Yazılım ROS 2 üzerinde çalışır; aynı araç modeli MuJoCo ve RViz paketiyle simülasyonda kullanılır (Cilt 1, Bölüm 11). Bütün otonom kararlar "
              "araç içinde verilir; uzaktan kumanda veya araç dışı hesap yoktur (411c)."), PageBreak()]

def b_demet():
    rows = [["No", "Kaynak → hedef", "İşlev", "Kesit", "Boy (m)", "Akım", "Koruma"]]
    top = 0.0
    for no, a, b, isl, kes, renk, akim, sig in DEMET:
        L = boy(a, b); top += L; rows.append([no, f"{a} → {b}", isl, kes, f(L, 2), akim, sig])
    kon = [["Bileşen", "x", "y", "z", "Durum"]] + [[k, f(v[0], 0), f(v[1], 0), f(v[2], 0), "CAD" if k in ("Akü (+)", "Akü (−)", "SEM-G4", "Motor", "Nextion", "Fren motoru MC2", "Jetson (ICS)") else "öneri"] for k, v in KONUM.items()]
    return [H1("11. Kablo demeti (ön tasarım)"),
            P("Uzunluklar bileşen konumları arasında eksen boyunca güzergâh × 1,15 + 250 mm servis payıyla hesaplandı. 48 V güç hatları sinyal hatlarından "
              "ayrı güzergâhtan, şasenin sağ alt borusu boyunca; sinyal ve CAN hatları sol taraftan gider. Faz kabloları ile hall kabloları birlikte bağlanmaz."),
            tablo(rows, [10, 60, 36, 24, 12, 22, 14]),
            P(f"Toplam kablo boyu ≈ {f(top, 1)} m (çok damarlı kablolar tek sayılmıştır). Konnektörler: güç M4/M5 pabuç, sinyal JST-PH/XH ve Deutsch DT (dış ortam)."),
            H2("11.1 Bileşen konumları"), tablo(kon, [60, 22, 22, 22, 52]),
            NOT("Konumların bir kısmı öneridir; dış kabuk ve braket tasarımıyla kesinleşecek, ardından demet çizimi (kablo bağı noktaları ve geçiş "
                "grometleriyle) yayımlanacaktır."), PageBreak()]

def b_test():
    T = [["Kod", "Test", "Yöntem", "Kabul ölçütü"], ["T-E1", "Hücre giriş kontrolü", "5 hücre: kapasite (0,2C), AC iç direnç", "≥ 5,8 Ah; ≤ 12 mΩ"],
         ["T-E2", "Paket montaj kontrolü", "Seri hücre gerilimleri, izolasyon (500 V megger)", "Sapma ≤ 20 mV; ≥ 1 MΩ"], ["T-E3", "BMS kesme eşikleri", "Ayarlı kaynakla aşırı/düşük gerilim", "Belirtilen eşikte keser"],
         ["T-P1", "Acil durdurma zinciri", "Her kontağı ayrı açma; tel çıkarma", "K1 < 100 ms açılır"], ["T-P2", "Joulemetre doğruluğu", "Referans güç kaynağı ile", "±%2"],
         ["T-D1", "SEM-G4 ilk enerji", "Akım sınırlı kaynak, 15→48 V adım", "Besleme rayları ±%3, akım < 100 mA"], ["T-D2", "Hall öğrenme ve FOC", "Teker havada, 25 A sınır", "Titreşimsiz dönüş"],
         ["T-D3", "Korumalar", "Faz kısa, aşırı sıcaklık, UART kopması", "Simülasyondaki davranış"], ["T-D4", "Verim", "Güç analizörü, 3 yük noktası", "≥ %97"],
         ["T-C1", "CAN omurga", "Bütün düğümler, %50 yük", "Hata sayacı 0"], ["T-F1", "Otonom fren", "Hedef basınç adımları", "±2 bar, < 300 ms"],
         ["T-A1", "412 işlevleri", "Lamba, röle, el düzenekleri, pedal müdahalesi", "Kurala uygun davranış"], ["T-S1", "Süzülme / enerji", "Pistte 25→15 km/sa, SEM-G4 kaydı", "Kayıt"]]
    return [H1("12. Test ve devreye alma"), tablo(T, [12, 36, 74, 56]), PageBreak()]

def b_risk():
    R = [["Arıza modu", "Etki", "Ş", "O", "T", "RPN", "Önlem"], ["Hücre aşırı ısınması", "Yangın riski", 10, 2, 4, 80, "BMS sıcaklık kesmesi, LFP kimyası, çelik tepsi"],
         ["K1 kontakt yapışması", "Acil durdurma çalışmaz", 10, 2, 5, 100, "SEM-G4 ESTOP_IN ikinci katman, periyodik test T-P1"],
         ["SEM-G4 MOSFET arızası", "Tahrik kaybı / kısa devre", 7, 3, 3, 63, "Donanım OCP, F1 sigortası"], ["CAN kesintisi", "Otonom kontrol kaybı", 8, 3, 2, 48, "Bekçi zamanlayıcı → güvenli durum, sürücü devralır"],
         ["Fren motoru takılması", "Otonom frende basınç yok", 9, 2, 4, 72, "Basınç sensörü geri beslemesi, pedal önceliği"],
         ["Rejenerasyonda aşırı gerilim", "Sürücü/BMS kesmesi", 6, 3, 3, 54, "%95 SoC üstü rejenerasyon kapalı"]]
    return [H1("13. Risk analizi (FMEA özeti)"), tablo([[str(c) for c in r] for r in R], [34, 30, 7, 7, 7, 11, 82]), PageBreak()]

def b_acik():
    return [H1("14. Açık konular"),
            tablo([["#", "Konu", "Hedef"], ["1", "HDA 32700 datasheet ve ilk parti ölçümleri", "Aralık 2026"], ["2", "BMS ürün seçimi; CAN çıkışı ve paket dışına kablo çıkışı için organizatör sorusu (57a-i)", "Aralık 2026"],
                   ["3", "DC-DC 48→12 V ürün seçimi (≥ 200 W, 36–60 V giriş)", "Ocak 2027"], ["4", "Hesai JT128 güç ve senkronizasyon (PPS/GNSS) gereksinimi", "Ocak 2027"],
                   ["5", "Step motor ve kavrama ürünleri; fren motoru ve vidalı mil", "Ocak 2027"], ["6", "SEM-G4 5 prototip siparişi ve tezgâh testi", "Ocak 2027"],
                   ["7", "Kablo demeti çizimi (kabuk ve braketlerle)", "Şubat 2027"], ["8", "Nextion Editor projesi ve araç kartı yazılımı", "Şubat 2027"]], [8, 140, 30])]

if __name__ == "__main__":
    yol = OUT / "Vaccino_Teknik_Rapor_Cilt2_Elektronik.pdf"
    yap(yol, META, hikaye()); print(yol)
