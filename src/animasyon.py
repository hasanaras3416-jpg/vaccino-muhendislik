"""Vaccino alt takım animasyonu (GLB): yaylanma (çukur/tümsek), yalpa (roll), direksiyon, teker dönüşü, arka aks milleri.
Parça pozları animasyon için ayrıca uydurulmuyor: src/suspansiyon.py kinematik çözücüsünden (salıncak açıları, porya dönüşü,
rot boyu sabit) her 0,1 sn'de hesaplanıp glTF kanallarına yazılıyor. Ekran çerçevesi: araç Y-yukarı → Z-yukarı (X ekseni +90°).
VARSAYIM: direksiyon kilitten kilide 1 tur (kremayer ±48 mm ↔ simit ±180°). Amortisör gövdesi/mili ayrı, yay görseli sabit boy."""
import sys, json
from pathlib import Path
import numpy as np
import build123d as bd
from cad import model
from cad.build123d import animation
sys.path.insert(0, str(Path(__file__).parent))
import suspansiyon as KS, suspansiyon_cad as SC, gobek as GB, tahrik as TH, sase_konfig, ic_donanim as ID

HP = json.loads((Path(__file__).parent.parent / "out" / "susp_kinematik.json").read_text())
KOSE = {ad: KS.Kose(HP[ad]["hardpoint"], ad) for ad in ("on", "arka")}
H = {ad: {k: np.array(v, float) for k, v in HP[ad]["hardpoint"].items()} for ad in ("on", "arka")}
RX = np.array([[1, 0, 0], [0, 0, -1], [0, 1, 0]], float)      # bd.rotate(Axis.X, 90)
S = np.diag([1.0, 1.0, -1.0])
RACK_MAX, SURE, DT = 48.0, 14.0, 0.05
import tahrik_detay as TD
PI_IC, PO_DIS = np.array([2475.0, 115.0, TD.Z_IC]), np.array([2475.0, 115.0, TD.Z_DIS])   # Rev C: gerçek kardan merkezleri (136 / 385)

def rm(axis, ang): return KS.rot_mat(np.asarray(axis, float), ang)
def rz(ang): c, s = np.cos(ang), np.sin(ang); return np.array([[c, -s, 0], [s, c, 0], [0, 0, 1.0]])

def quat(M):
    t = np.trace(M)
    if t > 0:
        s = np.sqrt(t + 1) * 2; w = s / 4; x = (M[2, 1] - M[1, 2]) / s; y = (M[0, 2] - M[2, 0]) / s; z = (M[1, 0] - M[0, 1]) / s
    else:
        i = int(np.argmax(np.diag(M)))
        if i == 0:
            s = np.sqrt(1 + M[0, 0] - M[1, 1] - M[2, 2]) * 2; x = s / 4; y = (M[0, 1] + M[1, 0]) / s; z = (M[0, 2] + M[2, 0]) / s; w = (M[2, 1] - M[1, 2]) / s
        elif i == 1:
            s = np.sqrt(1 + M[1, 1] - M[0, 0] - M[2, 2]) * 2; y = s / 4; x = (M[0, 1] + M[1, 0]) / s; z = (M[1, 2] + M[2, 1]) / s; w = (M[0, 2] - M[2, 0]) / s
        else:
            s = np.sqrt(1 + M[2, 2] - M[0, 0] - M[1, 1]) * 2; z = s / 4; x = (M[0, 2] + M[2, 0]) / s; y = (M[1, 2] + M[2, 1]) / s; w = (M[1, 0] - M[0, 1]) / s
    q = np.array([x, y, z, w]); q /= np.linalg.norm(q); return q

# ---------------- senaryo
def ease(a, b, u): u = min(max(u, 0), 1); return a + (b - a) * (1 - np.cos(np.pi * u)) / 2
def anahtar(t, keys):
    for (t0, v0), (t1, v1) in zip(keys, keys[1:]):
        if t0 <= t <= t1: return np.array(ease(np.array(v0, float), np.array(v1, float), (t - t0) / (t1 - t0)))
    return np.array(keys[-1][1], float)
# (yaylanma sol, sağ) [mm, + = teker yukarı], kremayer [mm]
YAY = [(0, (0, 0)), (1, (0, 0)), (2.5, (20, 20)), (4.5, (-25, -25)), (5.5, (0, 0)), (7, (20, -20)), (8.5, (-20, 20)), (9.5, (0, 0)), (SURE, (0, 0))]
KRM = [(0, 0), (9.5, 0), (11, RACK_MAX), (12.5, -RACK_MAX), (13.5, 0), (SURE, 0)]
def durum(t):
    dy = anahtar(t, YAY); rk = float(anahtar(t, KRM)); fi = 2 * np.pi * 0.35 * t
    return dy, rk, fi

# ---------------- bir köşenin parça dönüşümleri (sol köşe çerçevesinde)
def kose_poz(ad, dy, rack, fi):
    k, h = KOSE[ad], H[ad]
    al = k.alfa_for(dy, rack); p = k.poz(al, rack)
    LBJ, R = p["LBJ"], p["R"]
    beta = KS.kok(lambda b: np.linalg.norm(KS.rot(h["UBJ"], h["UF"], h["UR"], b) - LBJ) - k.d_kp, 0.6)
    T = lambda q: LBJ + R @ (q - h["LBJ"])
    out = {}
    M = rm(h["LR"] - h["LF"], al); out["alt"] = (M, h["LF"] - M @ h["LF"])
    M = rm(h["UR"] - h["UF"], beta); out["ust"] = (M, h["UF"] - M @ h["UF"])
    out["dik"] = (R, LBJ - R @ h["LBJ"])
    Rs = rm([0, 0, 1], fi); out["don"] = (R @ Rs, LBJ + R @ (h["WC"] - Rs @ h["WC"] - h["LBJ"]))   # p → T(WC + Rs(p − WC))
    SL = KS.rot(h["SH_L"], h["LF"], h["LR"], al); A = KS.align(h["SH_L"] - h["SH_U"], SL - h["SH_U"])
    out["yay_govde"] = (A, h["SH_U"] - A @ h["SH_U"]); out["yay_mil"] = (A, SL - A @ h["SH_L"])
    TRi = h["TRi"] + [0, 0, rack]; TRo = T(h["TRo"]); A = KS.align(h["TRo"] - h["TRi"], TRo - TRi)
    out["rot"] = (A, TRi - A @ h["TRi"])
    if ad == "arka":
        # Rev C mil zinciri: iç (diferansiyel ekseninde döner), ara mil (iç mafsaldan dış mafsala yönelir),
        # kovan + dış mafsal (dış mafsal merkezine bağlı; teleskop boyu kendiliğinden değişir); dış saplama "don" ile
        Rs = rm([0, 0, 1], fi)
        out["aks_ic"] = (Rs, PI_IC - Rs @ PI_IC)
        A = KS.align(PO_DIS - PI_IC, T(PO_DIS) - PI_IC) @ Rs
        out["aks"] = (A, PI_IC - A @ PI_IC)
        out["aks_dis"] = (A, T(PO_DIS) - A @ PO_DIS)
    return out

def ekran(M, c, sag):
    if sag: M, c = S @ M @ S, S @ c
    return RX @ M @ RX.T, RX @ c

# ---------------- parçalar
def ekrana(s):
    s2 = s.rotate(bd.Axis.X, 90); s2.label = s.label; s2.color = s.color; return s2

def kose_gruplari(ad, side):
    tag = f"{ad}_{'sol' if side > 0 else 'sag'}"; h = {k: KS_mirror(v, side) for k, v in H[ad].items()}
    c = SC.corner(ad, side, teker=False)
    bul = lambda *on: [x for x in c if (x.label or "").startswith(on)][0]
    alt, ust, rot, ubr = bul("alt_salincak"), bul("ust_salincak"), bul("rot", "toe_kolu"), bul("amortisor_ust_braketi")
    _, yay, gov, mil = SC.coilover(h["SH_U"], h["SH_L"], ayri=True)
    gov.color = "#dc2626"; mil.color = "#9ca3af"; yay.color = "#111827"
    sabit = [ubr] + [x for x in c if (x.label or "").startswith(("salincak_kulagi", "civata_M10x70", "civata_M12x80", "salincak_burcu", "civata_M10x50_amortisor_ust", "toe_kulagi", "civata_M10x45_toe"))]
    alt_civata = [x for x in c if (x.label or "").startswith("civata_M10x50_amortisor_alt")]
    dik = [GB.porya(ad), GB.kaliper(ad), GB.rulman(ad)]
    don = [GB.gobek_flansi(ad), GB.disk_tasiyici(ad), GB.disk(ad), GB.kollu_merkez(ad), GB.jant_vidalari(ad), GB.jant(ad), GB.lastik(ad)] + ([GB.kilit_somunu(ad)] if ad == "on" else [])
    if side < 0:
        def ay(s): m = s.mirror(bd.Plane.XY); m.color = s.color; m.label = s.label; return m
        dik = [ay(s) for s in dik]; don = [ay(s) for s in don]
    g = {"alt": [alt] + alt_civata, "ust": [ust], "yay_govde": [gov, yay], "yay_mil": [mil], "rot": [rot], "dik": dik, "don": don, "sabit": sabit}
    if ad == "arka":
        mz = {x.label.rsplit("_", 1)[0]: x for x in TD.mil_zinciri("sol" if side > 0 else "sag")}
        g["aks_ic"] = [mz["P4_ic_saplama"], mz["P5_kardan_ic"], mz["P10_kardan_korugu_ic"]]
        g["aks"] = [mz["P6_kayar_ara_mil"]]
        g["aks_dis"] = [mz["P7_kayar_kovan"], mz["P5_kardan_dis"], mz["P10_kardan_korugu_dis"]]
        don_ek = [mz["P8_dis_saplama"], mz["P9_tacli_somun_M20x1.5"], mz["P13_pim_D6x14_x3"]]
        if side > 0: g["don"] = g["don"] + don_ek
        else: g["don"] = g["don"] + don_ek
    out = []
    for k, ps in g.items():
        ch = []
        for i, s in enumerate(ps):
            s2 = ekrana(s); s2.label = f"{k}_{i}"; ch.append(s2)
        out.append(bd.Compound(children=ch, label=f"{tag}_{k}"))
    return out

def KS_mirror(v, side): v = np.array(v, float); v[2] *= side; return v

def statik():
    p = [ekrana(c) for c in sase_konfig.kur(True).children]
    sabit_tahrik = [TH.birim(), TD.motor_kelepcesi()]
    for t_ in ("sol", "sag"):
        sabit_tahrik += [TD.plaka(t_)] + TD.kulaklar(t_) + [x for x in TD.mil_zinciri(t_) if x.label.startswith("P11_")]
    p += [ekrana(s) for s in sabit_tahrik]
    import direksiyon as DR
    gov = SC.cyl([350.0, 91.0, -230.0], [350.0, 91.0, 230.0], 22.0); gov.label = "kremayer_govdesi"; gov.color = "#475569"
    p += [ekrana(s) for s in [gov, DR.pinyon_govdesi(), DR.kolon_yatagi()] + DR.kremayer_ayaklari()]
    return bd.Compound(children=p, label="sase_ve_tahrik")

def kremayer_cubugu():
    h = H["on"]; s = SC.cyl([350.0, 91.0, -h["TRi"][2]], [350.0, 91.0, h["TRi"][2]], 10.0); s.label = "kremayer_cubugu"; s.color = "#9ca3af"; return s

def direksiyon():
    import direksiyon as DR
    p = [ekrana(s) for s in ID.cad_parcalar() if s.label in ("direksiyon_kolonu", "direksiyon_simidi")] + [ekrana(DR.kardan()), ekrana(DR.cabuk_sokme_gobegi())]
    return bd.Compound(children=p, label="direksiyon_simit_kolon")

def _animasyon(durum_f, sure, ad_anim):
    parts = [statik(), direksiyon(), bd.Compound(children=[ekrana(kremayer_cubugu())], label="kremayer")]
    for ad in ("on", "arka"):
        for side in (1, -1): parts += kose_gruplari(ad, side)
    asm = bd.Compound(children=parts, label="vaccino_alt_takim")
    an = animation(asm, ad_anim, duration=sure)
    ts = np.round(np.arange(0, sure + 1e-9, DT), 3)
    keys = {}
    pivotlar = {}
    def koy(ad_, t, M, c, q=None):
        """q: ekran çerçevesinde dönme merkezi. glTF: x' = R(x − q) + q + öteleme → öteleme = M q + c − q.
        Merkezin gerçek dönme noktası olması, anahtar kareler arası ara değerlemede eksen kaymasını (titremeyi) önler."""
        q = np.zeros(3) if q is None else np.asarray(q, float)
        pivotlar[ad_] = q; keys.setdefault(ad_, []).append((t, M, M @ q + c - q))
    PIV = {"alt": "LF", "ust": "UF", "rot": "TRi", "yay_govde": "SH_U", "yay_mil": "SH_L", "dik": "WC", "don": "WC"}
    def pivot(ad, grp, side):
        if grp in PIV: p = H[ad][PIV[grp]].copy()
        elif grp in ("aks_ic", "aks"): p = PI_IC.copy()
        elif grp == "aks_dis": p = PO_DIS.copy()
        else: p = np.zeros(3)
        if side < 0: p = S @ p
        return RX @ p
    kol_a, kol_b = np.array(ID.p3(ID.KOLON_ALT)), np.array(ID.p3(ID.SIMIT))
    for t in ts:
        dy, rk, fi = durum_f(t)
        for ad in ("on", "arka"):
            for side, dyy in ((1, dy[0]), (-1, dy[1])):
                rack = (rk if side > 0 else -rk) if ad == "on" else 0.0
                for grp, (M, c) in kose_poz(ad, dyy, rack, fi).items():
                    koy(f"{ad}_{'sol' if side > 0 else 'sag'}_{grp}", t, *ekran(M, c, side < 0), q=pivot(ad, grp, side))
        koy("kremayer", t, *ekran(np.eye(3), np.array([0, 0, rk]), False))
        M = rm(kol_b - kol_a, np.radians(rk / RACK_MAX * 180)); koy("direksiyon_simit_kolon", t, *ekran(M, kol_a - M @ kol_a, False), q=RX @ kol_a)
    for ad_, rows in keys.items():
        qs = []
        for t, M, c in rows:                                    # kuaterniyon işaret sürekliliği (slerp kısa yoldan)
            q_ = quat(M)
            if qs and np.dot(qs[-1][1], q_) < 0: q_ = -q_
            qs.append((t, q_))
        an.channel(ad_, path="rotation", keys=[(t, tuple(q_)) for t, q_ in qs], about=tuple(pivotlar[ad_]), interpolation="LINEAR")
        an.channel(ad_, path="translation", keys=[(t, tuple(c)) for t, M, c in rows], interpolation="LINEAR")
    return asm

@model
def alt_takim_animasyonu():
    return _animasyon(durum, SURE, "alt_takim")

# Dönüş animasyonu (Rev C): direksiyon + süspansiyon birlikte; tekerler dönerken
DON_SURE = 16.0
DON_KRM = [(0, 0), (1, 0), (3, RACK_MAX), (4, RACK_MAX), (6, -RACK_MAX), (7, -RACK_MAX), (8.5, 0), (9.5, 0),
           (10.5, RACK_MAX * 0.6), (11.5, -RACK_MAX * 0.6), (12.5, RACK_MAX * 0.6), (13.5, -RACK_MAX * 0.6), (14.5, 0), (DON_SURE, 0)]
DON_YAY = [(0, (0, 0)), (3, (0, 0)), (3.5, (20, 20)), (4.0, (-25, -25)), (4.5, (0, 0)), (6.0, (0, 0)), (6.5, (20, -20)), (7.0, (-20, 20)),
           (7.5, (0, 0)), (10.5, (0, 0)), (11.5, (12, -12)), (12.5, (-12, 12)), (13.5, (12, -12)), (14.5, (0, 0)), (DON_SURE, (0, 0))]
def durum_donus(t):
    return anahtar(t, DON_YAY), float(anahtar(t, DON_KRM)), 2 * np.pi * 0.5 * t

@model
def donus_animasyonu():
    return _animasyon(durum_donus, DON_SURE, "donus")

def kare(t):
    """Animasyonun t anındaki duruşu, statik model olarak (görsel ve çakışma kontrolü için)."""
    dy, rk, fi = durum(t); parts = [statik()]
    def tasi(comp, M, c):
        U_, _, V_ = np.linalg.svd(M); M = U_ @ V_
        L = bd.Location(bd.Plane(origin=tuple(c), x_dir=tuple(M[:, 0]), z_dir=tuple(M[:, 2])))
        out = []
        for ch in comp.children:
            m = ch.moved(L); m.label = ch.label; m.color = ch.color; out.append(m)
        return bd.Compound(children=out, label=comp.label)
    kol_a, kol_b = np.array(ID.p3(ID.KOLON_ALT)), np.array(ID.p3(ID.SIMIT))
    M = rm(kol_b - kol_a, np.radians(rk / RACK_MAX * 180)); parts.append(tasi(direksiyon(), *ekran(M, kol_a - M @ kol_a, False)))
    parts.append(tasi(bd.Compound(children=[ekrana(kremayer_cubugu())], label="kremayer"), *ekran(np.eye(3), np.array([0, 0, rk]), False)))
    for ad in ("on", "arka"):
        for side, dyy in ((1, dy[0]), (-1, dy[1])):
            rack = (rk if side > 0 else -rk) if ad == "on" else 0.0
            P = kose_poz(ad, dyy, rack, fi)
            for g in kose_gruplari(ad, side):
                anahtar_ = g.label.split("_", 2)[2]
                parts.append(g if anahtar_ == "sabit" else tasi(g, *ekran(*P[anahtar_], side < 0)))
    return bd.Compound(children=parts, label=f"kare_{t:g}")

@model
def alt_takim_kare_tumsek():
    return kare(2.5)

@model
def alt_takim_kare_bosalma():
    return kare(4.5)

@model
def alt_takim_kare_tam_kilit():
    return kare(11.0)

if __name__ == "__main__":
    h = alt_takim_animasyonu(); print("anim", h.id)
    h2 = donus_animasyonu(); print("donus", h2.id)
    for f in (alt_takim_kare_tumsek, alt_takim_kare_bosalma, alt_takim_kare_tam_kilit): print(f.__name__, f().id)
