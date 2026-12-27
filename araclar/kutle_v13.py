"""V13 kütle tablosu (27 Ara 2026): V12 tablosu (araclar/kutle_v11.py) − eski şase ve kulaklar + V13 alt şase + üst şase.
python3 araclar/kutle_v13.py  → out/v13/kutle_v13.json. Üst kafes çıkarma seçenekleri ayrıca."""
import json, sys, numpy as np; sys.path.insert(0, "araclar"); import kutle_v11 as K
U = json.load(open("out/v13/ust_sase.json")); V12 = {s["senaryo"]: s for s in json.load(open("out/kutle_v11.json"))["senaryolar"]}
KAY = 0.35                                   # kaynak dolgusu [VARSAYIM ≈ şasenin %1'i]
CIV = 0.50                                   # köşe başına M10x80/85 cıvata + GE 10 E [Hesap, katalog]
yeni = [("V13_alt_sase_profil_plaka_kremayer_blogu", U["alt_kg"], U["alt_AM"]), ("V13_ust_sase_O30x2", U["ust_kg"], U["ust_AM"]), ("kaynak_dolgusu", KAY, [1500, 150, 0]), ("pivot_civatalari_4_kose", 4 * CIV, [1475, 130, 0])]
eski = [r for r in K.T["kalemler"] if r["ad"].startswith(("sase_", "susp_kulak_civata"))]; out = dict(eski_kg=round(sum(r["kg"] for r in eski), 2), yeni={a: k for a, k, _ in yeni}, yeni_kg=round(sum(k for _, k, _ in yeni), 2), senaryolar=[])
for ad, s in V12.items():
    m = s["toplam_kg"] + sum(k for _, k, _ in yeni) - out["eski_kg"]
    c = (np.array(s["AM_mm"]) * s["toplam_kg"] + sum(k * np.array(a, float) for _, k, a in yeni) - sum(r["kg"] * np.array(r["AM_mm"], float) for r in eski)) / m
    ark = (c[0] - 475) / 2000 * m
    out["senaryolar"].append(dict(kabuk=ad, V12_toplam=s["toplam_kg"], V12_surucusuz=s["surucusuz_kg"], toplam=round(m, 1), surucusuz=round(m - 70, 1), pay_225=round(225 - m + 70, 1), AM_x=round(c[0]), AM_zeminden=round(c[1] + 164), on_aks=round(m - ark, 1), arka_aks=round(ark, 1)))
b = {x["ad"]: x["kg"] for x in U["boru"]}
out["cikarilabilir"] = {"ön göğüs çaprazları (on_ray_gogus)": round(b["on_ray_gogus_sol"] + b["on_ray_gogus_sag"], 2), "arka yan çaprazlar (30-33, 32-35)": round(b["boru_30_33"] + b["boru_32_35"], 2)}
json.dump(out, open("out/v13/kutle_v13.json", "w"), indent=1, ensure_ascii=False); print(json.dumps(out, indent=1, ensure_ascii=False))
