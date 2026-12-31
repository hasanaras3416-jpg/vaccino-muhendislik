"""V13 tam araç montajı (Rev D şase + porya Rev H + üreticinin Kaz kremayeri + V12 donanımı, yeni şaseye uyarlanmış).
cad run --with openpyxl araclar/v13_montaj.py GRUP V12_STEP_KLASORU CIKTI_KLASORU     GRUP: A şase+saclar, B süspansiyon+direksiyon, C tahrik+fren+enerji, D iç donanım, E bağlantı+sensör
Her grup ayrı STEP + npz üretir (paralel çalıştırılabilir). Kabuk (02a–c) ve sürücü (01g) V12'den aynen."""
import sys, os, json, glob, numpy as np, build123d as bd; sys.path[:0] = ["src", "araclar"]
import alt_sase_v13 as A, ust_sase_v13 as U
G, V12, CIK = sys.argv[1:4]; L = []
def ek(s, ad, c=None):
    s.label = ad
    if c: s.color = bd.Color(*c)
    L.append(s); return s
def cyl(a, b, r, ri=0.0):
    a, b = np.asarray(a, float), np.asarray(b, float); d = b - a; h = float(np.linalg.norm(d)); pl = bd.Plane(origin=tuple(a), z_dir=tuple(d / h)); s = bd.Solid.make_cylinder(r, h, pl)
    return (s - bd.Solid.make_cylinder(ri, h, pl)).solids()[0] if ri else s
def kutu(x0, x1, y0, y1, z0, z1): return bd.Solid.make_box(x1 - x0, y1 - y0, z1 - z0).moved(bd.Location((x0, y0, z0)))
def ay(s, dx=0, dy=0, dz=0): return s.moved(bd.Location((dx, dy, dz)))
def sag(s):                                                 # çocuklu Compound'da mirror() çocukları aynalamaz (31 Ara: sağ göbek cıvataları solda kalmıştı) → tek tek aynala
    if not s.children: return s.mirror(bd.Plane.XY)
    return bd.Compound(label=s.label, children=[sag(q) for q in s.children])
def oku(k): return bd.import_step(glob.glob(f"{V12}/*_{k}_*.step")[0]).children
def dolu():                                                 # şasenin iç boşlukları dolu hâli (kesme/çentik için)
    D = []
    for p in A.profiller():
        sk = bd.make_face(bd.Polyline(*[(q[0], q[1]) for q in p.dis], close=True)); D.append((bd.Plane(origin=tuple(p.O), x_dir=tuple(p.u), z_dir=tuple(p.w)).location * bd.extrude(sk, amount=p.b / 2, both=True)).solids()[0])
    D += [q.kati() for q in A.plakalar()] + [cyl(p, q, 15.0) for _, p, q in U.cubuklar()] + [f for _, f in U.flanslar()]; return [(s, s.bounding_box()) for s in D]
def kes(s, D, buyuk=True):
    bb = s.bounding_box()
    for m, b in D:
        if all(getattr(bb.min, c) < getattr(b.max, c) and getattr(b.min, c) < getattr(bb.max, c) for c in "XYZ"):
            t = s - m
            if t is not None and t.solids(): s = t
    k = sorted(s.solids(), key=lambda q: -q.volume); return k[0] if buyuk else bd.Compound(children=k)
def civata(p, u, kav, d=10.0, sw=17.0):
    """Altıgen başlı cıvata + pul + somun; p merkez, u eksen, kav: yarım kavrama."""
    p, u = np.asarray(p, float), np.asarray(u, float) / np.linalg.norm(u); al = lambda a, b, s: bd.extrude(bd.Plane(origin=tuple(p + u * a), z_dir=tuple(u)) * bd.RegularPolygon(s / np.sqrt(3), 6), amount=b - a).solids()[0]
    s = cyl(p - u * (kav + 2), p + u * (kav + 2 + .8 * d + 4), d / 2) + cyl(p - u * (kav + 2), p - u * kav, .85 * d) + cyl(p + u * kav, p + u * (kav + 2), .85 * d) + al(-(kav + 2 + .64 * d), -(kav + 2), sw) + al(kav + 2, kav + 2 + .8 * d, sw); return s.solids()[0]
HP = json.load(open("out/susp_kinematik_v5.json")); H = {a: {k: np.array(v, float) for k, v in HP[a]["hardpoint"].items()} for a in ("on", "arka")}; YAN = ((1, "sol"), (-1, "sag"))
AL, CE, KOYU = (.72, .74, .77), (.45, .47, .5), (.15, .16, .18)
if G == "A":
    import v13_tam_sase_step as X, openpyxl
    no = {}; W = openpyxl.load_workbook("export/v13_RevD/1_ALT_SASE/D_Kesim_Listesi.xlsx")
    for sf, k in (("Profiller", 12), ("Plakalar", 7)):
        for r in list(W[sf].iter_rows(values_only=True))[1:]: no |= {a: r[0] for a in str(r[k]).split(", ")}
    for a, s, t in A.sase(): L.append(X.ek(s, f"SASE {no.get(a.removeprefix('plk_'), 'D-B01')} {a.removeprefix('plk_')}", t))
    for a, s, *_ in U.kati(): L.append(X.ek(s, "SASE UST " + a, "ust"))
    for a, f in U.flanslar(): L.append(X.ek(f, "SASE FLANS " + a, "plaka"))
    D = dolu()
    # taban sacı: 1 mm Al, profillerin ALTINA perçinlenir (y −26…−25); kulak alt kanatları ve çeki kancası oyulur
    k = A.KZ + 15; f = bd.make_face(bd.Polyline((17, -265), (17, 265), (772, 265), (1147, k), (2165, k), (2165, 265), (2815, 265), (2815, -265), (2165, -265), (2165, -k), (1147, -k), (772, -265), close=True))
    for s, b in D:
        if b.min.Y < -25.5: f = f - bd.Location(((b.min.X + b.max.X) / 2, (b.min.Z + b.max.Z) / 2)) * bd.Rectangle(b.size.X + 4, b.size.Z + 4)
    t = bd.Plane(origin=(0, -25, 0), x_dir=(1, 0, 0), z_dir=(0, -1, 0)).location * bd.extrude(f, amount=1.0); ek(max(t.solids(), key=lambda q: q.volume), "taban_saci_1mm_Al", AL)
    # bölme sacı (Madde 27): halka dikmelerinin ARKA yüzünde (x 2165–2166), profillere göre çentikli
    for q in oku("01a"):
        if q.label.startswith("bagaj_kabi_46h") or "2565" in q.label: ek(q, q.label, AL)
        if "2565" in q.label: ek(ay(bd.Solid(q.solids()[0].wrapped), -180), q.label.replace("2565", "2385"), AL)       # ön ayak: yeni enine x 2385
    q = [(490.0, -25.0)] + [(abs(U.Q[n][2]), U.Q[n][1]) for n in (32, 31)]; q = q + [(-z, y) for z, y in q[::-1]]                 # ana halka eksen çizgisi
    s = bd.extrude(bd.Plane(origin=(2165, 0, 0), x_dir=(0, 0, 1), z_dir=(-1, 0, 0)) * bd.make_face(bd.Polyline(*q, close=True)), amount=-1.0).solids()[0]; print("bölme sacı kenarı", np.round(q).tolist(), s.bounding_box())
    for m, b in D:
        if b.min.X < 2166 and b.max.X > 2165: s = s - m
    for sg in (1, -1): s = s - kutu(2160, 2170, 523, 557, *sorted((sg * 20, sg * 116)))      # omuz kemeri yarığı (Madde 27d: geçiş lastiği)
    s = s - cyl((2160, 30, 200), (2170, 30, 200), 5.0)                                          # arka fren hattı geçişi
    zf = abs(U.Q[33][2]) - U.MANSON
    for sg, y in YAN:
        for i, a in enumerate((45, 225)): ek(civata((U.Q[33][0] + 23 * np.cos(np.radians(a)), U.Q[33][1] + 23 * np.sin(np.radians(a)), sg * (zf - 6)), (0, 0, 1), 6.0, 8.0, 13.0), f"civata_M8_46h_{y}_{'ab'[i]}", CE)
    b = sorted(s.solids(), key=lambda q: -q.volume); print("bölme sacı parça", [round(q.volume / 1000) for q in b][:8]); ek(b[0] if len(b) == 1 else bd.Compound(children=[q for q in b if q.volume > 500]), "bolme_saci_1mm", AL)
if G == "B":
    from OCP.IGESControl import IGESControl_Reader
    import porya_revh as P, ic_donanim as ID, direksiyon as DR
    AT = ("gobek_flansi", "disk_tasiyici", "KM6", "rulman", "salincak_kulagi", "amortisor_ust_braketi", "porya", "kremayer", "direksiyon_k", "alt_salincak", "ust_salincak", "civata_M10x50_amortisor_alt", "civata_M10x70", "civata_M10x50_amortisor_ust", "civata_M10x45_toe", "civata_M8_46h", "toe_kulagi", "gaz_ped", "park_f", "panel_b", "direksiyon_s", "direksiyon_c")
    for q in list(oku("01b")) + list(oku("01f")):
        if not q.label.startswith(AT): ek(q, q.label)
    import gobek_montaj as GM                               # göbek Rev E + bağlantı elemanları (segman, kama, saplama, bijon, disk ve kaliper cıvataları)
    for ad in ("on", "arka"):
        for a, m, g in GM.parcalar(ad):
            for sg, y in YAN: ek(m if sg > 0 else sag(m), f"{a}_{y}", AL if a.startswith("disk_tas") else CE)
    for ad in ("on", "arka"):                               # porya Rev H
        o = bd.Location(tuple(P.nokta(ad)["o"]))
        for a, s in (("govde", P.govde(ad)), ("ust_catal", P.yerlestir(P.ust_catal(), ad, "UBJ")), ("alt_catal", P.yerlestir(P.alt_catal(), ad, "LBJ"))):
            for sg, y in YAN: m = s.moved(o); ek((m if sg > 0 else sag(m)).solids()[0], f"porya_{a}_{ad}_{y}", AL)
        for J, C in (("UBJ", P.CIV_U), ("LBJ", P.CIV_L)):
            z = -2.0 if J == "UBJ" else 22.0
            for i, (u, t) in enumerate(C):
                x, yy = P.govde_nokta(ad, J, u, t); m = P.Cz(x, yy, 6.5, z, z + 9.6).moved(o)
                for sg, y in YAN: ek((m if sg > 0 else sag(m)).solids()[0], f"porya_civata_M8_{ad}_{J}_{i + 1}_{y}", CE)
    import salincak_v13 as SV                               # 28 Ara: salıncaklar Rev F (src/salincak_v13.py), amortisör alt cıvatası M10×55 imbus
    for n in ("alt", "ust"):
        for sg, y in YAN: ek((SV.kol("on", n) if sg > 0 else sag(SV.kol("on", n))).solids()[0], f"{n}_salincak_on_{y}", KOYU)
    for ad in ("on", "arka"):
        q = H[ad]; ee = SV.SC.goz_ekseni(q["SH_U"], q["SH_L"]); b = q["SH_L"]; g_ = 11.5 + SV.T_K; m = (cyl(b - ee * (g_ + 10), b - ee * g_, 8.0) + cyl(b - ee * (g_ + 1), b + ee * (g_ + 14), 5.0) + SV.SC.altigen(b + ee * g_, ee, 17.0, 10.0)).solids()[0]
        for sg, y in YAN: ek(m if sg > 0 else sag(m).solids()[0], f"civata_M10x55_imbus_amortisor_alt_{ad}_{y}", CE)
    h = H["arka"]; Kq = P.eksen("arka")
    for n, J in (("alt", h["LBJ"]), ("ust", h["UBJ"])):      # arka salıncaklar ve GE 10 E (öndeki düzen)
        m = SV.kol("arka", n); kr = bd.Solid.make_sphere(8.0).moved(bd.Location(tuple(J)))
        P_ = [(f"{n}_salincak_arka", m, KOYU), (f"rotil_GE10E_dis_bilezik_{n}_arka", cyl(J - Kq * 3, J + Kq * 3, 9.5) - kr, CE), (f"rotil_GE10E_ic_bilezik_{n}_arka", (kr & cyl(J - Kq * 4.5, J + Kq * 4.5, 20)) - cyl(J - Kq * 6, J + Kq * 6, 5.0), CE),
              (f"rotil_civata_M10_{n}_arka", civata(J, Kq, 20.0), CE)] + [(f"rotil_ara_burc_{n}_arka_{'ust' if i > 0 else 'alt'}", cyl(J + Kq * i * 4.5, J + Kq * i * 14, 7, 5.1), CE) for i in (1, -1)]
        for a, s, c in P_:
            for sg, y in YAN: ek((s if sg > 0 else sag(s)).solids()[0], f"{a}_{y}", c)
    for ad in ("on", "arka"):                               # yeni boylarda pivot, amortisör ve toe cıvataları
        h = H[ad]
        for p in ("LF", "LR", "UF", "UR"):
            m = civata(h[p], (1, 0, 0), 28.0)
            for sg, y in YAN: ek(m if sg > 0 else sag(m).solids()[0], f"civata_M10x80_{ad}_{p}_{y}", CE)
        d = h["SH_U"] - h["SH_L"]; d /= np.linalg.norm(d); e = np.array([1.0, 0, 0]) - d[0] * d; m = civata(h["SH_U"], e, 31.0)
        for sg, y in YAN: ek(m if sg > 0 else sag(m).solids()[0], f"civata_M10x85_amortisor_ust_{ad}_{y}", CE)
    m = civata(A.AR["TRi"], (1, 0, 0), 16.0)
    for sg, y in YAN: ek(m if sg > 0 else sag(m).solids()[0], f"civata_M10x55_toe_arka_{y}", CE)
    r = IGESControl_Reader(); r.ReadFile("input/kaz_kremayer_uretici.igs"); r.TransferRoots()
    ek(bd.Compound(r.OneShape()).moved(bd.Location(bd.Plane(origin=(290, H["on"]["TRi"][1], 0), x_dir=(0, 0, -1), z_dir=(1, 0, 0)))), "kremayer_Kaz_ETG0215_uretici_CAD", KOYU)
    for sg in (1, -1):
        for dy in (-23.8125, 23.8125): ek(cyl((251, H["on"]["TRi"][1] + dy, sg * 133.35), (299, H["on"]["TRi"][1] + dy, sg * 133.35), 3.1) + cyl((252.6, H["on"]["TRi"][1] + dy, sg * 133.35), (258.6, H["on"]["TRi"][1] + dy, sg * 133.35), 6.0), f"civata_kremayer_{'sol' if sg > 0 else 'sag'}_{'ust' if dy > 0 else 'alt'}", CE)
    # kolon: Kaz pinyonu yatay, y 61,6, ucu x 340,8 → tek kardan (372; 61,6), kolon oradan simide
    JJ = np.array([372.0, 61.64, 0.0]); SI = np.r_[ID.SIMIT, 0.0]; UU = (SI - JJ) / np.linalg.norm(SI - JJ); eski = DR.U.copy(); DR.J, DR.U, DR.KR = JJ, UU, np.array([290.0, 61.64, 0.0])
    ek(DR.kardan(), "direksiyon_kardan_mafsal", KOYU); D = dolu(); ek(kes(DR.kolon_yatagi(), D), "direksiyon_kolon_yatagi", AL); ek(cyl(JJ + UU * 22, SI - UU * 13, 10.0), "direksiyon_kolonu", CE)
    ac = np.degrees(np.arctan2(UU[1], UU[0]) - np.arctan2(eski[1], eski[0])); print("kolon açısı", round(np.degrees(np.arctan2(UU[1], UU[0])), 1), "simit dönmesi", round(ac, 2))
    for q in oku("01b"):
        if q.label.startswith(("direksiyon_simidi", "direksiyon_cabuk")): ek(q.rotate(bd.Axis(tuple(SI), (0, 0, 1)), float(ac)), q.label)
if G == "C":
    import tahrik as TH, v13_tam_sase_step as X, fren as F, surucu_karti as SK, tahrik_detay as TD
    AT = ("P8_", "P9_", "P13_", "P1_", "P2_", "P3_", "P12_", "fren_hatlari", "kablolar", "montaj_braketi_kablolar", "montaj_braketi_ADC"); D = dolu()
    for q in list(oku("01c")) + [q for q in oku("01f") if q.label.startswith(("gaz_ped", "park_f"))]:
        a = q.label
        if a.startswith(AT): continue
        if a.startswith(("fren_", "gaz_ped", "park_f")): q = ay(q, 0, 10)
        elif a.startswith("aku_"): q = ay(q, 0, 15)
        elif a.startswith(("semg4", "montaj_braketi_semg4")): q = ay(q, 16)
        if a.startswith("montaj_braketi") or a.endswith("braketi"): q = kes(q, D)
        ek(q, a)
    for sg, y in YAN:                                       # P8/P9/P13 göbek Rev E ile (iz +35)
        for m in TD.mil_zinciri(y):
            if m.label.startswith(("P8", "P9", "P13")): ek(ay(m, 0, 0, 35 * sg), m.label, CE)
    for a, s in X.motor_asma(): L.append(X.ek(s, a, "plaka"))
    ek(kutu(2340, 2370, 245, 249, 90, 150), "montaj_braketi_ADC_bilgisayar", AL)
    YK = float(os.environ.get('YK', '74'))                    # ön enine hat yüksekliği: direksiyon kolonunun altından
    Y10 = lambda n: [tuple(np.array(p, float) + [0, 10, 0]) for p in n]
    for n, a, c in F.hat_yollari():
        if a.startswith("fren_hatlari_arka_") and not a.endswith("valf_girisi"): continue
        n = Y10(n[:1]) + [(n[1][0], YK, n[1][2]), (n[2][0], YK, n[2][2]), (n[3][0], YK, n[3][2])] + [tuple(p) for p in n[4:]] if a.startswith("fren_hatlari_on_") else Y10(n)
        if a.endswith("mc1_arka"): n = [(q[0], 52.0 if abs(q[1] - 46) < .1 else q[1], q[2]) for q in n]; s = F._hat(n, a); ek(s, a, (.75, .15, .12))
    x1 = F.OV["x1"]                                         # arka ana hat: taban sacının ÜSTÜNDE, kabin rayının iç yanından; bölme sacını geçiş lastiğiyle geçer
    ana = [(x1, 80, 80), (640, 80, 80), (640, 80, 222), (640, 30, 222), (840, 30, 222), (1110, 30, 392), (2085, 30, 392), (2085, 30, 200), (2215, 30, 200), (2215, 18, 200), (2262, 18, 200)]
    ek(F._hat(ana, "a"), "fren_hatlari_arka_ana", (.75, .15, .12))
    for sg, y in YAN:
        n = ([(2262, 18, 200), (2262, 18, -200)] if sg < 0 else [(2262, 18, 200)]) + [(2262, 40, sg * 200), (2330, 40, sg * 210), (2330, 40, sg * 290), (2340, 60, sg * 440), (2366, 115, sg * 442), (2379, 115, sg * 442)]; ek(F._hat(n, "a"), f"fren_hatlari_arka_{y}", (.75, .15, .12))
    kx = SK.KX0 + 46
    for i, (x, yv) in enumerate(((27.5, 9), (63.5, 9), (99.5, 9))):
        p = SK.kart2arac(x, yv, 8); ek(TD.kablo([(kx, p[1], -125.0), (kx, p[1], -150.0 - 10 * i), (2300.0, 196.0 + 6 * i, -150.0 - 10 * i), (2360.0, 196.0 + 6 * i, -135.0 - 12 * i)], 4.5, "a", "#dc2626"), f"P12_faz_kablosu_{'ABC'[i]}", (.85, .5, .1))
    for i, x in enumerate((4.0, 16.0)):
        p = SK.kart2arac(x, 0, 8); z = -175.0 - 12 * i; ek(TD.kablo([(kx, p[1], -125.0), (kx, p[1], z), (kx, 31.0, z), (2560.0, 31.0, z), (2566.0, 85.0, -110.0 - 40 * i)], 4.5, "a", "#dc2626"), f"P12_aku_kablosu_{'eksi' if i else 'arti'}", (.1, .1, .1) if i else (.8, .1, .1))
    for q in oku("01c"):
        if q.label == "kablolar": ek(ay(q, 0, 8), "kablolar")
    for i, (x, y0) in enumerate(((1222, 25), (1450, 15), (1850, 15), (2078, 25))): ek(kutu(x - 8, x + 8, y0, 28.0, 412, 428), f"kablo_klipsi_{i + 1}", AL)
if G == "D":
    D = dolu()
    for q in list(oku("01d")) + [q for q in oku("01f") if q.label.startswith("panel_b")]:
        if q.label.startswith("kemer_kulagi"): continue
        if q.label.startswith("pedal_kutusu"): a = q.label; q = kes(ay(q, 0, 10), D); q.label = a
        if q.label.startswith("gosterge_kelepcesi"): a = q.label; q = kes(q, D); q.label = a
        ek(q, q.label)
if G == "E":
    D = dolu()
    for q in oku("01e"):
        if q.label.startswith(("baglanti_ayagi", "bagaj_mandal_yuvasi")) and q.solids(): a = q.label; v = q.volume; r = kes(q, D); r.color = q.color; print(q.label, "kesilen %", round(100 * (1 - r.volume / v), 1)) if v - r.volume > 5 else None; q = bd.Solid(r.wrapped) if len(r.solids()) == 1 else r; q.color = r.color; q.label = a
        ek(q, q.label or "adsiz")
AD = dict(A="01_sase_saclar", B="02_suspansiyon_direksiyon_teker", C="03_tahrik_fren_enerji", D="04_ic_donanim", E="05_baglanti_sensor")[G]
C = bd.Compound(label="V13_" + AD, children=L); O = {}; atla = 0
bd.export_step(C, f"{CIK}/Vaccino_V13_{AD}.step")
for s in L:
    for q in (s.solids() or [s]):
        for fc in ([q] if s.solids() else s.faces()):
            try: v, t = fc.tessellate(.25, .3)
            except AttributeError: atla += 1; continue
            k = s.label; i = 1
            while k + "|v" in O: i += 1; k = f"{s.label}#{i}"
            O[k + "|v"] = np.array([[p.X, p.Y, p.Z] for p in v], np.float32); O[k + "|t"] = np.array(t, np.uint32)
np.savez(f"{CIK}/{G}.npz", **O); print(G, "parça", len(L), "katı", len(C.solids()), "ağ", len(O) // 2, "çizilemeyen yüz", atla)
