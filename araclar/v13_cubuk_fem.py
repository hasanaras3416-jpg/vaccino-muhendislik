"""V13 alt şase (yalnız Aşama 1, üst Ø30 kafes YOK) 3B kiriş FEM'i, rijit düğüm. 27 Ara 2026. cad run araclar/v13_cubuk_fem.py
Düğümler: profil uçları + eksen yakınlıkları (≤45 mm kaçıklık rijit kol). Yük: out/v13/pivot_yukleri.json + sürücü/akü/tahrik atalet.
Ölçüt: kaynaklı 6061-T6 akma ≈105 MPa [VARSAYIM], kaynaktan uzak 240."""
import build123d, sys, json, os; sys.path.insert(0, "src")
import numpy as np, alt_sase_v13 as A
E, NU = 68900.0, 0.33; GG = E / 2 / (1 + NU); g = 9.81
P = A.profiller(); Y = json.load(open("out/v13/pivot_yukleri.json"))
seg = [(p, p.O + p.u * p.x0, p.O + p.u * p.x1) for p in P]
# bağlantı noktaları: her profil çifti için eksenler arası en yakın noktalar, uç temaslı ise bağla
def yakin(a0, a1, b0, b1):
    d1, d2, r = a1 - a0, b1 - b0, a0 - b0; a, e, f = d1 @ d1, d2 @ d2, d2 @ r; c, b = d1 @ r, d1 @ d2; den = a * e - b * b
    s = np.clip((b * f - c * e) / den, 0, 1) if den > 1e-9 * a * e else 0.5; t = np.clip((b * s + f) / e, 0, 1); s = np.clip((b * t - c) / a, 0, 1)
    return s, t, np.linalg.norm(a0 + s * d1 - b0 - t * d2)
KAT = [p.kati() for p in P]; BB = [k.bounding_box() for k in KAT]
par = [[0.0, 1.0] for _ in P]; bag = []
for i in range(len(P)):
    for j in range(i + 1, len(P)):
        if any(getattr(BB[i].min, c) > getattr(BB[j].max, c) + 6.2 or getattr(BB[j].min, c) > getattr(BB[i].max, c) + 6.2 for c in "XYZ"): continue
        if KAT[i].distance_to(KAT[j]) > (6.1 if {"x483", "x2385"} & {q for p in (P[i], P[j]) for q in p.ad.split("_") if "ust_enine" in p.ad} else 0.05): continue      # enine 6 mm iç plakaya basar
        s, t, d = yakin(seg[i][1], seg[i][2], seg[j][1], seg[j][2]); bag.append((i, s, j, t, d)); par[i].append(s); par[j].append(t)
YP = []                                                 # yük noktaları: (nokta, profil öneki)
def ekle(ad, q):
    i = next(k for k, p in enumerate(P) if p.ad == ad); p, a, b = seg[i]; s = np.clip((np.array(q) - a) @ (b - a) / ((b - a) @ (b - a)), 0, 1); par[i].append(s); return i, s, np.array(q, float)
HP = {"on": A.ON, "arka": A.AR}; YN = {}
for ys, sg in (("sol", 1), ("sag", -1)):
    m = np.array([1, 1, sg]); q = lambda ad, k: np.array(HP[ad][k]) * m
    for k in ("LF", "LR"): YN["on", k, ys] = ekle(f"cerceve_on_yan_{ys}", q("on", k)); YN["arka", k, ys] = ekle(f"cerceve_arka_yan_{ys}", q("arka", k))
    for k in ("UF", "UR", "SH_U"): YN["on", k, ys] = ekle(f"on_ust_ray_{ys}", q("on", k)); YN["arka", k, ys] = ekle(f"arka_yan_kiris_{ys}", q("arka", k))
    YN["on", "TRi", ys] = ekle("enine_x244_kremayer", (290, 87, sg * 118)); YN["arka", "TRi", ys] = ekle(f"arka_dikme_x2615_{ys}", q("arka", "TRi"))
KUT = [("surucu+koltuk", 78, [("enine_x1450_orta", (1450, 150, 120)), ("enine_x1450_orta", (1450, 150, -120)), ("enine_x1850_orta", (1850, 200, 120)), ("enine_x1850_orta", (1850, 200, -120))]),
       ("aku", 10.5, [("enine_x2565_pivot", (2565, 60, 100)), ("enine_x2565_pivot", (2565, 60, -100)), ("cerceve_arka", (2800, 60, 100)), ("cerceve_arka", (2800, 60, -100))]),
       ("motor+dif", 10, [("motor_kizagi_sol", (2385, 120, 67)), ("motor_kizagi_sag", (2385, 120, -67)), ("motor_kizagi_sol", (2565, 120, 67)), ("motor_kizagi_sag", (2565, 120, -67))]),
       ("pedal+fren", 8, [("enine_x395_pivot", (395, 60, -60)), ("enine_x525_pivot", (525, 60, -60)), ("cerceve_on", (0, 40, 0)), ("enine_x175", (175, 40, 0))]),
       ("kabuk+ust kafes", 75, [(f"cerceve_{a}", q) for ys, sg in (("sol", 1), ("sag", -1)) for a, q in ((f"on_yan_{ys}", (60, 300, sg*250)), (f"kabin_yan_{ys}", (1200, 300, sg*A.KZ)), (f"kabin_yan_{ys}", (2100, 300, sg*A.KZ)), (f"arka_yan_{ys}", (2700, 300, sg*250)))])]
KAFES = "kafes" in sys.argv; AYK = {}; UC = []
if KAFES:
    import ust_sase_v13 as U
    UC = U.cubuklar(); var = {n for k, *_ in UC for n in k}
    AYK = {n: ekle(ad, q) for n, (q, ad) in U.AYAK.items() if n in var}
    KUT = [k if k[0] != "kabuk+ust kafes" else ("alt kabuk", 24, k[2]) for k in KUT]
KN = [(ad, mk, [ekle(*q) for q in qs]) for ad, mk, qs in KUT]
# ağ
N = []; def_ = {}; EL = []
def dug(q): N.append(np.array(q)); return len(N) - 1
for i, (p, a, b) in enumerate(seg):
    ss = sorted(set(np.round(par[i] + list(np.linspace(0, 1, max(2, int(p.boy / 120)))), 6))); ss = [s for k, s in enumerate(ss) if k == 0 or s - ss[k - 1] > 0.5 / p.boy]
    ids = [dug(a + s * (b - a)) for s in ss]; def_[i] = (np.array(ss), ids); EL += [(i, ids[k], ids[k + 1]) for k in range(len(ids) - 1)]
bul = lambda i, s: def_[i][1][int(np.abs(def_[i][0] - s).argmin())]
def kes(p):
    a, b, t = p.a, p.b, getattr(p, "et", 2.0); ar = a * b - (a - 2*t) * (b - 2*t); Iw = (b * a**3 - (b-2*t) * (a-2*t)**3) / 12; Iv = (a * b**3 - (a-2*t) * (b-2*t)**3) / 12
    Am = (a - t) * (b - t); J = 4 * Am**2 * t / (2 * (a - t + b - t)); return ar, Iv, Iw, J, Am    # Iw: v yönünde eğilme, Iv: w yönünde eğilme
def rijit(M, i, j, k=1e9):                              # ceza: j, i'ye rijit bağlı
    r = N[j] - N[i]; S = np.array([[0, r[2], -r[1]], [-r[2], 0, r[0]], [r[1], -r[0], 0]]); C = np.zeros((6, 12)); C[:3, :3] = np.eye(3); C[:3, 3:6] = S; C[3:, 3:6] = np.eye(3) * 100; C[:3, 6:9] = -np.eye(3); C[3:, 9:] = -np.eye(3) * 100
    d = np.r_[6*i:6*i+6, 6*j:6*j+6]; M[np.ix_(d, d)] += k * C.T @ C
nn = len(N); KM = np.zeros((6*nn, 6*nn)); SAK = []
for i, n0, n1 in EL:
    p = P[i]; L = np.linalg.norm(N[n1] - N[n0]); ar, Iv, Iw, J, Am = kes(p); k = np.zeros((12, 12))
    for a, b, v in ((0, 6, E*ar/L), (3, 9, GG*J/L)): k[a, a] += v; k[b, b] += v; k[a, b] -= v; k[b, a] -= v
    for (d1, r1, d2, r2), I, sgn in (((1, 5, 7, 11), Iw, 1), ((2, 4, 8, 10), Iv, -1)):
        q = E * I / L**3; B = q * np.array([[12, 6*L*sgn, -12, 6*L*sgn], [6*L*sgn, 4*L*L, -6*L*sgn, 2*L*L], [-12, -6*L*sgn, 12, -6*L*sgn], [6*L*sgn, 2*L*L, -6*L*sgn, 4*L*L]]); ix = [d1, r1, d2, r2]; k[np.ix_(ix, ix)] += B
    R = np.array([p.u, p.v, p.w]); T = np.kron(np.eye(4), R); d = np.r_[6*n0:6*n0+6, 6*n1:6*n1+6]; KM[np.ix_(d, d)] += T.T @ k @ T; SAK.append((i, n0, n1, k, T, d, (ar, Iv, Iw, J, Am)))
for i, s, j, t, d in bag: rijit(KM, bul(i, s), bul(j, t))
KAF = []; UN = {}
if KAFES:
    for (i, j), p, q in UC:
        for n, r in ((i, p), (j, q)):
            if n not in UN: UN[n] = None
    n00 = nn
    for n in UN: UN[n] = dug(next(p if x[0] == n else q for x, p, q in UC if n in x))
    # ana halka tek boru: ara düğümler (71, 39 / 72, 38)
    CB = []
    for (i, j), p, q in UC:
        ara_ = sorted([m for m in UN if m not in (i, j) and np.linalg.norm(np.cross(N[UN[m]] - p, q - p)) / np.linalg.norm(q - p) < 1 and 0 < (N[UN[m]] - p) @ (q - p) < (q - p) @ (q - p)] , key=lambda m: (N[UN[m]] - p) @ (q - p)); z = [i, *ara_, j]; CB += list(zip(z[:-1], z[1:]))
    Kb = np.zeros((6*len(N), 6*len(N))); Kb[:6*nn, :6*nn] = KM; KM = Kb; nn = len(N)
    ar = np.pi/4*(30**2-26**2); I0 = np.pi/64*(30**4-26**4)
    for i, j in CB:
        a, b = N[UN[i]], N[UN[j]]; L = np.linalg.norm(b-a); u = (b-a)/L; h = np.array([0, 1., 0]) if abs(u[1]) < .9 else np.array([1., 0, 0]); w = np.cross(u, h); w /= np.linalg.norm(w); v = np.cross(w, u); k = np.zeros((12, 12))
        for p0, p1, val in ((0, 6, E*ar/L), (3, 9, GG*2*I0/L)): k[p0, p0] += val; k[p1, p1] += val; k[p0, p1] -= val; k[p1, p0] -= val
        for ix, sgn in (([1, 5, 7, 11], 1), ([2, 4, 8, 10], -1)): k[np.ix_(ix, ix)] += E*I0/L**3 * np.array([[12, 6*L*sgn, -12, 6*L*sgn], [6*L*sgn, 4*L*L, -6*L*sgn, 2*L*L], [-12, -6*L*sgn, 12, -6*L*sgn], [6*L*sgn, 2*L*L, -6*L*sgn, 4*L*L]])
        T = np.kron(np.eye(4), np.array([u, v, w])); d = np.r_[6*UN[i]:6*UN[i]+6, 6*UN[j]:6*UN[j]+6]; KM[np.ix_(d, d)] += T.T @ k @ T; KAF.append((UN[i], UN[j], k, T, d, ar, I0, f"UST_{i}_{j}"))
    for n, y in AYK.items(): rijit(KM, bul(*y[:2]), UN[n])
def coz(F):
    # serbest gövde: 6 rijit hareketi yumuşak yay (toprak) ile tut; yük dengeli olduğu için etkisiz
    K = KM.copy(); K[np.diag_indices(6*nn)] += 1e-3; U = np.linalg.solve(K, F); return U
def kuvvet(F, yer, f):
    i, s, q = yer; n = bul(i, s); f = np.array(f, float); F[6*n:6*n+3] += f; F[6*n+3:6*n+6] += np.cross(q - N[n], f)
def denge(F):                                           # kalan bileşke: tüm düğümlere yayılı atalet (şase öz kütlesi)
    X0 = np.array(N); c = X0.mean(0); f = F.reshape(-1, 6); Ft = f[:, :3].sum(0); Mt = (np.cross(X0 - c, f[:, :3]) + f[:, 3:]).sum(0)
    r = X0 - c; I = sum((q @ q) * np.eye(3) - np.outer(q, q) for q in r); w = np.linalg.solve(I, Mt); f[:, :3] -= Ft / nn + np.cross(np.tile(w, (nn, 1)), r); return Ft, Mt
def gerilme(U):
    out = []
    for i, n0, n1, k, T, d, (ar, Iv, Iw, J, Am) in SAK:
        f = k @ (T @ U[d]); p = P[i]
        for n, h in ((n0, f[:6]), (n1, f[6:])):
            sg = abs(h[0]) / ar + abs(h[5]) * p.a / 2 / Iw + abs(h[4]) * p.b / 2 / Iv; ta = abs(h[3]) / (2 * Am * getattr(p, "et", 2.0)) + np.hypot(h[1], h[2]) / (ar / 2)
            out.append((np.sqrt(sg**2 + 3 * ta**2), p.ad, N[n].round(0).tolist()))
    for i, j, k, T, d, ar, I0, adk in KAF:
        f = k @ (T @ U[d])
        for n, h in ((i, f[:6]), (j, f[6:])): out.append((abs(h[0])/ar + np.hypot(h[4], h[5])*15/I0, adk, N[n].round(0).tolist()))
    return sorted(out, key=lambda x: -x[0])
def ic_kuvvet(U):                                       # alt model (v13_alt_model.py) için: eleman uçları + küresel uç kuvvetleri
    L = [(P[i].ad, n0, n1, T.T @ (k @ (T @ U[d]))) for i, n0, n1, k, T, d, _ in SAK] + [(a, i, j, T.T @ (k @ (T @ U[d]))) for i, j, k, T, d, _, _, a in KAF]
    return [dict(ad=a, p0=N[i].round(3).tolist(), p1=N[j].round(3).tolist(), f=f.round(3).tolist()) for a, i, j, f in L]
durum = {"3g_cukur": (3, 0, 0), "3g_cukur+0.8g_fren": (3, .8, 0), "1.2g_viraj": (1, 0, 1.2)}; son = {}
for dn, (gy, gx, gz) in durum.items():
    F = np.zeros(6 * nn)
    for ad in ("on", "arka"):
        for ys, sg in (("sol", 1), ("sag", -1)):
            key = f"{ad}|{dn}" if gz == 0 else f"{ad}|1.2g_viraj_{'dis' if sg > 0 else 'ic'}"
            for k, v in Y[key].items(): kuvvet(F, YN[ad, k, ys], np.array(v) * [1, 1, sg])
    for ad, m, yer in KN:
        for y in yer: kuvvet(F, y, np.array([-gx, -gy, gz]) * m * g / len(yer))
    if KAFES:                                             # üst kabuk + camlar 42 kg + boru öz kütlesi 9 kg, üst düğümlere
        ud = [UN[n] for n in UN if n not in U.AYAK]
        for n in ud: F[6*n:6*n+3] += np.array([-gx, -gy, gz]) * 51 * g / len(ud)
    Ft, Mt = denge(F); U_d = coz(F); r = gerilme(U_d); gor = {}; IC = globals().setdefault('IC', {}); IC[dn] = ic_kuvvet(U_d)
    for s, a, q in r: gor.setdefault(a, (round(float(s), 1), q))
    print("==", dn, "dengesiz kalan N", Ft.round(0), "Nm", (Mt / 1e3).round(0)); [print("  ", a, *v) for a, v in list(gor.items())[:9]]; son[dn] = {a: v for a, v in list(gor.items())}
if KAFES:                                                # Madde 26d: 700 N, devrilme korumasının tepe düğümlerine her yönde; pivotlar mesnetli
    KS = KM.copy()
    for ad in ("on", "arka"):
        for ys in ("sol", "sag"):
            for k in ("LF", "LR"): n = bul(*YN[ad, k, ys][:2]); KS[range(6*n, 6*n+3), range(6*n, 6*n+3)] += 1e7
    
    import scipy.sparse.csgraph as cg
    kom = cg.connected_components(np.abs(KM[::6, ::6]) + np.abs(KM[1::6, 1::6]) > 0)[1]; print('bileşen', np.bincount(kom), [N[i].round().tolist() for i in range(nn) if kom[i] != np.bincount(kom).argmax()][:6]); print('sıfır köşegen', [(i//6, N[i//6].round().tolist()) for i in np.where(np.diag(KS) == 0)[0]][:5])
    KS[np.diag_indices(6*nn)] += 1e-3; KI = np.linalg.inv(KS); en = (0,)
    for n in (31, 32, 21, 85, 20, 16):
        if n not in UN: continue
        for y in np.r_[np.eye(3), -np.eye(3)]:
            F = np.zeros(6*nn); F[6*UN[n]:6*UN[n]+3] = 700 * y; U_ = KI @ F; r = gerilme(U_)[0]; IC[f"700N_{n}_{'xyz'[int(np.abs(y).argmax())]}{'+' if y.sum() > 0 else '-'}"] = ic_kuvvet(U_); en = max(en, (round(float(r[0]), 1), r[1], f"düğüm {n} yön {y.astype(int).tolist()}", f"sehim {np.abs(U_[6*UN[n]:6*UN[n]+3]).max():.2f} mm"), key=lambda x: x[0])
    print("== 700 N (26d)", *en); son["700N"] = en
# burulma rijitliği: arka LF/LR sabit benzeri → öne ±, dengeli çift
F = np.zeros(6*nn); q = 1000.0
for ad, s0 in (("on", 1), ("arka", -1)):
    for ys, sg in (("sol", 1), ("sag", -1)): kuvvet(F, YN[ad, "LF", ys], [0, s0*sg*q/2, 0]); kuvvet(F, YN[ad, "LR", ys], [0, s0*sg*q/2, 0])
U = coz(F); al = lambda ad: np.mean([(U[6*bul(*YN[ad, k, "sol"][:2])+1] - U[6*bul(*YN[ad, k, "sag"][:2])+1]) / 500 for k in ("LF", "LR")])
Tq = q * 564 / 1000; kt = Tq / abs(np.degrees(al("on") - al("arka"))); print("burulma rijitliği", round(kt), "N·m/°", "kafesli" if KAF else "kafessiz"); son["burulma_Nm_derece"] = round(float(kt))
if not (os.environ.get("VACCINO_UST_CIKAR") or os.environ.get("VACCINO_CAM_T")): json.dump(son, open("out/v13/cubuk_fem"+A.EK+("_kafes" if KAF else "")+".json", "w"), indent=1, ensure_ascii=False)
if KAF: json.dump(IC, open("out/v13/cubuk_ic_kuvvet.json", "w"))
