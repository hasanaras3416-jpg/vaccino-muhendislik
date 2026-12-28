"""Porya Rev H: tam araçta statik girişim + yaylanma ±40 × kremayer taraması. python3 araclar/porya_tarama.py KLASOR porya_yeni.npz sase.npz"""
import sys, glob, json, numpy as np, manifold3d as m3
sys.path[:0] = ["araclar", "src"]; import mafsal_aci as MA; from suspansiyon import align
KL, YE, SA = sys.argv[1:4]
def oku(f): z = np.load(f); return {k[:-2]: (z[k], z[k[:-1] + "t"]) for k in z.files if k.endswith("|v")}
def man(v, t): m = m3.Mesh(np.asarray(v, np.float32), np.asarray(t, np.uint32)); m.merge(); x = m3.Manifold(m); return x if x.status() == m3.Error.NoError and abs(x.volume()) > 0 else None
D = {}
for f in ("m_01b_suspansiyon_direksiyon_teker", "m_01c_tahrik_fren_enerji"): D.update(oku(f"{KL}/{f}.npz"))
Y = oku(YE); D = {a: v for a, v in D.items() if not a.startswith(("porya", "alt_salincak", "ust_salincak", "civata_M10x50_amortisor_alt", "salincak_kulagi", "amortisor_ust_braketi", "fren_hatlari", "toe_kulagi", "kremayer_braketi"))} | Y
M = {a: man(*v) for a, v in D.items() if (v[0][:, 2].max() > 100)}; print("ağ kapanmayan", [a for a in M if M[a] is None]); M = {a: m for a, m in M.items() if m is not None}
SS = {a: man(*v) for a, v in oku(SA).items()}; SS = {a: m for a, m in SS.items() if m is not None}; bb = lambda m: np.array(m.bounding_box()); SB = {a: bb(m) for a, m in SS.items()}
def grup(a):
    if a.startswith(("civata_M10x70", "GE10E_ic_pivot", "civata_M10x50_amortisor_ust")): return "sabit"
    if a.startswith(("alt_salincak", "rotil_GE10E_dis_bilezik_alt", "civata_M10x50_amortisor_alt")): return "alt"
    if a.startswith(("ust_salincak", "rotil_GE10E_dis_bilezik_ust")): return "ust"
    if a.startswith("coilover"): return "coil"
    if a.startswith(("rot_kaz", "rot_catal", "rot_ic_rot_basi_kure")): return "mil"
    if a.startswith(("rot_on", "rot_adaptor", "rot_kontra", "rot_ic_rot_basi", "toe_kolu")): return "rot"
    if a.startswith(("porya", "rulman", "gobek", "disk_tas", "fren_diski", "kaliper", "jant", "lastik", "kollu", "KM6", "civata_M6", "rotil_", "rot_", "toe_", "civata_M10_toe_dis", "P8_", "P9_", "P13_")): return "porya"
    if a.startswith(("P5_kardan_dis", "P10_kardan_korugu_dis")): return "sabit"
kap = lambda a, b, p=0.: not (np.any(a[:3] > b[3:] + p) or np.any(b[:3] > a[3:] + p)); son = {}
for ad in ("on", "arka"):
    k = MA.Kose(ad); h = k.h; G = {a: grup(a) for a, m in M.items() if grup(a) and bb(m)[5] > 200 and bb(m)[2] > -50 and ((bb(m)[0] + bb(m)[3]) / 2 < 1400) == (ad == "on")}
    T = lambda R, o, o2: np.c_[R, o2 - R @ o]
    ozel = [a for a in G if a in Y]; stat = {}
    for i, a in enumerate(ozel):
        for b in G:
            if a == b or (b in ozel and ozel.index(b) < i): continue
            if kap(bb(M[a]), bb(M[b])): v = (M[a] ^ M[b]).volume(); (stat.__setitem__((a, b), v) if v > .5 else None)
    print("==", ad, "statik girişim (mm³):"); [print("   ", a, "×", b, round(v, 1)) for (a, b), v in stat.items()]
    cak, dar, d25 = {}, {}, {}
    for dy in (-40, -25, 0, 25, 40):
        for r in ((-MA.KREMAYER_YARIM, 0, MA.KREMAYER_YARIM) if ad == "on" else (0,)):
            p = k.poz_yay(dy, r); L0 = h["LBJ"]; Rc = align(h["SH_L"] - h["SH_U"], p["SH_L"] - h["SH_U"])
            TT = dict(sabit=np.eye(4)[:3], alt=T(p["Ra"], h["LF"], h["LF"]), ust=T(p["Rb"], h["UF"], h["UF"]), porya=T(p["R"], L0, p["T"](L0)), rot=T(align(k.re - h["TRi"], p["re"] - p["TRi"]), h["TRi"], p["TRi"]), mil=T(np.eye(3), h["TRi"], p["TRi"]), coil=T(Rc, h["SH_L"], p["SH_L"]))
            N = {a: M[a].transform(TT[g]) for a, g in G.items()}; NB = {a: bb(m) for a, m in N.items()}
            for a in ozel:
                for b in G:
                    if G[a] == G[b] or (G[b] == "coil" and G[a] == "alt") or a == b: continue
                    if not kap(NB[a], NB[b], 8): continue
                    v = (N[a] ^ N[b]).volume(); t0 = max(stat.get((a, b), 0), stat.get((b, a), 0)); kk = tuple(sorted((a, b)))
                    if v > t0 + 1: q = cak.setdefault(kk, [0, dy, r]); (q.__setitem__(slice(None), [round(v, 1), dy, round(float(r), 1)]) if v > q[0] else None)
                    elif t0 == 0 and v < .01:
                        d = N[a].min_gap(N[b], 8.0)
                        if abs(dy) <= 25 and d < d25.get(kk, 8): d25[kk] = round(d, 2)
                        if d < dar.get(kk, (8,))[0]: dar[kk] = (round(d, 2), dy, round(float(r), 1))
                for s, ms in SS.items():
                    if kap(NB[a], SB[s]): v = (N[a] ^ ms).volume(); (cak.__setitem__((a, s), [round(v, 1), dy, round(float(r), 1)]) if v > 1 else None)
    print("  hareketli çakışma", len(cak)); [print("   ÇAK", *a, v) for a, v in cak.items()]; [print("   dar", *a, v, "±25 içinde", d25.get(a)) for a, v in sorted(dar.items(), key=lambda x: x[1][0])[:14]]
    son[ad] = dict(statik=[[*a, round(v, 1)] for a, v in stat.items()], cakisma=[[*a, *v] for a, v in cak.items()], dar=[[*a, *v, d25.get(a)] for a, v in sorted(dar.items(), key=lambda x: x[1][0])[:20]])
json.dump(son, open("out/v13/porya/tarama.json", "w"), indent=1, ensure_ascii=False)
