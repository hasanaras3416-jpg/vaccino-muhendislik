"""Arka tahrik hattı (sol) + arka köşe, araç çerçevesi (iz 1080) — 19 Ara 2026. Görüntü ve kesit için STL + parça listesi yazar,
ön/arka köşede disk–porya–kaliper–flanş çakışmalarını ölçer.
Çalıştır: cad run araclar/tahrik_hat_model.py KLASOR"""
import sys, json, itertools
from pathlib import Path
import build123d as bd
ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "src")); sys.path.insert(0, str(ROOT / "araclar"))
import cizim_tahrik_v12 as CT, gobek as GB, tahrik_detay as TD

OUT = Path(sys.argv[1]); OUT.mkdir(parents=True, exist_ok=True)
AD = {"motor_diferansiyel": "Motor + diferansiyel", "asma_plakasi_sol": "P1 asma plakası", "P4_ic_saplama_sol": "P4 iç saplama",
      "P5_kardan_ic_sol": "P5 iç kardan (DIN 808)", "P6_kayar_ara_mil_sol": "P6 kayar kamalı ara mil", "P7_kayar_kovan_sol": "P7 kayar kovan",
      "P5_kardan_dis_sol": "P5 dış kardan (DIN 808)", "P8_dis_saplama_sol": "P8 dış saplama", "P9_tacli_somun_M20x1.5_sol": "P9 taçlı somun M20x1,5",
      "P13_pim_D6x14_x3_sol": "P13 pimler 3xØ6 (fren torku)", "porya_arka": "Porya (arka)", "rulman_arka": "Rulman DAC35720033",
      "gobek_flansi_arka": "Göbek flanşı", "disk_tasiyici_arka": "Disk taşıyıcı", "disk_arka": "Fren diski 7\"", "kaliper_arka": "Kaliper PS-1",
      "kollu_merkez_arka": "Jant 5 kollu merkez"}
P = CT.montaj_parcalari()
P["rulman_arka"] = CT.kaydir(GB.rulman("arka"), CT.IZ_EK)
P = {k: v for k, v in P.items() if k in AD}
YA = TD.YA
liste = []
for k, s in P.items():
    s.export_stl(str(OUT / f"{k}.stl")) if hasattr(s, "export_stl") else bd.export_stl(s, str(OUT / f"{k}.stl"))
    kes = s & bd.Box(4000, 1000, 2000, align=(bd.Align.CENTER, bd.Align.MAX, bd.Align.CENTER)).moved(bd.Location((2475, YA, 0)))   # y ≤ aks: üst yarı kesilir
    try:
        if kes.volume > 1: bd.export_stl(kes, str(OUT / f"{k}__kesit.stl"))
    except Exception: pass
    b = s.bounding_box(); c = b.center()
    liste.append(dict(ad=k, etiket=AD[k], merkez=[c.X, c.Y, c.Z], min=[b.min.X, b.min.Y, b.min.Z], max=[b.max.X, b.max.Y, b.max.Z]))
(OUT / "parcalar.json").write_text(json.dumps(liste, ensure_ascii=False, indent=1))
# çakışma ve hizalama denetimi (ön ve arka köşe, gobek çerçevesi — kaydırma her ikisinde aynı)
rap = {}
for ad in ("on", "arka"):
    K = {"porya": GB.porya(ad), "rulman": GB.rulman(ad), "flans": GB.gobek_flansi(ad), "tasiyici": GB.disk_tasiyici(ad), "disk": GB.disk(ad), "kaliper": GB.kaliper(ad),
         "kollu_merkez": GB.kollu_merkez(ad)}
    r = {}
    for a, b in itertools.combinations(K, 2):
        try: v = (K[a] & K[b]).volume
        except Exception: v = -1
        if v > 0.5: r[f"{a}-{b}"] = round(v, 1)
    h, wc = GB.kose(ad)
    db = K["disk"].bounding_box(); dc = db.center()
    r["disk_merkezi_eksenden_mm"] = round(((dc.X - wc[0]) ** 2 + (dc.Y - wc[1]) ** 2) ** 0.5, 2)
    r["disk_z"] = [round(db.min.Z, 1), round(db.max.Z, 1)]; r["teker_merkezi_z"] = float(wc[2])
    r["rulman_z"] = [GB.P["zb"] - GB.P["rul_gen"] / 2, GB.P["zb"] + GB.P["rul_gen"] / 2]; r["flans_z"] = [GB.P["fl_z0"], GB.P["fl_z1"]]
    rap[ad] = r
(OUT / "kose_denetim.json").write_text(json.dumps(rap, ensure_ascii=False, indent=1)); print(json.dumps(rap, ensure_ascii=False))
