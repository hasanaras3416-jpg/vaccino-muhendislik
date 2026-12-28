"""V13 üst şase (Aşama 2, Rev C, 27 Ara 2026): Ø30x2 6061-T6 boru; V12 v4 kafesinin üst düğümleri aynen (out/v4_graph.json),
ayaklar V13 alt şasesinin (src/alt_sase_v13.py, 1010 mm) üst yüzlerine oturur. Çalıştır: cad run src/ust_sase_v13.py [step]"""
import build123d as bd, numpy as np, json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import alt_sase_v13 as A
G4 = json.load(open(f"{A.KOK}/out/v4_graph.json")); Q = np.array(G4["nodes"], float); D, ET = 30.0, 2.0
GZ = A.gecis_z(838.0); Y1, Y2 = 25.0, 540.0; PD = 5.0 if A.PAD else 0.0; HD = max(PD, A.HALKA); HALKA_ET = float(os.environ.get('VACCINO_HALKA_ET', '2'))
for n_, s_ in ((71, 1), (39, 1), (72, -1), (38, -1)): Q[n_, 2] = s_ * (A.KZ + (505.0 - A.KZ) * (Q[n_, 1] - Y1) / (Y2 - Y1))   # ana halka dikmesi tek düz boru: ayak ray ekseninde, tepe V12 düğümünde (≤8 mm)
# alt şaseye basan düğümler: v4 no → (yeni nokta = yüzeydeki ayak merkezi, taşıyan profil)
AYAK = {}
for sg, ys, a, b, c, d, e, f, h, k in ((1, "sol", 17, 18, 13, 12, 4, 40, 69, 0), (-1, "sag", 22, 36, 15, 11, 5, 34, 70, 0)):
    AYAK[a] = ((1150, 25 + PD, sg * A.KZ), f"cerceve_kabin_yan_{ys}"); AYAK[b] = ((2150, 25 + HD, sg * A.KZ), f"cerceve_kabin_yan_{ys}")
    AYAK[c] = ((838, 25 + PD, sg * GZ), f"cerceve_on_gecis_{ys}"); AYAK[d] = ((760, 347, sg * 250), f"on_dikme_x760_{ys}")
    AYAK[e] = ((95, 265 + PD, sg * 250), f"on_ust_ray_{ys}"); AYAK[f] = ((2797, 315 + PD, sg * 250), f"arka_ust_ray_{ys}"); AYAK[h] = ((2150, 300, sg * 265), f"arka_dikme_x2150_{ys}")
CIKAR = tuple(tuple(sorted(x)) for x in json.loads(os.environ.get("VACCINO_UST_CIKAR", "[]")))   # 27 Ara kaptan: çaprazlar geri, V12 kafesi aynen (DEVIR/24)
ust = lambda i: Q[i][1] > 355 and i not in (11, 12, 34, 40) or i in (71, 72)
AD = {(17, 20): "A_diregi_alt_sol", (19, 22): "A_diregi_alt_sag", (20, 21): "A_diregi_ust_sol", (19, 23): "A_diregi_ust_sag", (21, 23): "on_cati_enine", (29, 31): "ana_halka_ust",
      (30, 32): "ana_halka_kemer_enine", (4, 16): "on_ray_gogus_sol", (5, 6): "on_ray_gogus_sag", (6, 16): "gogus_enine", (33, 35): "arka_ust_enine_46h_sokulur"}
def cubuklar():
    L = []
    for m in G4["members"]:
        i, j = sorted(m[:2])
        if not (ust(i) or ust(j)) or (i, j) in CIKAR: continue
        p, q = [np.array(AYAK[n][0] if n in AYAK else Q[n], float) for n in (i, j)]
        L.append(((i, j), p, q))
    # düz devam eden parçalar tek boru: ana halka dikmesi (18–71–39–32) / (36–72–38–30)
    for zin in ((18, 71, 39, 32), (30, 38, 72, 36), (21, 83, 84)):   # tavan X'inin bir kolu tam boru
        seg = [tuple(sorted(x)) for x in zip(zin[:-1], zin[1:])]; P = {k: (a, b) for k, a, b in L}
        if all(s in P for s in seg):
            nok = [np.array(AYAK[n][0] if n in AYAK else Q[n], float) for n in zin]; L = [x for x in L if x[0] not in seg]; L.append(((zin[0], zin[-1]), nok[0], nok[-1]))
    return L
DUZLEM = {n: y + PD for n, y in {17: 25, 22: 25, 18: 25, 36: 25, 13: 25, 15: 25, 4: 265, 5: 265, 40: 315, 34: 315}.items()}; DUZLEM.update({18: 25 + HD, 36: 25 + HD})        # ayak düğümü → oturduğu yatay yüzün y'si (13/15 ve 17…: çerçeve üstü; 4/5: ayak plakası üstü)
UZ0 = 5.0                                                   # ağız kesiminde düğümden öteye uzatma: 5 mm'de bütün ağızlarda boşluk < 0,8 mm; 14 mm'de 5 mm'ye varan dudak kalıyordu (araclar/v13_oturma.py)
# köşe düğümlerinde düz gönye (açıortay düzlemi) ile buluşan boru çiftleri; diğer borular bunlara ağız kesimiyle oturur
GONYE = {32: ((18, 32), (31, 32)), 31: ((31, 32), (29, 31)), 29: ((29, 31), (29, 30)), 30: ((29, 30), (30, 36)), 20: ((17, 20), (20, 21)), 19: ((19, 22), (19, 23)),
         21: ((20, 21), (21, 85)), 23: ((19, 23), (23, 84)), 85: ((21, 85), (31, 85)), 84: ((23, 84), (29, 84)), 35: ((31, 35), (35, 40)), 33: ((29, 33), (33, 34)),
         16: ((13, 16), (16, 21)), 6: ((6, 15), (6, 23))}
SIRA = [(18, 32), (30, 36), (31, 32), (29, 30), (29, 31), (17, 20), (19, 22), (20, 21), (19, 23), (21, 85), (23, 84), (31, 85), (29, 84), (13, 16), (6, 15), (16, 21), (6, 23),
        (31, 35), (29, 33), (35, 40), (33, 34), (30, 32), (6, 16), (21, 23), (21, 84)]
AD.update({(18, 32): "ana_halka_dikme_sol", (30, 36): "ana_halka_dikme_sag", (31, 32): "ana_halka_omuz_sol", (29, 30): "ana_halka_omuz_sag", (21, 85): "tavan_yan_on_sol", (23, 84): "tavan_yan_on_sag",
           (31, 85): "tavan_yan_arka_sol", (29, 84): "tavan_yan_arka_sag", (13, 16): "on_ayak_sol", (6, 15): "on_ayak_sag", (16, 21): "on_cam_yan_sol", (6, 23): "on_cam_yan_sag", (31, 35): "arka_egim_sol",
           (29, 33): "arka_egim_sag", (35, 40): "arka_ayak_sol", (33, 34): "arka_ayak_sag", (21, 84): "tavan_X_tam", (23, 83): "tavan_X_yarim_on", (83, 85): "tavan_X_yarim_arka", (12, 16): "gogus_kule_bagi_sol",
           (6, 11): "gogus_kule_bagi_sag", (16, 20): "gogus_A_bagi_sol", (6, 19): "gogus_A_bagi_sag", (30, 33): "arka_capraz_sag", (32, 35): "arka_capraz_sol", (69, 71): "halka_kule_bagi_sol", (70, 72): "halka_kule_bagi_sag"})
if os.environ.get('VACCINO_BORU_D'): D = float(os.environ['VACCINO_BORU_D'])       # yalnız FEA ağı: 30'luk profile tam teğet boru ağı bozuyor
MANSON = 45.0; FL_T, FL_R = 6.0, 32.0                      # 46h sökülür arka enine: manşon ucu düğümden 45 mm (V12'de 15 idi, kaynak yeri yoktu)
def sil(p, q, r, uz0=0.0, uz1=0.0):
    u = (q - p) / np.linalg.norm(q - p); a = p - u * uz0; h = np.linalg.norm(q - p) + uz0 + uz1
    return bd.Solid.make_cylinder(r, h, bd.Plane(origin=tuple(a), z_dir=tuple(u)))
def yarim(n, c):                                           # c'den geçen, dış normali n olan yarı uzayın dışı (atılacak taraf)
    return bd.Box(300, 300, 300, align=(bd.Align.CENTER, bd.Align.CENTER, bd.Align.MIN)).moved(bd.Plane(origin=tuple(c), z_dir=tuple(n)).location)
def kati(bilgi=False):
    dolu = []
    for p in A.profiller():
        sk = bd.make_face(bd.Polyline(*[(x[0], x[1]) for x in p.dis], close=True)); dolu.append(bd.Plane(origin=tuple(p.O), x_dir=tuple(p.u), z_dir=tuple(p.w)).location * bd.extrude(sk, amount=p.b / 2, both=True))
    kes = dolu + [pl.kati() for pl in A.plakalar()] + [k for _, k in A.talasli()]; out = []; once = {}
    C = {k: (p, q) for k, p, q in cubuklar()}; assert all(k in C for k in SIRA), [k for k in SIRA if k not in C]
    yon = lambda k, n: (lambda p, q: (p - q if k[0] == n else q - p) / np.linalg.norm(q - p))(*C[k])        # düğüme doğru birim
    kes_ = lambda bb, b: all(getattr(bb.min, c) < getattr(b.max, c) and getattr(b.min, c) < getattr(bb.max, c) for c in "XYZ")
    for k in SIRA + sorted([k for k in C if k not in SIRA], key=lambda k: -np.linalg.norm(C[k][1] - C[k][0])):
        p, q = C[k]; ek, atla, uz = [], set(), []
        for n in k:
            g = GONYE.get(n); uz.append(UZ0)
            if n in DUZLEM: ek.append(yarim(np.array([0, -1.0, 0]), np.array([(p if k[0] == n else q)[0], DUZLEM[n], (p if k[0] == n else q)[2]]))); uz[-1] = 110.0 if n in (4, 5) else 30.0
            if g and k in g:
                o = g[1] if g[0] == k else g[0]; e = yon(k, n) - yon(o, n); ek.append(yarim(e / np.linalg.norm(e), p if k[0] == n else q)); atla.add(o); uz[-1] = 60.0
        def yap(r_ic, kay=0.0):
            d = sil(p, q, D / 2, *uz)
            for y in ek: d = d - y
            d = max(d.solids(), key=lambda v: v.volume)
            if not r_ic: return d
            s = d - sil(p, q, D / 2 - (HALKA_ET if k in ((18, 32), (30, 36)) else ET) + kay, uz[0] + 1, uz[1] + 1); bb = d.bounding_box()
            for t in kes + [v for o, v in once.items() if o not in atla]:
                if s.solids() and kes_(bb, t.bounding_box()): s = s - (t if not kay else t.moved(bd.Location((kay, kay / 2, kay / 3))))
            return max(s.solids(), key=lambda v: v.volume)
        d = yap(False); m = yap(True)
        for h in (0.02, -0.02, 0.06, -0.06):
            if m.is_valid: break
            m = yap(True, h)
        assert m.is_valid, k
        once[k] = d
        if k == (33, 35):                                   # sökülür: iki manşon + dik kesimli boru + 4 flanş
            Zp = lambda a, b: bd.Box(80, 80, b - a, align=(bd.Align.CENTER, bd.Align.CENTER, bd.Align.MIN)).moved(bd.Location((p[0], p[1], a)))
            zf = abs(p[2]) - MANSON
            for sg, ys in ((1, "sol"), (-1, "sag")):
                t = max((m & Zp(*sorted((sg * zf, sg * 260)))).solids(), key=lambda v: v.volume); out.append((f"46h_manson_{ys}", t, MANSON, (33 if sg < 0 else 35, "m")))
            L2 = zf - 2 * FL_T; c0, c1 = np.array([p[0], p[1], -L2]), np.array([p[0], p[1], L2]); out.append(("46h_sokulur_boru", sil(c0, c1, D / 2) - sil(c0, c1, D / 2 - ET, 1, 1), 2 * L2, ("s", "s")))
            out[-1] = (out[-1][0], out[-1][1].solids()[0], *out[-1][2:]); continue
        out.append((AD.get(k, f"boru_{k[0]}_{k[1]}"), m, float(np.linalg.norm(q - p)), k))
    return out
def flanslar():
    """46h flanşları: Ø64×6, 2 delik Ø8,5 (r 23, 45°), 4 adet."""
    x, y = Q[33][0], Q[33][1]; zf = abs(Q[33][2]) - MANSON; L = []
    for sg in (1, -1):
        for i in (0, 1):
            z = sorted((sg * (zf - i * FL_T), sg * (zf - (i + 1) * FL_T)))[0]; f = bd.Solid.make_cylinder(FL_R, FL_T, bd.Plane(origin=(x, y, z)))
            for a in (45, 225): f = f - bd.Solid.make_cylinder(4.25, 20, bd.Plane(origin=(x + 23 * np.cos(np.radians(a)), y + 23 * np.sin(np.radians(a)), z - 5)))
            L.append((f"46h_flans_{'sol' if sg > 0 else 'sag'}_{i}", f.solids()[0]))
    return L
if __name__ == "__main__":
    K = kati(); kg = sum(s.volume for _, s, _, _ in K) * 2.7e-6; print(len(K), "boru,", round(sum(l for *_, l, _ in K) / 1000, 2), "m,", round(kg, 2), "kg")
    for a, s, l, k in K: s.label = "UST " + a; print("" if s.is_valid else "GEÇERSİZ", f"  {a:28s} {l:7.0f} mm {s.volume*2.7e-6:5.2f} kg")
    al = [s for a, s, t in A.sase()]; FL = flanslar()
    TUM = [(a, s) for a, s, *_ in K] + FL; ni = 0
    for i in range(len(TUM)):
        for j in range(i + 1, len(TUM)):
            v = TUM[i][1] & TUM[j][1]; v = v.volume if v is not None and hasattr(v, "volume") else 0
            if v > 2: ni += 1; print("ÜST İÇ İÇE", TUM[i][0], TUM[j][0], round(v, 1))
    kg += sum(f.volume for _, f in FL) * 2.7e-6; print("flanşlarla", round(kg, 2), "kg; üst içinde iç içe", ni)
    n = 0
    for a, s, *_ in K:
        for t in al:
            v = s & t; v = v.volume if v is not None and hasattr(v, "volume") else 0
            if v > 1: n += 1; print("İÇ İÇE", a, v)
    c = sum((np.array(tuple(s.center())) * s.volume for _, s, _, _ in K), np.zeros(3)) / sum(s.volume for _, s, _, _ in K); print("iç içe", n, "AM", c.round())
    A_ = A.sase(); vA = sum(s.volume for _, s, _ in A_); cA = sum((np.array(tuple(s.center())) * s.volume for _, s, _ in A_), np.zeros(3)) / vA
    json.dump(dict(ust_kg=round(kg, 2), ust_AM=c.round(1).tolist(), alt_kg=round(vA * 2.7e-6, 2), alt_profil_kg=round(sum(s.volume for _, s, t in A_ if t == "profil") * 2.7e-6, 2), alt_AM=cA.round(1).tolist(), boru=[dict(ad=a, mm=round(l), kg=round(s.volume * 2.7e-6, 3)) for a, s, l, _ in K]), open(f"{A.KOK}/out/v13/ust_sase.json", "w"), indent=1, ensure_ascii=False)
    if "step" in sys.argv: bd.export_step(bd.Compound(children=[s for _, s, _, _ in K] + [f for _, f in FL] + al, label="V13_sase"), f"{A.KOK}/out/v13/tam_sase_v13.step")
