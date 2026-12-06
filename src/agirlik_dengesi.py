"""Araç ağırlık bütçesi, ağırlık merkezi ve aks yük dağılımı.
Koordinat: STEP ile aynı (X boyuna 0=burun, Y düşey 0=taban borusu ekseni, Z yanal).
Zemin y = -135 (teker merkezi y=115, R=250 → karar 15.2). Dingiller L=2000: ön x=450, arka x=2450 (karar 19.8/19.9).
DURUM: T = tartıldı (Aras), C = CAD'den ölçüldü, V = varsayım (doğrulanmalı)."""
import json
XF, XR, Y_ZEMIN = 475.0, 2475.0, -135.0
P = [
  # ad, kg, x, y, z, durum
  ("Şase v3 Ø30x2 (CAD mesh birleşimi 26.05 + kaynak/braket payı 1.5 kg)", 26.05 + 1.5, 1534, 290, 0, "C"),
  ("Koltuk (Monza)",                    14.7, 1650, 200, 0, "T kütle / V konum"),
  ("Sürücü 60 kg",                      60.0, 1600, 380, 0, "T kütle / V konum (yatık oturuş)"),
  ("Balast 10 kg (burun, Madde 20)",    10.0,  200, 100, 0, "V"),
  ("Direksiyon kutusu",                  6.1,  330, 100, 0, "T kütle / V konum"),
  ("Motor + diferansiyel",               7.5, 2475, 115, 0, "T kütle / V konum"),
  ("Motor sürücü",                       0.9, 2300, 300, 0, "T kütle / V konum"),
  ("Akü + BMS + kutu + çelik tepsi",    11.0, 2685,  60, 0, "V (v3 yeri x2575-2795)"),
  ("Tekerlek+lastik x4",                14.0, 1450, 115, 0, "V (yarısı önde)"),
  ("Süspansiyon/fren köşe x4",          16.0, 1450, 115, 0, "V (yarısı önde)"),
  ("Aks milleri + pedal + kablo",       10.0, 1800, 120, 0, "V"),
  ("Elektronik/sensör (ADC)",            8.0, 1500, 500, 0, "V"),
  ("Gövde kabuk",                       20.0, 1500, 500, 0, "V"),
  ("Taban 1 mm Al (≈2.3 m²) + bölme 1.5 mm", 10.5, 1450, 15, 0, "V (1 mm taban ≈6.2 kg)"),
]
# Tekerlek ve köşe kütleleri gerçekte dingillerde: yarı yarıya böl
rows = []
for ad, m, x, y, z, d in P:
    if ad.startswith(("Tekerlek", "Süspansiyon")):
        rows.append((ad + " — ön", m/2, XF, y, z, d)); rows.append((ad + " — arka", m/2, XR, y, z, d))
    else:
        rows.append((ad, m, x, y, z, d))
M = sum(r[1] for r in rows)
xg = sum(r[1]*r[2] for r in rows)/M; yg = sum(r[1]*r[3] for r in rows)/M
M_no_driver = M - 60 - 10
front = M * (XR - xg) / (XR - XF)
res = dict(toplam_kg=round(M,1), surucu_ve_balast_haric_kg=round(M_no_driver,1), xCG=round(xg), yCG=round(yg),
           hCG_zeminden_mm=round(yg - Y_ZEMIN), on_aks_kg=round(front,1), arka_aks_kg=round(M-front,1),
           on_yuzde=round(100*front/M,1), satirlar=[dict(ad=r[0], kg=r[1], x=r[2], y=r[3], durum=r[5]) for r in rows])
# hassasiyet: sürücü konumu ±150 mm, akü öne (bölme arkası x=2250)
def split(mod):
    rr = [list(r) for r in rows]; mod(rr)
    m = sum(r[1] for r in rr); x = sum(r[1]*r[2] for r in rr)/m
    return round(100*m*(XR-x)/(XR-XF)/m, 1)
res["hassasiyet_on_yuzde"] = {
  "sürücü x-150 (1450)": split(lambda rr: [r.__setitem__(2, 1450) for r in rr if r[0].startswith("Sürücü")]),
  "sürücü x+150 (1750)": split(lambda rr: [r.__setitem__(2, 1750) for r in rr if r[0].startswith("Sürücü")]),
  "balast yok": split(lambda rr: [r.__setitem__(1, 0) for r in rr if r[0].startswith("Balast")]),
  
}
json.dump(res, open("out/agirlik_dengesi.json","w"), ensure_ascii=False, indent=1)
print(json.dumps({k:v for k,v in res.items() if k!="satirlar"}, ensure_ascii=False, indent=1))
