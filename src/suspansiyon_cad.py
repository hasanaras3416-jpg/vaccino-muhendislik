"""Vaccino süspansiyon CAD: çift salıncak (E355 Ø25×2.5 alt bacak + Ø20×2 ara bağ, Ø20×2 üst), DNM RCP2S 190×51 temsili
coilover, rot/toe kolları, merkez girişli kremayer, 16" teker (referans). Göbek/porya çizilmedi (sonraki adım).
Hardpointler out/susp_kinematik.json'dan; sağ taraf z aynası."""
import json
from pathlib import Path
import numpy as np
import build123d as bd
from cad import model

ROOT = Path(__file__).parent.parent
D = json.loads((ROOT / "out" / "susp_kinematik.json").read_text())

def cyl(a, b, r, ri=0.0):
    a, b = np.asarray(a, float), np.asarray(b, float); d = b - a; L = float(np.linalg.norm(d))
    pl = bd.Plane(origin=tuple(a), z_dir=tuple(d / L)); s = bd.Solid.make_cylinder(r, L, pl)
    return s - bd.Solid.make_cylinder(ri, L, pl) if ri > 0 else s

def housing(p, axis, r=15, L=24):
    p = np.asarray(p, float); axis = np.asarray(axis, float) / np.linalg.norm(axis)
    return cyl(p - axis * L / 2, p + axis * L / 2, r)

def goz_ekseni(a, b):
    """12 Ara B2 (kaptan onayı): coilover göz cıvatası coilover eksenine dik; x'in coilover eksenine dik düzlemdeki izdüşümü
    (araclar/mafsal_aci.py dik_en_yakin ile aynı). Statik göz eğimi ön 6° → 0,5°, arka 17° → 1,4°."""
    u = np.asarray(b, float) - np.asarray(a, float); u /= np.linalg.norm(u)
    e = np.array([1.0, 0, 0]) - u[0] * u; return e / np.linalg.norm(e)

def x_den_e(s, p, e):
    """x eksenine göre kurulmuş katıyı, p'den geçen eksen etrafında döndürüp x'i e'ye getirir."""
    x = np.array([1.0, 0, 0]); n = np.cross(x, e); sn = np.linalg.norm(n)
    if sn < 1e-9: return s
    ang = float(np.degrees(np.arctan2(sn, float(np.dot(x, e)))))
    return s.rotate(bd.Axis(tuple(map(float, p)), tuple(map(float, n / sn))), ang)

def rot_burc_civata(re, g2=14.0, tp=8.0, b2=7.0):
    """B1: rot başı gözü (TRo) çift kesme: iki yüksek açılı ara burç (iç bilezikten çatal plakasına, konik Ø17→Ø12) + M10 cıvata (eksen y).
    g2: çatal yarı aralığı, tp: plaka, b2: iç bilezik yarı genişliği [VARSAYIM, SIKAC 10 M]."""
    re = np.asarray(re, float); Y = np.array([0, 1.0, 0])
    burc = None
    for sg in (-1, 1):
        a_, b_ = re + Y * sg * b2, re + Y * sg * g2
        k = bd.Solid.make_cone(8.5, 6.0, g2 - b2, bd.Plane(origin=tuple(b_), z_dir=tuple(-Y * sg))) - cyl(a_ - Y * sg, b_ + Y * sg, 5.1)
        burc = k if burc is None else burc + k
    return burc, civata_takimi(re, -Y, g2 + tp, g2 + tp)

def rot_basi(re, govde_ekseni):
    """SIKAC 10 M (14 Ara kaptan onayı; sol eşi SILKAC 10 M) — katalog ölçüleri okunamadı, [VARSAYIM ölçüler], 13° eğim teyitsiz (DEVIR/15 §1): gövde gözü (r12 × 13) küresel yuvalı (r9,5) + iç bilezik (küre r9, 14 geniş, Ø10,2 delik).
    Gövde rotla, iç bilezik cıvatayla (porya) döner; aradaki açı ara burçlarla ≥13° serbest."""
    re = np.asarray(re, float); Y = np.array([0, 1.0, 0])
    kure = lambda r: bd.Solid.make_sphere(r).moved(bd.Location(tuple(re)))
    goz = housing(re, govde_ekseni, 12, 13) - kure(9.5)
    ic = (kure(9.0) & cyl(re - Y * 7, re + Y * 7, 10)) - cyl(re - Y * 8, re + Y * 8, 5.1)
    return goz, ic

def mirror(p, side):
    p = np.array(p, float); p[2] *= side; return p

def catal(eye, arm_from, gap=13.0, tab_t=5.0, r=15.0):
    """Salıncak ucu çatalı: porya gözünü (x ekseni) iki taraftan saran plakalar + M10 cıvata.
    eye: göz merkezi; arm_from: kolların geldiği yön için referans nokta (sadece görsel bağ)."""
    # 12 Ara düzeltmesi: köprü göz merkezinden 17 mm'de başlıyor, plakalar r 15 → 2 mm boşluk; çatal ayrı katı (Compound) olarak
    # dönüyor, salıncağa eklenince boolean bozuluyordu (önde salıncak boruları kayboluyor, arkada çatal havada kalıyordu).
    # Plakalar köprüye doğru uzatıldı (kapsül), parça tek katı döner.
    eye = np.asarray(eye, float); parts = None
    v = np.asarray(arm_from, float) - eye; v[0] = 0; v /= np.linalg.norm(v)
    for sx in (-1, 1):
        x = eye[0] + sx * (gap / 2 + tab_t / 2)
        a, b = np.array([x - tab_t / 2, eye[1], eye[2]]), np.array([x + tab_t / 2, eye[1], eye[2]])
        tab = cyl(a, b, r) + cyl(a + v * 24, b + v * 24, 10.0)
        tab = tab + _serit(a, b, v, 24.0, 10.0)
        parts = tab if parts is None else parts + tab
    bolt = cyl(eye - [gap / 2 + tab_t + 4, 0, 0], eye + [gap / 2 + tab_t + 4, 0, 0], 5.0)
    kopru = cyl(eye + v * 17, eye + v * 30, 10)            # göz (r16) dışından başlar; plaka uzantılarıyla kaynaşır
    out = parts + bolt + kopru
    ss = out.solids()
    if len(ss) > 1:                                         # güvenlik: tek katı değilse tek tek kaynaştır
        out = ss[0]
        for x_ in ss[1:]: out = out.fuse(x_)
    return out

def _serit(a, b, v, L, w):
    """a→b (plaka kalınlığı ekseni) kesitli, v yönünde L uzunlukta, w yarı genişlikte dikdörtgen şerit (kapsülün gövdesi)."""
    t = float(np.linalg.norm(b - a)); n = (b - a) / t; m = np.cross(n, v); m /= np.linalg.norm(m)
    pl = bd.Plane(origin=tuple(map(float, a)), x_dir=tuple(map(float, v)), z_dir=tuple(map(float, n)))
    return bd.extrude(pl * bd.Rectangle(L, 2 * w, align=(bd.Align.MIN, bd.Align.CENTER)), t).solid()

# ---------------- bağlantı elemanları ve detay yardımcıları (v2, 2 Ara 2026)
# 23 Ara 2026: Fiat 124 burcu denendi, sert noktalara sığmadı (pivot–şase dikmesi 32 mm); kaptan kararı D: GE 10 E kalır (DEVIR/20).
# İç pivot (Rev D): yuva Ø30×36 torna parçası, iç Ø19 H7; ortada SKF GE 10 E (d10 D19 B9 C6) pres + iki DIN 472-19 segman;
# iki ara burç (Ø14/Ø10,2) iç bilezikten kulak iç yüzüne (17,5 mm) → eğim payı ≈8°; M10×70 10.9 çift kesme.
KOVAN_R, H_YUVA, X_KULAK, R_KULAK = 15.0, 18.0, (22.0, 27.0), 13.0
GE = dict(D=19.0, d=10.0, B=9.0)
L_PLAKA, KAY_PLAKA = 100.0, 20.0   # ön alt salıncak amortisör kulağı taban plakası boyu (boru boyunca) ve rotile doğru kaçıklığı
import os as _os
ARKA_TAKVIYE = _os.environ.get("VACCINO_ARKA_TAKVIYE", "4")   # 25 Ara kaptan onayı ("Takviyeyi uygula"): arka alt salıncak t4 VARSAYILAN (DEVIR/20 §9). Varyantlar: 0 = eski Rev A, 1 = ön kulak takviyesi arkada, 2 = + Ø25×3,5 bacak, 3 = + 8 mm taban plakası, 4 = + plaka bacağı z boyunca tümüyle örter, 5 = 4 ama bacak Ø25×2,5 kalır

def _pl(origin, z_dir, x_dir=None):
    z = np.asarray(z_dir, float); z /= np.linalg.norm(z)
    if x_dir is None:
        x_dir = np.cross(z, [0, 0, 1]) if abs(z[2]) < 0.9 else np.cross(z, [1, 0, 0])
    return bd.Plane(origin=tuple(np.asarray(origin, float)), x_dir=tuple(np.asarray(x_dir, float)), z_dir=tuple(z))

def altigen(p, axis, s, h):
    """Altıgen (anahtar ağzı s, yükseklik h), p'den axis yönünde."""
    return bd.extrude(_pl(p, axis) * bd.RegularPolygon(s / np.sqrt(3), 6), h).solid()

def civata_takimi(p, axis, x_bas, x_somun, ara=None, d=10.0):
    """ISO 4017 Mx altıgen cıvata + ISO 10511 nyloc somun (+ ara burçlar). p: eksen üzerindeki merkez, axis birim,
    x_bas/x_somun: baş ve somunun oturduğu yüzlerin p'den uzaklığı (baş −axis tarafında). ara: [(x0, x1)] burçlar."""
    p = np.asarray(p, float); a = np.asarray(axis, float) / np.linalg.norm(axis)
    s_, k_, m_ = {12: (18, 7.5, 12), 10: (16, 6.4, 10), 8: (13, 5.3, 8)}[int(d)]
    sh = cyl(p - a * x_bas, p + a * (x_somun + m_ + 2), d / 2)
    sh += altigen(p - a * (x_bas + k_), a, s_, k_) + altigen(p + a * x_somun, a, s_, m_)
    for x0, x1 in (ara or []):
        sh += cyl(p + a * x0, p + a * x1, 7.0, d / 2 + 0.1)
    return sh

def ge10e_ic_pivot(P):
    """İç pivot GE 10 E (sadeleştirilmiş: dış bilezik yuvaya, iç bilezik cıvataya oturur; x ekseni)."""
    P = np.asarray(P, float); X = np.array([1.0, 0, 0])
    return cyl(P - X * GE["B"] / 2, P + X * GE["B"] / 2, GE["D"] / 2, GE["d"] / 2)

def kulak_cifti(P, Qs, xs=(-1, 1), x_ic=X_KULAK[0], x_dis=X_KULAK[1], r=R_KULAK, delik=5.2):
    """x ekseni mafsalı için iki kulak: x = P.x ± (x_ic..x_dis) düzlemlerinde P çevresi (r) ile Q (boru) arasında kapsül."""
    P = np.asarray(P, float); out = None
    for sx, Q in zip(xs, Qs):
        x0, x1 = sorted([P[0] + sx * x_ic, P[0] + sx * x_dis])
        Q3 = np.array([x0, Q[0], Q[1]]); P3 = np.array([x0, P[1], P[2]])
        k = cyl(P3, P3 + [x1 - x0, 0, 0], r) + cyl(Q3, Q3 + [x1 - x0, 0, 0], r)
        d = Q3 - P3; L = float(np.linalg.norm(d))
        if L > 1:
            k += bd.Box(L, 2 * r, x1 - x0, align=(bd.Align.MIN, bd.Align.CENTER, bd.Align.MIN)).moved(_pl(P3, [1, 0, 0], d / L).location).solid()
        out = k if out is None else out + k
    return out - cyl(P - [x_dis + 2, 0, 0], P + [x_dis + 2, 0, 0], delik)

def _boru_kesisimi(P, xp, side):
    """x = xp düzlemini kesen (|u_x| > 0,3) şase boruları içinde P'ye (y,z) en yakın kesişim noktası."""
    import sase_v3 as S
    best = None
    for b in S.BORULAR:
        a_, b_ = S.X[b["a"]].astype(float), S.X[b["b"]].astype(float); d = b_ - a_
        if abs(d[0]) < 0.3 * np.linalg.norm(d) or not (min(a_[0], b_[0]) <= xp <= max(a_[0], b_[0])): continue
        q = a_ + (xp - a_[0]) / d[0] * d
        if q[2] * side < 0: continue
        dd = np.hypot(q[1] - P[1], q[2] - P[2])
        if best is None or dd < best[0]: best = (dd, (q[1], q[2]))
    return best[1]

def coilover(a, b, ayri=False):
    """DNM Burner RCP2S 190×51 (16 Ara kaptan onayı; göz–göz 190, strok 51, mil Ø12 [Ürün, satıcı listesi]; gövde/göz/yay ölçüleri [VARSAYIM]):
    üst göz + gövde başlığı + Ø32 gövde + ön yük somunu (yay üst tablası), Ø12 mil,
    alt göz başlığı + yay alt tablası; helis yay (tel Ø7, ortalama Ø48). Gözler Ø22×22, M10; göz ekseni coilover'a dik (B2)."""
    a, b = np.asarray(a, float), np.asarray(b, float); L = float(np.linalg.norm(b - a)); u = (b - a) / L
    e = goz_ekseni(a, b)                                                                  # B2: göz cıvatası coilover'a dik
    kap0, kap1, s0 = 24.0, 42.0, 0.62 * L                 # başlık, gövde sonu
    gov = housing(a, e, 11, 22) + cyl(a, a + u * kap0 + u, 7) + cyl(a + u * kap0, a + u * kap1, 19) + cyl(a + u * kap1, a + u * s0, 16)
    gov += cyl(a + u * (kap1 + 2), a + u * (kap1 + 12), 27, 15.9)                          # ön yük somunu = üst tabla
    gov += cyl(a + u * (s0 - 3), a + u * s0, 17.5)                                       # gövde alt keçe başlığı
    mil = cyl(a + u * (s0 - 1), b - u * 20, 6.0)   # 16 Ara: DNM mil Ø12 [Ürün, satıcı listesi] + cyl(a + u * (s0 + 1), a + u * (s0 + 9), 10, 6.3)  # mil + dip lastiği
    mil += cyl(b - u * 20, b, 6) + cyl(b - u * 36, b - u * 19, 9) + cyl(b - u * 40, b - u * 36, 27, 6.3) + housing(b, e, 11, 22)   # alt göz başlığı + alt tabla
    gov -= cyl(a - e * 12, a + e * 12, 5.2); mil -= cyl(b - e * 12, b + e * 12, 5.2)
    co = gov + mil
    y0, y1 = kap1 + 12, L - 40                                                             # yay tablaları arası
    tel = 3.5; hy = (y1 - y0) - 2 * tel; n = 5.5
    yol = bd.Helix(pitch=hy / n, height=hy, radius=24.0)
    yay = bd.sweep(bd.Plane(origin=yol @ 0, z_dir=yol % 0) * bd.Circle(tel), yol, is_frenet=True)
    yay = yay.solid() if hasattr(yay, "solid") else yay
    yay = yay.moved(_pl(a + u * (y0 + tel), u).location)
    return (co, yay, gov, mil) if ayri else (co, yay)

def corner(ad, side, teker=True):
    h = {k: mirror(v, side) for k, v in D[ad]["hardpoint"].items()}
    parts = []
    def add(s, label, color):
        s.label = label; s.color = color; parts.append(s)
    tag = f"{ad}_{'sol' if side > 0 else 'sag'}"
    # alt salıncak
    zl = h["SH_L"][2]
    tf = (zl - h["LF"][2]) / (h["LBJ"][2] - h["LF"][2]); Pf = h["LF"] + tf * (h["LBJ"] - h["LF"])
    tr = (zl - h["LR"][2]) / (h["LBJ"][2] - h["LR"][2]); Pr = h["LR"] + tr * (h["LBJ"] - h["LR"])
    def geri(p, q, d=30.0):
        v = np.asarray(q, float) - np.asarray(p, float); v[0] = 0; return np.asarray(p, float) + v / np.linalg.norm(v) * d
    LBJc = geri(h["LBJ"], (h["LF"] + h["LR"]) / 2); UBJc = geri(h["UBJ"], (h["UF"] + h["UR"]) / 2)
    def takviye(apex, p1, p2, geri_=55.0, t=3.0):   # rotil ucunda iki bacak arası 3 mm üçgen takviye (bacak düzleminde)
        u1 = (p1 - apex) / np.linalg.norm(p1 - apex); u2 = (p2 - apex) / np.linalg.norm(p2 - apex)
        a_, b_, c_ = apex + (u1 + u2) * 4, apex + u1 * geri_, apex + u2 * geri_
        n = np.cross(b_ - a_, c_ - a_); n /= np.linalg.norm(n)
        pl = bd.Plane(origin=tuple(a_ - n * t / 2), x_dir=tuple((b_ - a_) / np.linalg.norm(b_ - a_)), z_dir=tuple(n))
        loc = [pl.to_local_coords(bd.Vector(*q)) for q in (a_, b_, c_)]
        return bd.extrude(pl * bd.Polygon(*[(v.X, v.Y) for v in loc], align=None), t).solid()
    def yuva(p):    # iç pivot yuvası Ø30 × 36 (23 Ara Rev D: iç Ø19 H7, ortada GE 10 E; delik aşağıda)
        return housing(p, [1, 0, 0], KOVAN_R, 2 * H_YUVA)
    # 12 Ara: borular önce DOLU kaynaştırılır, iç boşluk en sonda çıkarılır (içi boş borular uçlardan kapanınca kapalı iç kabuk
    # oluşuyor, sonraki birleştirme salıncağı siliyordu: v8–v10 ön alt salıncakta yalnız çatal kalmıştı).
    def bosalt(a, b, ri, k0=0.08, k1=0.05):
        a, b = np.asarray(a, float), np.asarray(b, float); return cyl(a + (b - a) * k0, b - (b - a) * k1, ri)
    alt = cyl(h["LF"], LBJc, 12.5) + cyl(h["LR"], LBJc, 12.5) + cyl(Pf, Pr, 10)
    alt += yuva(h["LF"]) + yuva(h["LR"]) + catal(h["LBJ"], (h["LF"] + h["LR"]) / 2)
    # amortisör alt kulakları: göz (x ekseni) iki yanında 4 mm S355 plaka, salıncağın en yakın borusuna kapsül profil
    shl = h["SH_L"]
    # taban plakası (6 mm, bacak borusunun üstüne kaynaklı) + iki dik kulak (4 mm); göz ekseni x
    x_bacak = (Pr if ad == "on" else Pf)[0]                       # bacağın göz yüksekliğinde (z) geçtiği x
    mb = 14.0 if ad == "on" else 16.0                              # 23 Ara: arkada plaka kenarı boruya teğet kalıp 0,12 mm kenar bırakıyordu → 16
    x0_, x1_ = min(shl[0] - 15.5, x_bacak - mb), max(shl[0] + 15.5, x_bacak + mb)
    e_co = goz_ekseni(h["SH_U"], shl)                              # B2: göz ekseni coilover'a dik
    # 23 Ara (FEA Rev C: kulak plakası ucunda boru SF 1,34): ön taban plakası boru boyunca 26 → L_PLAKA mm uzatıldı
    tam = ad == "on" or ARKA_TAKVIYE != "0"
    sgz = float(np.sign(shl[2]))                                   # 25 Ara: sağ köşe (z < 0) ayrı kuruluyor; kaçıklık yönü z işaretiyle
    if ad == "arka" and ARKA_TAKVIYE in ("4", "5"):                       # plaka, z boyunca bacağı tümüyle örtsün (bacak çapraz: x/z ≈ 0,46)
        z_uc = shl[2] + sgz * (KAY_PLAKA + L_PLAKA / 2); x_uc = h["LF"][0] + (LBJc[0] - h["LF"][0]) * (z_uc - h["LF"][2]) / (LBJc[2] - h["LF"][2])
        x1_ = max(x1_, x_uc + mb)
    t_pl = 8.0 if (ad == "arka" and ARKA_TAKVIYE in ("3", "4", "5")) else 6.0
    lug = bd.Box(x1_ - x0_, t_pl, L_PLAKA if tam else 26, align=(bd.Align.MIN, bd.Align.MIN, bd.Align.CENTER)).moved(bd.Location((x0_, 22, shl[2] + sgz * (KAY_PLAKA if tam else 0)))).solid()
    if tam:                                                 # B3 (12 Ara, kaptan onayı): taban plakası köşeleri R5
        lug = bd.fillet(lug.edges().filter_by(bd.Axis.Y), 5.0)
    kl = None
    for x0 in (shl[0] - 15.5, shl[0] + 11.5):
        k = cyl([x0, shl[1], shl[2]], [x0 + 4, shl[1], shl[2]], 13) + bd.Box(4, shl[1] - 22, 26, align=(bd.Align.MIN, bd.Align.MIN, bd.Align.CENTER)).moved(bd.Location((x0, 22, shl[2]))).solid()
        kl = k if kl is None else kl + k
    lug += x_den_e(kl, shl, e_co)
    lug -= cyl(shl - e_co * 17, shl + e_co * 17, 5.2) + cyl(shl - e_co * 11.5, shl + e_co * 11.5, 12.0)
    if tam:                                                        # 23 Ara (FEA): bacak borusuna alt yarım kovan Ø29×2 × 60 (y < 20), kulak altında
        Pl = h["LR"] if ad == "on" else h["LF"]; u_ = (LBJc - Pl) / np.linalg.norm(LBJc - Pl); c_ = Pl + u_ * (shl[2] + sgz * KAY_PLAKA - Pl[2]) / u_[2]
        yk = cyl(c_ - u_ * L_PLAKA / 2, c_ + u_ * L_PLAKA / 2, 14.5)
        yk = yk.intersect(bd.Box(400, 60, 400, align=(bd.Align.CENTER, bd.Align.MAX, bd.Align.CENTER)).moved(bd.Location((c_[0], 20.0, c_[2]))).solid())
        lug += yk
    alt += lug + takviye(LBJc, h["LF"], h["LR"])
    add(alt, f"alt_salincak_{tag}", "#d97706")
    ust = cyl(h["UF"], UBJc, 10) + cyl(h["UR"], UBJc, 10)
    ust += yuva(h["UF"]) + yuva(h["UR"]) + catal(h["UBJ"], (h["UF"] + h["UR"]) / 2) + takviye(UBJc, h["UF"], h["UR"], 45.0)
    ri_alt = 9.0 if (ad == "on" or ARKA_TAKVIYE in ("2", "3", "4")) else 10.0                           # B3 (12 Ara, kaptan kararı a): ön alt bacaklar Ø25×3,5 (arka Ø25×2,5)
    alt = alt - bosalt(h["LF"], LBJc, ri_alt) - bosalt(h["LR"], LBJc, ri_alt) - bosalt(Pf, Pr, 8, 0.15, 0.15)
    ust = ust - bosalt(h["UF"], UBJc, 8) - bosalt(h["UR"], UBJc, 8)
    for k in ("LF", "LR", "UF", "UR"):                              # 23 Ara Rev D: yuva iç çapı Ø19 H7 (GE 10 E)
        p = h[k]; c_ = cyl(p - [H_YUVA + 1, 0, 0], p + [H_YUVA + 1, 0, 0], GE["D"] / 2)
        if k[0] == "L": alt = alt - c_
        else: ust = ust - c_
    parts[-1] = alt; alt.label = f"alt_salincak_{tag}"; alt.color = "#d97706"
    add(ust, f"ust_salincak_{tag}", "#f59e0b")
    # coilover
    a, b = h["SH_U"], h["SH_L"]
    co, yay = coilover(a, b)
    add(co, f"coilover_{tag}", "#dc2626"); add(yay, f"coilover_yay_{tag}", "#111827")
    # amortisör üst braketi: kutu kesitli çatal (iki kulak + üst ve iç perde), arka kulak ve perdeler dikmeye kaynaklı
    x_dikme = 525.0 if ad == "on" else 2385.0
    ic = -side                                                     # araç içi z yönü
    ub = None
    for x0 in (a[0] - 16.5, a[0] + 11.5):
        k = cyl([x0, a[1], a[2]], [x0 + 5, a[1], a[2]], 14)
        # profil: üst (y +) ve iç (z ic) çeyrekler köşeli, dış-alt çeyrek yuvarlak (gövde salınımı)
        k += bd.Box(5, 19, 33, align=(bd.Align.MIN, bd.Align.MIN, bd.Align.CENTER)).moved(bd.Location((x0, a[1], a[2] + ic * 2.5))).solid()
        k += bd.Box(5, 33, 19, align=(bd.Align.MIN, bd.Align.MIN, bd.Align.CENTER)).moved(bd.Location((x0, a[1] - 14, a[2] + ic * 9.5))).solid()
        ub = k if ub is None else ub + k
    e_u = goz_ekseni(a, b); ub = x_den_e(ub, a, e_u)                 # B2: kulaklar göz eksenine (coilover'a dik) döner
    xs0 = a[0] - 16.5; Lx = x_dikme - xs0
    ub += bd.Box(Lx, 5, 33, align=(bd.Align.MIN, bd.Align.MIN, bd.Align.CENTER)).moved(bd.Location((xs0, a[1] + 14, a[2] + ic * 2.5))).solid()    # üst perde
    ub += bd.Box(Lx, 33, 5, align=(bd.Align.MIN, bd.Align.MIN, bd.Align.CENTER)).moved(bd.Location((xs0, a[1] - 14, a[2] + ic * 16.5))).solid()  # iç perde
    ub = ub - cyl(a - e_u * 20, a + e_u * 20, 5.2) - cyl(a - e_u * 11.4, a + e_u * 11.4, 14.2)
    add(ub, f"amortisor_ust_braketi_{tag}", "#94a3b8")
    # şase kulakları (salıncak iç mafsalları; çift kesme, 5 mm 6061, şase borusuna kaynaklı) + cıvata takımları
    for k in ("LF", "LR", "UF", "UR"):
        P = h[k]
        Qs = [_boru_kesisimi(P, P[0] + sx * (X_KULAK[0] + X_KULAK[1]) / 2, side) for sx in (-1, 1)]
        sd = 'sol' if side > 0 else 'sag'
        add(kulak_cifti(P, Qs), f"salincak_kulagi_{ad}_{k}_{sd}", "#94a3b8")
        add(ge10e_ic_pivot(P), f"GE10E_ic_pivot_{ad}_{k}_{sd}", "#9ca3af")
        add(civata_takimi(P, [1, 0, 0], X_KULAK[1], X_KULAK[1], ara=[(-X_KULAK[0], -GE["B"] / 2), (GE["B"] / 2, X_KULAK[0])]),
            f"civata_M10x70_{ad}_{k}_{sd}", "#52525b")
    add(civata_takimi(a, -e_u, 16.5, 16.5), f"civata_M10x50_amortisor_ust_{tag}", "#52525b")
    add(civata_takimi(b, e_u, 15.5, 15.5), f"civata_M10x50_amortisor_alt_{tag}", "#52525b")
    # rot / toe kolu
    re = h["TRo"].copy()                              # B1 (12 Ara): rot başı gözü TRo'da, porya çatalında çift kesme
    dr = (re - h["TRi"]) / np.linalg.norm(re - h["TRi"])
    goz_, ic_ = rot_basi(re, [0, 1, 0])
    rot = (cyl(h["TRi"] + dr * 4, re - dr * 10.5, 7) + goz_)
    if ad == "arka":                                  # ön köşenin burç, bilezik ve cıvatası on_kose_v11'de (poryayla döner)
        bc = rot_burc_civata(re); add(bc[0], f"toe_ara_burc_{tag}", "#a3a3a3"); add(bc[1], f"civata_M10_toe_dis_{tag}", "#52525b")
        add(ic_, f"toe_basi_ic_bilezik_{tag}", "#e5e7eb")
    if ad == "arka":   # Rev B: toe kolu iç ucu — rot başı gözü (x ekseni) + şaseye çift kesmeli kulak (D5 borusu) + M10 cıvata
        P = h["TRi"]
        rot = rot + housing(P, [1, 0, 0], 11, 14) - cyl(P - [8, 0, 0], P + [8, 0, 0], 5.2)
        Qs = [_boru_kesisimi(P, P[0] + sx * 10.5, side) for sx in (-1, 1)]
        add(kulak_cifti(P, Qs, x_ic=8.0, x_dis=13.0, r=12.0), f"toe_kulagi_arka_{'sol' if side > 0 else 'sag'}", "#94a3b8")
        add(civata_takimi(P, [1, 0, 0], 13.0, 13.0), f"civata_M10x45_toe_{tag}", "#52525b")
    add(rot, f"{'rot' if ad == 'on' else 'toe_kolu'}_{tag}", "#64748b")
    if teker:
        wc = h["WC"]; t = cyl(wc - np.array([0, 0, 45]), wc + np.array([0, 0, 45]), 250, 185)
        add(t, f"teker_{tag}", "#1f2937")
    return parts

# 15 Ara: Kaz Technologies FSAE kremayeri [Ürün: ETG-0215.A.00 montaj, ETG-0234.C.00 çatal]: uç yüzleri arası 15,225" (±193,35), uzatma Ø0,875",
# trunyon aralığı en çok 10,5" (±133,35); çatal Ø0,80", pim merkezi taban yüzünden 0,80", yarık 0,50", delik Ø0,328". Gövde çapı resimde ölçülü değil [VARSAYIM Ø38, ±146 (11,5")].
KAZ = dict(gov_R=19.0, gov_yarim=146.05, uzatma_R=11.11, uc_z=193.35, catal_boy=20.32, catal_R=10.16, yarik=12.7, delik_R=4.17, trunyon_z=133.35)
def kremayer():
    h = D["on"]["hardpoint"]; x, y = h["TRi"][0], h["TRi"][1]
    s = cyl([x, y, -KAZ["gov_yarim"]], [x, y, KAZ["gov_yarim"]], KAZ["gov_R"]) + cyl([x, y, -KAZ["uc_z"]], [x, y, KAZ["uc_z"]], KAZ["uzatma_R"])
    # Rev C: pinyon girişi direksiyon.py'de (kolon ekseninde)
    s.label = "kremayer_merkez_girisli"; s.color = "#475569"
    return s

@model
def suspansiyon():
    parts = []
    for ad in ("on", "arka"):
        for side in (1, -1):
            parts += corner(ad, side)
    parts.append(kremayer())
    return bd.Compound(parts, label="suspansiyon")

if __name__ == "__main__":
    s = suspansiyon()
    print("parça:", len(s.shape.solids()))
