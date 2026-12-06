"""Fren boyutlandırma + akü seçenekleri + güç bütçesi (v0, 3 Ara 2026). Çalıştır: python3 elektrik/hesap_fren_aku.py
Etiketler: [Kural] şartname, [Ölçüm] proje verisi, [VARSAYIM] doğrulanacak."""
import json, math
from pathlib import Path

g = 9.81
m = 219.8                      # [Ölçüm] araç + sürücü, out/kutle_tablosu.json
R = 0.274                      # [Ölçüm] yüklü teker yarıçapı
h_cg, L = 0.414, 2.0           # [Ölçüm]
on_stat = 0.428                # [Ölçüm] ön aks payı

# ---------------- FREN
a_hedef = 0.8                  # [VARSAYIM] tasarım yavaşlaması (g); kural: %20 eğimde durma (Madde 51g)
mu_ped, r_disk = 0.40, 0.068   # [VARSAYIM] balata sürtünmesi; Ø160 disk etkin yarıçap
d_piston, n_piston = 25.0, 2   # [VARSAYIM] karşılıklı 2 pistonlu kaliper, Ø25
d_ana = 15.87                  # [VARSAYIM] 5/8" tandem ana silindir
pedal_orani = 4.0              # [VARSAYIM]
on_dinamik = on_stat + a_hedef * h_cg / L          # frende ön aksa yük aktarımı
T_top = m * g * a_hedef * R
T_on_teker = T_top * on_dinamik / 2; T_arka_teker = T_top * (1 - on_dinamik) / 2
A_piston = math.pi / 4 * d_piston ** 2             # kaliperde bir taraftaki piston alanı (mm²)
def basinc(T): return T / r_disk / (2 * mu_ped) / A_piston      # MPa (iki yüz)
p_on, p_arka = basinc(T_on_teker), basinc(T_arka_teker)
A_ana = math.pi / 4 * d_ana ** 2
F_itme = max(p_on, p_arka) * A_ana                 # ana silindir itme (N)
F_pedal = F_itme / pedal_orani
egim = m * g * math.sin(math.atan(0.20)); T_park = egim * R
# otonom: ADC'de yumuşak duruş 0,3 g yeter → aktüatörün pedala uyguladığı kuvvet
F_akt_03 = F_pedal * 0.3 / a_hedef
fren = dict(hedef_yavaslama_g=a_hedef, on_aks_dinamik_pay=round(on_dinamik, 3), toplam_tork_Nm=round(T_top, 1),
            on_teker_tork_Nm=round(T_on_teker, 1), arka_teker_tork_Nm=round(T_arka_teker, 1),
            hat_basinci_on_bar=round(p_on * 10, 1), hat_basinci_arka_bar=round(p_arka * 10, 1),
            ana_silindir_itme_N=round(F_itme), pedal_ayak_kuvveti_N=round(F_pedal),
            park_egim20_tork_toplam_Nm=round(T_park, 1),
            otonom_aktuator_pedal_kuvveti_03g_N=round(F_akt_03), otonom_aktuator_pedal_kuvveti_08g_N=round(F_pedal),
            disk="Ø160 × ≥3 mm (Madde 51c), 4 adet")

# ---------------- AKÜ (Madde 57a: ≤60 V; 57d-iv: ≤1000 Wh)
HUCRE = {  # [VARSAYIM] tipik değerler; ekibin hücresi gelince güncellenecek
    "18650 3,5 Ah (≈48 g)": (3.5, 48.0, 10.0),
    "21700 5,0 Ah (≈70 g)": (5.0, 70.0, 10.0),
    "21700 4,0 Ah yüksek akım (≈69 g)": (4.0, 69.0, 35.0)}
aku = []
for s in (15, 14):
    for p in (3, 4):
        for ad, (ah, gram, imax) in HUCRE.items():
            V_max, V_nom = 4.2 * s, 3.6 * s; Wh = V_nom * ah * p
            hucre_kg = s * p * gram / 1000
            paket_kg = hucre_kg * 1.25 + 0.45 + 0.6      # nikel/tutucu/kablo %25 + BMS (metal kasa) + kutu/kapak [VARSAYIM]
            aku.append(dict(dizilim=f"{s}s{p}p", hucre=ad, V_max=round(V_max, 1), V_nom=round(V_nom, 1), Wh=round(Wh),
                            surekli_akim_A=imax * p, paket_kg=round(paket_kg, 2),
                            kural=("✗ 60 V aşılıyor (57a)" if V_max > 60 else ("✗ 1000 Wh aşılıyor (57d-iv)" if Wh > 1000 else "✓"))))

# ---------------- GÜÇ BÜTÇESİ (48 V bus, joulemetreden geçer — Madde 56d)
YUK = [  # ad, ortalama W, tepe W, besleme, not
    ("SEM-G4 motor sürücü + motor (seyir 25 km/sa)", 230, 1500, "48 V", "[VARSAYIM] seyir; tepe = motor anma"),
    ("Jetson AGX Orin 64 GB", 40, 60, "12–20 V (48→19 V DC-DC)", "MAXN 60 W; 30–50 W tipik"),
    ("i7 + RTX 5060 (alternatif)", 220, 400, "48→12/19 V ATX", "ÖNERİLMEZ: Orin'in ≈5 katı"),
    ("Hesai JT128 LiDAR", 12, 15, "12 V", "[VARSAYIM] datasheet ile teyit"),
    ("ZED 2i kamera", 2, 2, "USB (Jetson)", "üretici ≈1,9 W"),
    ("3× STM32 kart (gaz/fren/direksiyon)", 1.5, 3, "12→5→3,3 V", ""),
    ("Direksiyon step + sürücü (NEMA 34)", 10, 150, "48 V", "[VARSAYIM] tutma + manevra"),
    ("Fren aktüatörü (lineer, 12 V)", 2, 120, "12 V", "[VARSAYIM] yalnız frenlemede"),
    ("Lambalar + ADC turuncu lamba", 12, 20, "12 V", "Madde 50, IV-412d"),
    ("Korna", 0, 30, "akü + (ayrı sigorta)", "Madde 31d / 56c-iii: ölçülmeyebilir"),
]
butce = [dict(yuk=a, ort_W=o, tepe_W=t, besleme=b, not_=n) for a, o, t, b, n in YUK]
ort_orin = sum(r["ort_W"] for r in butce if "RTX" not in r["yuk"]); ort_pc = ort_orin - 40 + 220
cikti = dict(fren=fren, aku=aku, guc_butcesi=butce, toplam_ort_W_orin=ort_orin, toplam_ort_W_pc=ort_pc,
             not_="ADC denemesinde tahrik dışı tüketim de enerji ölçerden geçer (56d); Orin ile ≈80 W, PC ile ≈260 W sürekli ek yük.")
Path("out").mkdir(exist_ok=True)
json.dump(cikti, open("out/elektrik_fren_hesap.json", "w"), ensure_ascii=False, indent=1)
print(json.dumps(fren, ensure_ascii=False, indent=1))
for r in aku: print(r["dizilim"], r["hucre"], r["V_max"], "V", r["Wh"], "Wh", r["paket_kg"], "kg", r["kural"])
print("ortalama tahrik dışı + tahrik: Orin", ort_orin, "W / PC", ort_pc, "W")
