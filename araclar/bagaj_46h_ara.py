"""Madde 46h bagaj arama (12 Ara 2026): 500 (uzunluk, x) × 400 (yükseklik, y) × 200 (genişlik, z) kutu (madde 46h metni) için boş yer ve yukarı çıkış yolu.
Araç parçaları 5 mm vokselle (glb_parcala.py klasörü). Çıkış yolu: kutunun dikey izdüşümü y 1400'e kadar boş olmalı; bagaj paneli
(arka cam) ve mandalları sökülmüş sayılır. 'haric' ile sökülebilir boru (B066, düğüm 33–35) dışarıda bırakılarak etkisi görülür.
python3 araclar/bagaj_46h_ara.py PARCA_KLASORU [haric_desen ...] → json stdout"""
import sys, json, fnmatch
import numpy as np, trimesh
D = sys.argv[1]; HARIC = ["bagaj_*"] + sys.argv[2:]
P = json.load(open(f"{D}/parcalar.json"))
H = 5.0; LO = np.array([2050.0, 150.0, -400.0]); HI = np.array([3050.0, 1400.0, 400.0])
n = np.ceil((HI - LO) / H).astype(int); occ = np.zeros(n, bool)
for p in P:
    if any(fnmatch.fnmatch(p["ad"], h) for h in HARIC): continue
    a, b = np.array(p["min"]), np.array(p["max"])
    if np.any(b < LO) or np.any(a > HI): continue
    m = trimesh.load(f"{D}/{p['dosya']}")
    v = m.voxelized(pitch=H)
    try: v = v.fill() if m.is_watertight else v
    except Exception: pass
    pts = v.points; idx = np.floor((pts - LO) / H).astype(int)
    ok = np.all((idx >= 0) & (idx < n), axis=1); idx = idx[ok]; occ[idx[:, 0], idx[:, 1], idx[:, 2]] = True
# yukarı kapalılık: bir hücrenin üstünde (y yönünde) dolu hücre var mı
ust_dolu = np.flip(np.cumsum(np.flip(occ, 1), 1), 1) > 0          # hücre ve üstü
I = np.pad(occ.astype(np.int32).cumsum(0).cumsum(1).cumsum(2), ((1, 0), (1, 0), (1, 0)))
def toplam(i0, j0, k0, i1, j1, k1, A):
    return (A[i1, j1, k1] - A[i0, j1, k1] - A[i1, j0, k1] - A[i1, j1, k0] + A[i0, j0, k1] + A[i0, j1, k0] + A[i1, j0, k0] - A[i0, j0, k0])
U = np.pad(ust_dolu.astype(np.int32).cumsum(0).cumsum(2), ((1, 0), (0, 0), (1, 0)))   # x–z alan toplamı, her y katmanı
sonuc = {}
for ad, (lx, ly, lz) in (("uzunluk500_yukseklik400_genislik200 (madde 46h)", (500, 400, 200)),):
    nx, ny, nz = int(lx / H), int(ly / H), int(lz / H); en = None
    for j in range(0, n[1] - ny):
      for k0 in [int(round((zc - lz / 2 - LO[2]) / H)) for zc in (0, 25, -25, 50, -50, 75, -75, 100, -100)]:
        if en is not None: break
        for i in range(0, n[0] - nx):
            if toplam(i, j, k0, i + nx, j + ny, k0 + nz, I): continue
            jt = j + ny                                             # kutunun üstündeki katman: yukarı yol boş mu
            if jt < n[1] and (U[i + nx, jt, k0 + nz] - U[i, jt, k0 + nz] - U[i + nx, jt, k0] + U[i, jt, k0]) > 0: continue
            y0 = LO[1] + j * H; en = (LO[0] + i * H, y0, LO[2] + k0 * H + lz / 2)
            break
        if en is not None: break
    sonuc[ad] = None if en is None else dict(x0=en[0], x1=en[0] + lx, y0=en[1], y1=en[1] + ly, z=[en[2] - lz / 2, en[2] + lz / 2])
print(json.dumps(dict(haric=HARIC, voksel_mm=H, sonuc=sonuc), ensure_ascii=False))
