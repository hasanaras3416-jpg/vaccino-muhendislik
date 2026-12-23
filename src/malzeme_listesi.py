"""Malzeme listesi (BOM) — tam araç montajındaki her mekanik parça + CAD'de ayrı çizilmeyen bağlantı elemanları.
Kütle: imal edilen parçalarda CAD hacmi × yoğunluk [Ölçüm]; satın alınanlarda katalog/tahmin. Çıktı: out/malzeme_listesi.csv, .json"""
import sys, re, csv, json
sys.path.insert(0, "src")
import build123d as bd
import arac_tam as AT, malzeme as MZ
KATALOG_KG = {"aku_celik_tepsi": None, "aku_kutu_saydam": None, "aku_hucreler": 6.53, "aku_hucre_tutucu": 0.45, "aku_BMS": 0.55, "fren_pedali": None, "fren_pedal_pot": 0.03, "gaz_pedal_pot": 0.03, "fren_ana_silindir": 0.45, "fren_motor": 0.6, "fren_mekik_valf_blogu": 0.35, "fren_oransal_valf": 0.147, "fren_pedal": 1.80, "coilover_yay": 0.40, "coilover": 0.55, "civata_M10x70": 0.085, "civata_M12x80": 0.115, "salincak_burcu_fiat124": 0.13, "civata_M10x50": 0.06, "civata_M10x45": 0.055, "kemer_kulagi": None, "kemer_omuz": 0.3, "kemer_bel": 0.25, "kemer_bacak": 0.15, "kemer_toka": 0.25, "on_darbe_emici": 0.43, "kaliper": 0.40, "jant": 1.50, "lastik": 1.20, "kremayer_braketi": None, "kremayer_pinyon": 0.0, "kremayer": 2.00, "direksiyon_kardan": 0.25, "direksiyon_cabuk_sokme": 0.3, "rulman_": 0.33, "civata_M6_jant": 0.03, "motor_diferansiyel": 7.50,
              "P5_kardan": 0.50, "P9_tacli": 0.05, "direksiyon_simidi": 0.80, "aku": 11.0}
def taban_ad(l):
    l = re.sub(r"_(sol|sag)(_|$)", r"\2", l); l = re.sub(r"_(sol|sag)_", "_", l)
    l = re.sub(r"_y\d+$", "", l); l = re.sub(r"_(2385|2565)$", "", l)
    return l
satir = {}
for c in AT._yapraklar(AT.tum_parcalar()):
    lab = c.label or ""
    if re.match(MZ.ELEKTRIK, lab): continue
    m = MZ.ata(lab)
    if not m: continue
    ad = "SASE_BORULARI" if re.match(r"^B\d{3}", lab) else taban_ad(lab)
    v = c.volume
    kat = next((k for k in KATALOG_KG if lab.startswith(k)), None)
    if kat and KATALOG_KG[kat] is None: kat = None                     # imal parça: CAD hacmi × yoğunluk
    kg = KATALOG_KG[kat] if (m["anahtar"] in ("KATALOG",) or kat) and kat else (v * m["rho"] * 1e-9 if m["rho"] else 0.0)
    r = satir.setdefault(ad, dict(parca=m["parca_adi"], adet=0, malzeme=m["ad"], standart=m["std"], yari_mamul=m["yari_mamul"],
                                  isil_islem=m["isil"], yuzey=m["yuzey"], imalat=m["imalat"], Rp02=m["Rp02"], Rm=m["Rm"], kg_toplam=0.0,
                                  kutle_kaynagi="katalog/tahmin" if kat or m["anahtar"] == "KATALOG" else "CAD hacmi × yoğunluk"))
    r["adet"] += 1; r["kg_toplam"] += kg
EK = [("GE 10 E küresel yatak (salıncak uçları)", 8, "SKF GE 10 E, çelik/çelik", 0.03), ("SIKAC 10 M rot başı", 4, "SKF SIKAC 10 M", 0.06), ("GE 10 E küresel yatak (salıncak iç mafsalları, yuvaya pres)", 16, "SKF GE 10 E", 0.03),
      ("M10 10.9 cıvata + DIN 985 somun (rotil çatalları, rot başı)", 20, "10.9, çinko lamel", 0.035),
      ("M8 10.9 cıvata (motor yuvası, kaliper)", 16, "10.9, çinko lamel", 0.02), ("M10×1,25 teker saplaması (PCD 80)", 16, "10.9", 0.03),
      ("Ø6 pim (kardan)", 8, "DIN 6325 / ISO 8734", 0.005)]
for ad, n, mal, kg in EK:
    satir[ad] = dict(parca=ad, adet=n, malzeme=mal, standart="katalog", yari_mamul="Satın alma", isil_islem="—", yuzey="—", imalat="—",
                     Rp02="—", Rm="—", kg_toplam=n * kg, kutle_kaynagi="katalog/tahmin")
rows = sorted(satir.items(), key=lambda t: (t[1]["standart"] == "katalog", t[0]))
with open("out/malzeme_listesi.csv", "w", newline="") as f:
    w = csv.writer(f); w.writerow(["no", "kod", "parca", "adet", "malzeme", "standart", "yari_mamul", "isil_islem", "yuzey", "imalat", "Rp0.2_MPa", "Rm_MPa", "kg_toplam", "kutle_kaynagi"])
    for i, (k, r) in enumerate(rows, 1):
        w.writerow([i, k, r["parca"], r["adet"], r["malzeme"], r["standart"], r["yari_mamul"], r["isil_islem"], r["yuzey"], r["imalat"], r["Rp02"], r["Rm"], round(r["kg_toplam"], 3), r["kutle_kaynagi"]])
json.dump(dict(satir=[dict(kod=k, **r) for k, r in rows], toplam_kg=round(sum(r["kg_toplam"] for r in satir.values()), 2), malzemeler=MZ.M),
          open("out/malzeme_listesi.json", "w"), ensure_ascii=False, indent=1)
for i, (k, r) in enumerate(rows, 1): print(f"{i:3d} {r['adet']:3d}× {r['kg_toplam']:7.3f} kg  {k:38s} {r['malzeme'][:40]}")
print("TOPLAM mekanik", round(sum(r["kg_toplam"] for r in satir.values()), 2), "kg")
