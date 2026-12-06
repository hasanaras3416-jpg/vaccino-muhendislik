"""Sürücü mesh'i (ADC ve Mileage) ile araç arası boşluklar [Ölçüm]: şase boruları (Ø30), çatı paneli, bölme sacı,
direksiyon simidi/kolonu, pedal kutusu, kapı iç yüzü. Kask için Madde 26b: ≥50 mm."""
import json, sys, numpy as np
sys.path.insert(0, "src")
import ic_donanim as ID
G = json.load(open("out/v31_graph.json")); N = np.array(G["nodes"]); M = G["members"]
def seg_dist(P, a, b):
    a, b = np.asarray(a, float), np.asarray(b, float); d = b - a; t = np.clip((P - a) @ d / (d @ d), 0, 1)
    return np.linalg.norm(P - (a[None] + t[:, None] * d), axis=1)
def kutu_dist(P, c, s):
    q = np.abs(P - np.asarray(c)) - np.asarray(s) / 2; return np.linalg.norm(np.maximum(q, 0), axis=1) + np.minimum(q.max(1), 0)
sonuc = {}
for surum in ("adc", "mileage"):
    d = np.load(f"input/surucu/surucu_{surum}.npz")
    parca = {k.split("__")[0]: d[k] for k in d.files if k.endswith("__v")}
    kask = np.vstack([v for k, v in parca.items() if k.startswith("Helmet")]); govde = np.vstack([v for k, v in parca.items() if not k.startswith("Helmet")])
    r = {}
    for ad, P in (("kask", kask), ("vucut", govde)):
        bor = np.full(len(P), 1e9); hangi = np.zeros(len(P), int)
        for k, (a, b) in enumerate(M):
            dd = seg_dist(P, N[a], N[b]) - 15; m_ = dd < bor; bor[m_] = dd[m_]; hangi[m_] = k
        i = int(np.argmin(bor)); a, b = M[hangi[i]]
        r[f"{ad}_boru_mm"] = [round(float(bor[i]), 1), N[a].round(0).tolist(), N[b].round(0).tolist()]
        r[f"{ad}_cati_mm"] = round(float(963 - P[:, 1].max()), 1)
        r[f"{ad}_bolme_mm"] = round(float(2165 - P[:, 0].max()), 1)
        r[f"{ad}_kapi_ic_mm"] = round(float(600 - 15 - np.abs(P[:, 2]).max()), 1)
    allP = np.vstack(list(parca.values()))
    u = (ID.SIMIT - ID.KOLON_ALT) / np.linalg.norm(ID.SIMIT - ID.KOLON_ALT)
    kol = seg_dist(allP, ID.p3(ID.KOLON_ALT), ID.p3(ID.SIMIT)) - 10
    r["direksiyon_kolonu_mm"] = round(float(kol.min()), 1)
    # simit: halka (merkez SIMIT, eksen u, R=160, kesit r=12) — eller dışında (Mileage'da eller simitte, temas beklenir)
    c3 = np.array(ID.p3(ID.SIMIT)); U = np.array([u[0], u[1], 0.0]); w = allP - c3; ax_ = w @ U; rad = np.linalg.norm(w - np.outer(ax_, U), axis=1)
    halka = np.hypot(ax_, rad - ID.SIMIT_R) - 12
    eller = np.vstack([parca[k] for k in parca if k == "base.002"]) if "base.002" in parca else None
    eldisi = np.vstack([v for k, v in parca.items() if k != "base.002"])
    w2 = eldisi - c3; a2 = w2 @ U; r2 = np.linalg.norm(w2 - np.outer(a2, U), axis=1)
    r["simit_halkasi_govde_mm (eller hariç)"] = round(float((np.hypot(a2, r2 - ID.SIMIT_R) - 12).min()), 1)
    r["simit_halkasi_eller_mm"] = round(float((np.hypot(*(lambda w_: (w_ @ U, np.linalg.norm(w_ - np.outer(w_ @ U, U), axis=1) - ID.SIMIT_R))(parca["base.002"] - c3)) - 12).min()), 1)
    r["pedal_kutusu_mm"] = round(float(kutu_dist(allP, [572, 120, -100], [80, 210, 90]).min()), 1)
    sonuc[surum] = r
print(json.dumps(sonuc, ensure_ascii=False, indent=1))
json.dump(sonuc, open("out/surucu_bosluk.json", "w"), ensure_ascii=False, indent=1)
