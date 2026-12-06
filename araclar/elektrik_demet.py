"""Vaccino elektrik demeti ön tasarımı: bileşen konumları (araç koordinatı, mm) ve hat listesi.
Cilt 2 raporu (araclar/rapor_cilt2.py) ve site elektrik akışı (araclar/site_hatlar.py) bu veriyi kullanır."""
import numpy as np
# --------------------------------------------------------------- yerleşim ve demet (araç koordinatı, mm)
KONUM = {"Akü (+)": (2600, 105, 140), "Akü (−)": (2600, 105, -140), "F1 / K1 kutusu": (2560, 330, 130), "Joulemetre": (2560, 330, -130),
         "SEM-G4": (2190, 185, -70), "Motor": (2440, 115, -40), "DC-DC 48→12": (2320, 300, 200), "Jetson (ICS)": (2260, 240, 120),
         "LiDAR + kamera (çatı)": (1300, 990, 0), "Araç kartı #1": (1100, 520, 160), "Nextion": (1135, 593, 0), "Fren kartı #2": (330, 120, 160),
         "Fren motoru MC2": (225, 60, 110), "Direksiyon kartı #3": (620, 260, 140), "Step motor": (560, 200, 60), "İç acil stop (panel)": (1150, 560, -150),
         "Dış acil stop (arka)": (2790, 500, 0), "Pedal pot / basınç": (600, 120, 0), "Turuncu lamba": (1300, 1050, 0), "Korna": (60, 300, 0),
         "412f el düzenekleri": (1550, 260, 0)}
def boy(a, b):
    p, q = np.array(KONUM[a]), np.array(KONUM[b]); return (np.abs(p - q).sum() * 1.15 + 250) / 1000     # Manhattan güzergâh ×1,15 + 250 mm servis payı
DEMET = [  # (no, kaynak, hedef, işlev, kesit, renk, akım, sigorta)
    ("W01", "Akü (+)", "F1 / K1 kutusu", "48 V ana hat (+)", "4 mm²", "kırmızı", "≤ 25 A (tepe 40 A)", "F1 40 A"),
    ("W02", "Akü (−)", "Joulemetre", "48 V ana dönüş (−)", "4 mm²", "siyah", "≤ 25 A", "—"),
    ("W03", "F1 / K1 kutusu", "Joulemetre", "48 V kontaktör sonrası", "4 mm²", "kırmızı", "≤ 25 A", "F1"),
    ("W04", "Joulemetre", "SEM-G4", "48 V sürücü beslemesi", "4 mm²", "kırmızı/siyah", "≤ 25 A", "F1"),
    ("W05", "SEM-G4", "Motor", "3 faz U/V/W", "3 × 4 mm²", "sarı/yeşil/mavi", "6 A nom, 20 A tepe", "—"),
    ("W06", "SEM-G4", "Motor", "Hall (5 tel) + NTC", "6 × 0,25 mm² ekranlı", "—", "< 50 mA", "—"),
    ("W07", "Joulemetre", "DC-DC 48→12", "48 V yardımcı", "1 mm²", "kırmızı/siyah", "≤ 5 A", "F2 5 A"),
    ("W08", "DC-DC 48→12", "Jetson (ICS)", "12 V bilgisayar", "1,5 mm²", "turuncu/siyah", "≤ 5 A", "F3 7,5 A"),
    ("W09", "DC-DC 48→12", "LiDAR + kamera (çatı)", "12 V LiDAR", "0,75 mm²", "turuncu/siyah", "≤ 1,5 A", "F4 3 A"),
    ("W10", "Jetson (ICS)", "LiDAR + kamera (çatı)", "Ethernet + USB 3", "Cat6 + USB3 kablo", "—", "—", "—"),
    ("W11", "DC-DC 48→12", "Fren kartı #2", "12 V fren motoru", "1,5 mm²", "turuncu/siyah", "≤ 8 A (tepe)", "F5 10 A"),
    ("W12", "Fren kartı #2", "Fren motoru MC2", "H-köprü çıkışı", "1,5 mm²", "—", "≤ 8 A", "—"),
    ("W13", "DC-DC 48→12", "Direksiyon kartı #3", "12 V step sürücü", "1 mm²", "turuncu/siyah", "≤ 3 A", "F6 5 A"),
    ("W14", "Direksiyon kartı #3", "Step motor", "Faz A/B + kavrama", "4 × 0,75 mm²", "—", "≤ 2,5 A", "—"),
    ("W15", "DC-DC 48→12", "Araç kartı #1", "12 V kontrol + Nextion", "0,75 mm²", "turuncu/siyah", "≤ 1 A", "F7 2 A"),
    ("W16", "Araç kartı #1", "SEM-G4", "UART + ESTOP_IN", "4 × 0,25 mm² ekranlı", "—", "—", "—"),
    ("W17", "Araç kartı #1", "Nextion", "UART + 5 V", "4 × 0,25 mm²", "—", "≤ 0,5 A", "—"),
    ("W18", "Jetson (ICS)", "Araç kartı #1", "CAN (H/L) bükümlü çift", "2 × 0,25 mm² + ekran", "beyaz/mavi", "—", "—"),
    ("W19", "Araç kartı #1", "Fren kartı #2", "CAN omurga", "2 × 0,25 mm² + ekran", "beyaz/mavi", "—", "—"),
    ("W20", "Fren kartı #2", "Direksiyon kartı #3", "CAN omurga (uç, 120 Ω)", "2 × 0,25 mm² + ekran", "beyaz/mavi", "—", "—"),
    ("W21", "Fren kartı #2", "Pedal pot / basınç", "Pedal pot + 2 basınç sensörü", "6 × 0,25 mm²", "—", "—", "—"),
    ("W22", "İç acil stop (panel)", "F1 / K1 kutusu", "K1 bobin zinciri (NC seri)", "2 × 0,75 mm²", "kırmızı", "≤ 0,3 A", "F8 1 A"),
    ("W23", "Dış acil stop (arka)", "F1 / K1 kutusu", "K1 bobin zinciri (NC seri)", "2 × 0,75 mm²", "kırmızı", "≤ 0,3 A", "F8"),
    ("W24", "Jetson (ICS)", "Turuncu lamba", "412d otonom lambası", "2 × 0,5 mm²", "—", "≤ 0,5 A", "—"),
    ("W25", "412f el düzenekleri", "Araç kartı #1", "İki el emniyet düzeneği", "4 × 0,25 mm²", "—", "—", "—"),
    ("W26", "Akü (+)", "Korna", "Korna (doğrudan aküden)", "0,75 mm²", "kırmızı", "≤ 2 A", "F9 3 A"),
]
