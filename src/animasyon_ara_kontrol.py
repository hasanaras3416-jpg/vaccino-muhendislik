"""glTF ara değerleme kontrolü: anahtar kareler ARASINDA (oynatıcının gördüğü) parçaların kritik noktaları kayıyor mu?
Her grup için animasyon kanalları gibi: dönüş slerp (merkez etrafında), öteleme doğrusal. Tam kinematikle karşılaştırılır.
Çalıştır: cad run src/animasyon_ara_kontrol.py"""
import sys, numpy as np
sys.path.insert(0, "src")
import animasyon as A

def q2m(q):
    x, y, z, w = q
    return np.array([[1 - 2 * (y * y + z * z), 2 * (x * y - z * w), 2 * (x * z + y * w)],
                     [2 * (x * y + z * w), 1 - 2 * (x * x + z * z), 2 * (y * z - x * w)],
                     [2 * (x * z - y * w), 2 * (y * z + x * w), 1 - 2 * (x * x + y * y)]])
def slerp(a, b, u):
    if np.dot(a, b) < 0: b = -b
    d = np.clip(np.dot(a, b), -1, 1); th = np.arccos(d)
    if th < 1e-9: return a
    return (np.sin((1 - u) * th) * a + np.sin(u * th) * b) / np.sin(th)
NOKTA = {"don": ["WC", "LBJ"], "dik": ["WC", "UBJ"], "alt": ["LBJ"], "ust": ["UBJ"], "rot": ["TRo"], "yay_mil": ["SH_L"],
         "aks_dis": ["PO"], "aks": ["PO"], "aks_ic": ["PI"]}
def nokta(ad, k): return {"PO": A.PO_DIS, "PI": A.PI_IC}.get(k, A.H[ad].get(k))
PIV = {"alt": "LF", "ust": "UF", "rot": "TRi", "yay_govde": "SH_U", "yay_mil": "SH_L", "dik": "WC", "don": "WC", "aks_ic": "PI", "aks": "PI", "aks_dis": "PO"}
for adi, durum_f, sure in (("alt_takim", A.durum, A.SURE), ("donus", A.durum_donus, A.DON_SURE)):
    en = 0.0; yer = None
    for t0 in np.arange(0, sure - A.DT / 2, A.DT):
        t1 = t0 + A.DT; tm = t0 + A.DT / 2
        for ad in ("on", "arka"):
            def poz(t):
                dy, rk, fi = durum_f(t); return A.kose_poz(ad, dy[0], rk if ad == "on" else 0.0, fi)
            P0, P1, Pm = poz(t0), poz(t1), poz(tm)
            for g, ks in NOKTA.items():
                if g not in Pm: continue
                q = nokta(ad, PIV[g])
                (M0, c0), (M1, c1) = P0[g], P1[g]
                T0, T1 = M0 @ q + c0 - q, M1 @ q + c1 - q        # pivot etrafında öteleme
                R = q2m(slerp(A.quat(M0), A.quat(M1), 0.5)); Tm = (T0 + T1) / 2
                for k in ks:
                    p = nokta(ad, k); ara = R @ (p - q) + q + Tm; Mm, cm = Pm[g]; dogru = Mm @ p + cm
                    e = float(np.linalg.norm(ara - dogru))
                    if e > en: en, yer = e, (adi, round(float(tm), 3), ad, g, k)
    print(f"{adi}: ara karelerde en büyük kayma {en:.3f} mm  {yer}")
