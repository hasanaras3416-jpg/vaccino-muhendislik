"""Animasyon dönüşümlerinin tutarlılığı: bağlı parçaların ortak noktaları her karede aynı yere gitmeli.
Kullanım: cad run src/animasyon_kontrol.py [--bozuk]  (--bozuk: bilerek hatalı dönüşüm, kontrolün yakaladığını göstermek için)"""
import sys, numpy as np
sys.path.insert(0, "src")
import animasyon as A
bozuk = "--bozuk" in sys.argv
def ap(Mc, p): M, c = Mc; return M @ p + c
worst = {}
for t in np.arange(0, A.SURE + 1e-9, A.DT):
    dy, rk, fi = A.durum(t)
    for ad in ("on", "arka"):
        h = A.H[ad]; rack = rk if ad == "on" else 0.0
        P = A.kose_poz(ad, dy[0], rack, fi)
        if bozuk: P["alt"] = (P["alt"][0].T, P["alt"][1])
        cek = {
            "alt rotil (salıncak↔porya)": (ap(P["alt"], h["LBJ"]), ap(P["dik"], h["LBJ"])),
            "üst rotil (salıncak↔porya)": (ap(P["ust"], h["UBJ"]), ap(P["dik"], h["UBJ"])),
            "rot başı (rot↔porya)": (ap(P["rot"], h["TRo"]), ap(P["dik"], h["TRo"])),
            "rot iç ucu (rot↔kremayer)": (ap(P["rot"], h["TRi"]), h["TRi"] + [0, 0, rack]),
            "amortisör alt gözü (mil↔salıncak)": (ap(P["yay_mil"], h["SH_L"]), ap(P["alt"], h["SH_L"])),
            "amortisör üst gözü (gövde↔şase)": (ap(P["yay_govde"], h["SH_U"]), h["SH_U"]),
            "salıncak pivotları (şase)": (ap(P["alt"], h["LF"]), h["LF"]),
            "teker merkezi (dönen↔porya)": (ap(P["don"], h["WC"]), ap(P["dik"], h["WC"])),
        }
        if ad == "arka":
            cek["aks dış mafsalı (kovan↔porya)"] = (ap(P["aks_dis"], A.PO_DIS), ap(P["dik"], A.PO_DIS))
            cek["aks iç saplama (diferansiyel ekseni)"] = (ap(P["aks_ic"], A.PI_IC), A.PI_IC)
            u0 = ap(P["aks"], A.PO_DIS) - A.PI_IC; u1 = ap(P["aks_dis"], A.PO_DIS) - A.PI_IC
            cek["ara mil ↔ kovan eksen hizası"] = (u0 / np.linalg.norm(u0) * 100, u1 / np.linalg.norm(u1) * 100)
            cek["aks iç mafsalı (mil↔diferansiyel)"] = (ap(P["aks"], A.PI_IC), A.PI_IC)
        for k, (a, b) in cek.items():
            e = float(np.linalg.norm(a - b)); key = f"{ad}: {k}"
            if e > worst.get(key, (-1,))[0]: worst[key] = (e, round(float(t), 1))
    if t == 0:
        P = A.kose_poz("on", 0, 0, 0); assert all(np.allclose(M, np.eye(3), atol=1e-6) and np.allclose(c, 0, atol=1e-3) for M, c in P.values()), "t=0 kimlik değil"
bad = 0
for k, (e, t) in worst.items():
    lim = 0.05      # aks dışı: kayar kama dalması (aks_mili.py: +0,6/−1,5 mm) — mil rijit çizilir
    ok = e < lim; bad += not ok; print(f"{'✓' if ok else '✗'} {k:50s} en büyük hata {e:8.4f} mm (t={t} s)")
print("SONUÇ:", "GEÇTİ" if not bad else f"{bad} HATA")
