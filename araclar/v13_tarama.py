"""V13 alt şase: statik çakışma (tüm V12 mekanik parçaları) + hareket taraması (sol ön ve sol arka köşe, teker ±YAY mm × kremayer).
python3 araclar/v13_tarama.py KLASOR sase.npz CIKTI.json   (KLASOR: m_01b/01c/01f npz; araclar/v13_mesh.py)
Taşınan parçalar (TASI): yeni tabanın üst yüzü y 15 → 25 olduğu için pedal/fren grubu +10, akü +15 mm.
Coilover: iki sınır model (üst göze bağlı rijit / alt göze bağlı rijit); alt gözlü model üst askıyla, üst gözlü model alt parçalarla denenmez."""
import sys, json, glob, numpy as np, manifold3d as m3
sys.path[:0] = ["araclar", "src"]; import mafsal_aci as MA; from suspansiyon import align
KL, SA, CI = sys.argv[1:4]; YAY = np.array([-40, -25, -12, 0, 12, 25, 40.]); 
def oku(f):
    z = np.load(f); return {k[:-2]: (z[k], z[k[:-1] + "t"]) for k in z.files if k.endswith("|v")}
def man(v, t):
    m = m3.Mesh(np.asarray(v, np.float32), np.asarray(t, np.uint32)); m.merge(); x = m3.Manifold(m); return x if x.status() == m3.Error.NoError and abs(x.volume()) > 0 else None
S = {}
for a, (v, t) in oku(SA).items():
    S[a] = man(v, t)
    if S[a] is None and a.startswith('ust_'): S[a] = m3.Manifold.hull_points(np.asarray(v, np.float32)); print('ağ açık, dışbükey zarfı kullanıldı:', a)
assert all(S.values()), [a for a in S if S[a] is None]
D = {}
for f in sorted(glob.glob(KL + "/m_01*.npz")): D.update(oku(f))
ESKI = ("salincak_kulagi", "amortisor_ust_braketi", "kremayer_braketi", "toe_kulagi", "P2_kulak", "montaj_braketi", "bolme_saci", "taban_saci", "bagaj", "kablolar", "fren_hatlari", "P12_", "kapi", "panel")
D = {a: v for a, v in D.items() if not a.startswith(ESKI)}
TASI = [(("fren_ana_sil", "fren_mc2", "fren_motorlu", "fren_pedal", "fren_itme", "fren_mekik", "fren_oransal", "gaz_pedal", "park_freni"), (0, 10, 0)), (("aku_",), (0, 15, 0)), (("ADC_",), (-15, 0, 0))]
def tasi(a):
    for on, d in TASI:
        if a.startswith(on): return np.array(d, np.float32)
    return np.zeros(3, np.float32)
M = {a: man(v + tasi(a), t) for a, (v, t) in D.items()}; kot = [a for a in M if M[a] is None]
bb = lambda m: np.array(m.bounding_box())
def carp(x, X, pay=0.0): return not (np.any(x[:3] > X[3:] + pay) or np.any(X[:3] > x[3:] + pay))
SB = {a: bb(m) for a, m in S.items()}; st = []
for b, m in M.items():
    if m is None: continue
    B = bb(m)
    for a, s in S.items():
        if carp(B, SB[a]):
            v = (m ^ s).volume()
            if v > 1.0: st.append((b, a, round(v, 1)))
print("dış parça", len(M), "ağ kapanmayan", kot); print("STATİK ÇAKIŞMA", len(st)); [print("  ", *x) for x in st]
def grup(a):
    if a.startswith(("civata_M10x70", "GE10E_ic_pivot", "civata_M10x50_amortisor_ust")): return None
    if a.startswith(("alt_salincak", "rotil_GE10E_dis_bilezik_alt", "civata_M10x50_amortisor_alt")): return "alt"
    if a.startswith(("ust_salincak", "rotil_GE10E_dis_bilezik_ust")): return "ust"
    if a.startswith("coilover"): return "coil"
    if a.startswith(("rot_kaz", "rot_catal", "rot_ic_rot_basi_kure")): return "mil"
    if a.startswith(("rot_on", "rot_adaptor", "rot_kontra", "rot_ic_rot_basi", "toe_kolu")): return "rot"
    if a.startswith(("porya", "rulman", "gobek", "disk_tas", "fren_diski", "kaliper", "jant", "lastik", "kollu", "KM6", "civata_M6", "rotil_", "rot_", "toe_", "P8_", "P9_", "P13_")): return "porya"
son = dict(statik=st, kose={})
for ad in ("on", "arka"):
    k = MA.Kose(ad); h = k.h; G = {}
    for a, m in M.items():
        if m is None: continue
        B = bb(m); g = grup(a)
        if g and (B[2] + B[5]) > 0 and ((B[0] + B[3]) / 2 < 1400) == (ad == "on"): G[a] = g
    def T(R, o, o2): return np.c_[R, o2 - R @ o]
    def don(p):
        c0, c = h["SH_L"] - h["SH_U"], p["SH_L"] - h["SH_U"]; Rc = align(c0, c); L0 = h["LBJ"]
        return dict(alt=T(p["Ra"], h["LF"], h["LF"]), ust=T(p["Rb"], h["UF"], h["UF"]), porya=T(p["R"], L0, p["T"](L0)), rot=T(align(k.re - h["TRi"], p["re"] - p["TRi"]), h["TRi"], p["TRi"]),
                    mil=T(np.eye(3), h["TRi"], p["TRi"]), coil_u=T(Rc, h["SH_U"], h["SH_U"]), coil_a=T(Rc, h["SH_L"], p["SH_L"]))
    cak = {}; acik = {}; n = 0
    for dy in YAY:
        for r in ((-MA.KREMAYER_YARIM, -20, 0, 20, MA.KREMAYER_YARIM) if ad == "on" else (0,)):
            p = k.poz_yay(dy, r); TT = don(p); n += 1
            for a, g in G.items():
                for gg in (("coil_u", "coil_a") if g == "coil" else (g,)):
                    m = M[a].transform(TT[gg]); B = bb(m)
                    for s, ms in S.items():
                        if gg == "coil_a" and "amortisor" in s: continue
                        if not carp(B, SB[s], 25): continue
                        v = (m ^ ms).volume() if carp(B, SB[s]) else 0.0
                        ic = abs(dy) <= 25
                        if v > 1.0:
                            q = cak.setdefault((a, s), [0, dy, r, 99]); 
                            if v > q[0]: q[:3] = [round(v, 1), float(dy), float(r)]
                            q[3] = min(q[3], abs(float(dy)))
                        elif ic:
                            d = m.min_gap(ms, 25.0)
                            if d < acik.get((g, s), (25,))[0]: acik[g, s] = (round(d, 2), a, float(dy), float(r))
    print(f"== {ad}: {n} poz, {len(G)} hareketli parça; çakışma {len(cak)}"); [print("  ÇAK", *a, "mm3/yay/kremayer/ilk|yay|", v) for a, v in cak.items()]
    for a, v in sorted(acik.items(), key=lambda x: x[1][0])[:16]: print("   açıklık", *a, v)
    son["kose"][ad] = dict(poz=n, cakisma=[[*a, *v] for a, v in cak.items()], en_dar=[[*a, *v] for a, v in sorted(acik.items(), key=lambda x: x[1][0])[:25]])
json.dump(son, open(CI, "w"), indent=1, ensure_ascii=False)
