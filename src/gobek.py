"""Vaccino göbek/porya v1 (sol köşe; sağ = z aynası). Teker: Michelin 95/80 R16 (Ø558×95) + 16×2.15 Al jant + CNC kollu merkez.
Sabit: porya (7075-T6 CNC), DAC35720033 rulman, kaliper (Wilwood PS-1). Dönen: göbek flanşı (42CrMo4 ıslah), disk taşıyıcı, disk Ø177,8×4,76 (7"),
kollu merkez (7075-T6 CNC), jant, lastik. Koordinatlar araç ekseninde (mm). Teker merkezi y=115, z=505."""
import json
from pathlib import Path
import numpy as np
import build123d as bd
from cad import model

ROOT = Path(__file__).parent.parent
HP = json.loads((ROOT / "out" / "susp_kinematik.json").read_text())

# ---------------- parametreler ----------------
P = dict(
    zb=492.0, rul_ic=35.0, rul_dis=72.0, rul_gen=33.0,      # DAC35720033 merkez z
    yuva_dis=96.0, yuva_z0=471.0, yuva_z1=514.0,           # porya rulman yuvası (v3: segman kanalı için 514)
    gozdis=32.0, goz_ic=19.0, goz_boy=12.0,                # GE 10 E gözleri (dış Ø19)
    rot_goz_dis=24.0, rot_delik=10.2, rot_goz_boy=12.0,    # rot başı (SIKAC 10 M) cıvata gözü
    kol_en=16.0, kol_derin=28.0,                           # porya kolları kesiti
    fl_cap=100.0, fl_z0=543.0, fl_z1=552.0, pcd=80.0, saplama=10.0,   # v2: Ø100×7, oyuklu   # göbek flanşı, 4×M10 PCD80
    spigot=40.0, spigot_z1=558.0, boyun=42.0,                        # v2.1: boyun Ø42 (yorulma)
    disk_R=88.9, disk_t=4.76, disk_z0=454.5,               # 16 Ara (kaptan onayı): 7" × 3/16" çelik disk [Ürün: gopowersports LWBD7HD] Ø177,8 × 4,76
    disk_ic=25.4, disk_pcd=76.2, disk_delik=7.94,          # 16 Ara: merkez delik 2" (Ø50,8), 4 × 5/16" (Ø7,94) delik, delik çemberi 3" (76,2)
    tasiyici_z0=450.0, tasiyici_cap=94.0, tasiyici_pilot=25.35,   # 16 Ara: flanş Ø94 (4 × Ø8,1 geçiş, 5/16-24 cıvata + somun, PCD 76,2), disk pilotu Ø50,7
    km_z0=552.0, km_z1=567.0, km_ic=40.0, km_dis=118.0,   # v3: göbek deliği Ø40 H7 (flanş çıkıntısı Ø40 ile merkezleme)   # v2: kollar 15 mm derin
    kol_say=5, kmkol_en=22.0, ayak_r0=168.0, ayak_r1=184.0, ayak_z0=510.0,   # v2
    jant_r_ic=185.0, jant_r_dis=190.0, jant_z=(472.0, 538.0), flans_r=214.0,
    lastik_r=(203.0, 279.0), lastik_gen=95.0,
)

# 14 Ara (kaptan onayı): Wilwood PS-1 kaliper [Ürün: Wilwood FL40 rev 01-12-15]. Kaptan kararı "dördü aynı çap" → dört köşe
# 120-8373/74 (1,12", M10×1,25 giriş, M8×1,25 dişli kulak; gerekçe out/fren_v11.json "secim"). Bağlantı: 2 kulak, aralık 63,5,
# delik çizgisi disk merkezinden D1 = R − 30,9; bağlama yüzü disk ortasından 21,1 (mount offset), kulak 10,4 kalın, boss Ø20,3;
# boy 96,3, dış yarıçap R + 24,5, genişlik 34,3 / 27,7; balata 150-4091 67,6 × 25,4 × 7,6 (üstü disk dış çapıyla aynı hizada).
PS1 = dict(aralik=63.5, D1_fark=30.9, ofset=21.1, kulak_t=10.4, boss=20.3, boy=96.3, dis_fark=24.5, gen_kulak=34.3, gen_govde=27.7,
           balata_h=25.4, balata_L=67.6)

# Arka fren torku pimleri (Rev E, 28 Ara): eski 3×Ø6, r 23 pimler Ø44 yakanın dışına taşıyordu (yarıdan fazlası boşta) ve taşıyıcı kovanını yarıyordu
PIM = dict(n=4, d=5.0, r=21.5, yaka=27.0)

# B1 rot başı çatalı [VARSAYIM: SIKAC 10 M iç bilezik genişliği 14, ara burç 7 mm/yan; ürün seçilince teyit]
ROT_CATAL = dict(aralik=28.0, plaka=8.0, kok=34.0, bilezik=14.0)

def cyl(a, b, r, ri=0.0):
    a, b = np.asarray(a, float), np.asarray(b, float); d = b - a; L = float(np.linalg.norm(d))
    pl = bd.Plane(origin=tuple(a), z_dir=tuple(d / L)); s = bd.Solid.make_cylinder(r, L, pl)
    return s - bd.Solid.make_cylinder(ri, L, pl) if ri > 0 else s

def bar(a, b, w, h):
    """Dikdörtgen kesitli dolu kol a→b (w: genişlik, h: derinlik)."""
    a, b = np.asarray(a, float), np.asarray(b, float); d = b - a; L = float(np.linalg.norm(d)); u = d / L
    up = np.array([0, 0, 1.0]) if abs(u[2]) < 0.9 else np.array([1.0, 0, 0])
    x = np.cross(up, u); x /= np.linalg.norm(x)
    pl = bd.Plane(origin=tuple(a), x_dir=tuple(x), z_dir=tuple(u))
    return (pl * bd.extrude(bd.Rectangle(w, h), L)).solid()

def kose(ad):
    h = {k: np.array(v, float) for k, v in HP[ad]["hardpoint"].items()}
    wc = h["WC"]; return h, wc

def y_levha(o, d, s0, s1, gen, y0, y1, uc=True):
    """Y'ye dik levha (B1 çatalı): xz düzleminde o'dan d yönünde s0…s1 boyunca, gen genişliğinde dikdörtgen; y0…y1 arasında."""
    dx = np.array([d[0], 0.0, d[2]]); dx /= np.linalg.norm(dx); px = np.array([-dx[2], 0.0, dx[0]])
    pts = [o + dx * s0 + px * gen / 2, o + dx * s1 + px * gen / 2, o + dx * s1 - px * gen / 2, o + dx * s0 - px * gen / 2]
    pl = bd.Plane(origin=(0.0, float(y0), 0.0), x_dir=(1, 0, 0), z_dir=(0, 1, 0))      # yerel (u, v) = (x, −z)
    return bd.extrude(pl * bd.Polygon(*[(float(q[0]), float(-q[2])) for q in pts], align=None), float(y1 - y0)).solid()

def porya(ad):
    h, wc = kose(ad); x0, y0 = wc[0], wc[1]; zb = P["zb"]
    ax0 = np.array([x0, y0, P["yuva_z0"]]); ax1 = np.array([x0, y0, P["yuva_z1"]])
    body = cyl(ax0, ax1, P["yuva_dis"] / 2)
    # kollar: yuva dış yüzünden göze
    def kol(eye, axis_eye):
        v = eye - np.array([x0, y0, eye[2]]); v2 = v[:2] / np.linalg.norm(v[:2])
        start = np.array([x0 + v2[0] * (P["yuva_dis"] / 2 - 6), y0 + v2[1] * (P["yuva_dis"] / 2 - 6), np.clip(eye[2], P["yuva_z0"] + 8, P["yuva_z1"] - 8)])
        return bar(start, eye, P["kol_en"], P["kol_derin"])
    body = body + kol(h["LBJ"], "x") + kol(h["UBJ"], "x")
    body = body + cyl(h["LBJ"] - [P["goz_boy"] / 2, 0, 0], h["LBJ"] + [P["goz_boy"] / 2, 0, 0], P["gozdis"] / 2)
    body = body + cyl(h["UBJ"] - [P["goz_boy"] / 2, 0, 0], h["UBJ"] + [P["goz_boy"] / 2, 0, 0], P["gozdis"] / 2)
    # rot/toe kolu
    tro = h["TRo"]
    # B1 (12 Ara, kaptan onayı): rot başı gözü TRo'da, çift kesmeli çatal. Eski: göz TRo'nun 13 mm altında, tek kesme
    # (bump steer ±0,6° / ±25 mm). Yeni: SIKAC 10 M iç bileziği iki yüksek açılı ara burç arasında, çatal plakaları 8 mm.
    body = body + kol(tro, "y")
    v_ = tro - np.array([x0, y0, tro[2]]); v2_ = v_[:2] / np.linalg.norm(v_[:2])
    st_ = np.array([x0 + v2_[0] * (P["yuva_dis"] / 2 - 6), y0 + v2_[1] * (P["yuva_dis"] / 2 - 6), np.clip(tro[2], P["yuva_z0"] + 8, P["yuva_z1"] - 8)])
    d_ = (st_ - tro) / np.linalg.norm(st_ - tro); Y_ = np.array([0, 1.0, 0])
    g2, tp = ROT_CATAL["aralik"] / 2, ROT_CATAL["plaka"]
    body = body + y_levha(tro, d_, -12.0, ROT_CATAL["kok"] + 12, 24.0, tro[1] - g2 - tp, tro[1] + g2 + tp, uc=False)  # çatal kökü bölgesi
    body = body - y_levha(tro, d_, -20.0, ROT_CATAL["kok"], 44.0, tro[1] - g2, tro[1] + g2, uc=False)                # plakalar arası boşluk
    body = body + cyl(tro - Y_ * (g2 + tp), tro - Y_ * g2, P["rot_goz_dis"] / 2) + cyl(tro + Y_ * g2, tro + Y_ * (g2 + tp), P["rot_goz_dis"] / 2)
    # kaliper kulağı (PS-1, 14 Ara): plaka, bağlama yüzü disk ortasından +21,1 (porya tarafı); 2 delik aralık 63,5, delik çizgisi x0 + sx·D1
    zc_ = P["disk_z0"] + P["disk_t"] / 2
    zk = zc_ + PS1["ofset"]                          # kaliper kulak yüzü = porya kulak plakasının iç yüzü
    sx = 1 if ad == "on" else -1       # ön: kaliper arkada (+x); arka: toe kolu arkada olduğu için kaliper önde (−x)
    D1 = P["disk_R"] - PS1["D1_fark"]
    # 16 Ara: plaka delik çizgisinin 14 mm ötesine uzar (7" disk, D1 58,0)
    kul = bd.Box(D1 + 14.0 - 36.0, PS1["aralik"] + 22, 12, align=(bd.Align.MIN if sx > 0 else bd.Align.MAX, bd.Align.CENTER, bd.Align.MIN)).moved(bd.Location((x0 + sx * 36, y0, zk)))
    body = body + kul.solid()
    # delikler
    body = body - cyl([x0, y0, P["yuva_z0"] - 20], [x0, y0, P["yuva_z1"] + 5], P["rul_dis"] / 2)       # rulman yuvası
    body = body + cyl([x0, y0, P["yuva_z0"]], [x0, y0, P["yuva_z0"] + 3.5], P["rul_dis"] / 2, 33.0)   # iç omuz (dayama)
    zr = P["zb"] + P["rul_gen"] / 2                                                                   # rulman dış yüzü 508,5
    body = body - cyl([x0, y0, zr + 0.5], [x0, y0, zr + 0.5 + 2.65], 75.5 / 2)                       # DIN 472 72×2,5 segman kanalı (d2 75,5, m 2,65)
    body = body - cyl(h["LBJ"] - [10, 0, 0], h["LBJ"] + [10, 0, 0], P["goz_ic"] / 2)
    body = body - cyl(h["UBJ"] - [10, 0, 0], h["UBJ"] + [10, 0, 0], P["goz_ic"] / 2)
    body = body - cyl(tro - Y_ * (g2 + tp + 2), tro + Y_ * (g2 + tp + 2), P["rot_delik"] / 2)
    for s in (+1, -1):                                 # Ø8,4 geçiş, M8 cıvata kaliperin dişli kulağına (dört köşe 1,12")
        hc = np.array([x0 + sx * D1, y0 + s * PS1["aralik"] / 2, 0.0])
        body = body - cyl([hc[0], hc[1], zk - 5], [hc[0], hc[1], zk + 20], 4.2)
    # salıncak çatalı plakaları ve rot başı gövdesi için boşluk (montajda iç içe girmesin)
    for e in (h["LBJ"], h["UBJ"]):
        for sxx in (-1, 1):
            body = body - cyl(e + [sxx * 6.25, 0, 0], e + [sxx * 13.5, 0, 0], 16.5)
    tri = h["TRi"]; dtr = (tri - tro) / np.linalg.norm(tri - tro); re_ = tro.copy()     # B1: göz TRo'da
    body = body - cyl(re_, re_ + dtr * 45, 9.0)                                       # rot/toe kolu gövdesi geçişi
    # disk için boşluk: disk zarfının (R+4, disk ±4 mm) porya ile kesişmesini kaldır
    zc = P["disk_z0"] + P["disk_t"] / 2
    body = body - cyl([x0, y0, zc - 6], [x0, y0, zc + 6], P["disk_R"] + 4)
    body = body.solids()[0] if len(body.solids()) else body
    body.label = f"porya_{ad}"; body.color = "#94a3b8"
    return body

def gobek_flansi(ad):
    h, wc = kose(ad); x0, y0 = wc[0], wc[1]
    if ad == "on":   # v3: ön mil ucu M30×1,5 (KM6 kilitleme somunu + MB6 pul), taşıyıcı ve rulman Ø35
        s = cyl([x0, y0, 436], [x0, y0, 452], 15.0) + cyl([x0, y0, 452], [x0, y0, P["zb"] + P["rul_gen"] / 2], P["rul_ic"] / 2)
    else:            # v3: arka mil taşıyıcı iç yüzünde (450) başlar; paket aks somunu + dış saplama yakası ile sıkılır
        s = cyl([x0, y0, P["tasiyici_z0"] + 2.0], [x0, y0, P["zb"] + P["rul_gen"] / 2], P["rul_ic"] / 2)   # Rev E (28 Ara): mil taşıyıcı yüzünden 2 mm geride biter; sıkma kuvveti milden değil rulman iç bileziğinden geçer
    s = s + cyl([x0, y0, P["zb"] + P["rul_gen"] / 2], [x0, y0, P["fl_z0"]], P["boyun"] / 2)
    s = s + cyl([x0, y0, P["fl_z0"]], [x0, y0, P["fl_z1"]], P["fl_cap"] / 2)
    s = s + cyl([x0, y0, P["fl_z1"]], [x0, y0, P["spigot_z1"]], P["spigot"] / 2)
    # v2: boyun–flanş iç köşesine R4, rulman omzuna R0.8 (gerilme yığılması; FEA: radyussuz köşe 360 MPa)
    kenar = lambda r, z: s.edges().filter_by(bd.GeomType.CIRCLE).filter_by(lambda e: abs(e.radius - r) < 0.05 and abs(e.center().Z - z) < 0.05)
    s = s.fillet(6.0, kenar(P["boyun"] / 2, P["fl_z0"]))   # v3b: R6 (arka flanş FEA)
    s = s.fillet(0.8, kenar(P["rul_ic"] / 2, P["zb"] + P["rul_gen"] / 2))
    for i in range(4):
        a = np.radians(45 + 90 * i); c = np.array([x0 + P["pcd"] / 2 * np.cos(a), y0 + P["pcd"] / 2 * np.sin(a)])
        s = s - cyl([c[0], c[1], P["fl_z0"] - 1], [c[0], c[1], P["fl_z1"] + 1], 5.0)
    if ad == "arka":   # v3b: 6×23×28 kamalı delik yalnız iç uçta (450–475, disk taşıyıcı bölgesi); rulman/boyun bölgesi Ø22,5 (cidar 6,25; FEA)
        s = s - cyl([x0, y0, 430], [x0, y0, 475], 14.0) - cyl([x0, y0, 470], [x0, y0, 570], 11.25)
    else:              # ön: Ø16 hafifletme (v3, kama + diş için et)
        s = s - cyl([x0, y0, 430], [x0, y0, 570], 8.0)
    if ad == "on":                                   # DIN 6885 A 10×8 kama kanalı (t1 = 5), taşıyıcı bölgesinde
        # Rev E (28 Ara): kanal Ø10 parmak frezeyle açılır, iki ucu R5 (eskisi keskin köşeydi, işlenemezdi); kama DIN 6885 AB 10×8×22 (dış ucu yuvarlak)
        dt_ = y0 + 12.5; s = s - bd.Box(10, 8, 17, align=(bd.Align.CENTER, bd.Align.MIN, bd.Align.MIN)).moved(bd.Location((x0, dt_, 452))).solid()
        for zz in (452, 469): s = s - cyl([x0, dt_, zz], [x0, dt_ + 8, zz], 5.0)
        s = s - bd.Box(6, 8, 20, align=(bd.Align.CENTER, bd.Align.MIN, bd.Align.MIN)).moved(bd.Location((x0, dt_, 430))).solid()      # MB 6 pulunun iç tırnağı için diş boyunca 6 mm oluk
    for i in range(4):                               # v2: saplamalar arası oyuklar (flanş kenarından R22 yay)
        a = np.radians(90 * i); c = np.array([x0 + 62 * np.cos(a), y0 + 62 * np.sin(a)])
        s = s - cyl([c[0], c[1], P["fl_z0"] - 1], [c[0], c[1], P["fl_z1"] + 1], 22.0)
    s.label = f"gobek_flansi_{ad}"; s.color = "#475569"
    return s

def disk_tasiyici(ad):
    h, wc = kose(ad); x0, y0 = wc[0], wc[1]
    s = cyl([x0, y0, P["tasiyici_z0"]], [x0, y0, P["zb"] - P["rul_gen"] / 2], P["tasiyici_pilot"], P["rul_ic"] / 2)   # 16 Ara: dış Ø50,7 = disk pilotu
    s = s + cyl([x0, y0, P["tasiyici_z0"]], [x0, y0, P["tasiyici_z0"] + 4.5], P["tasiyici_cap"] / 2, P["rul_ic"] / 2)
    if ad == "on":   # göbek tarafı kama kanalı (t2 = 3,3)
        s = s - bd.Box(10, 5.8, 27, align=(bd.Align.CENTER, bd.Align.MIN, bd.Align.MIN)).moved(bd.Location((x0, y0 + 15.0, P["tasiyici_z0"] - 1))).solid()
    else:            # 4×Ø5 pim deliği (dış saplama yakasından fren torku), derinlik 8
        for k in range(PIM["n"]):
            a = np.radians(90 + 360 / PIM["n"] * k)
            s = s - cyl([x0 + PIM["r"] * np.cos(a), y0 + PIM["r"] * np.sin(a), P["tasiyici_z0"] - 1], [x0 + PIM["r"] * np.cos(a), y0 + PIM["r"] * np.sin(a), P["tasiyici_z0"] + 8], PIM["d"] / 2)
    rp = P["disk_pcd"] / 2
    for k in range(4):   # 16 Ara: disk bağlantısı 4 × Ø8,1 geçiş, PCD 76,2; 5/16-24 UNF 12.9 cıvata + iç yüzde kilitli somun (flanş yalnız 4,5 mm, diş açılmaz)
        a = np.radians(45 + 90 * k)
        s = s - cyl([x0 + rp * np.cos(a), y0 + rp * np.sin(a), P["tasiyici_z0"] - 1], [x0 + rp * np.cos(a), y0 + rp * np.sin(a), P["tasiyici_z0"] + 5.5], 4.05)
    s.label = f"disk_tasiyici_{ad}"; s.color = "#64748b"; return s

def disk(ad):
    h, wc = kose(ad); x0, y0 = wc[0], wc[1]; z0 = P["disk_z0"]
    s = cyl([x0, y0, z0], [x0, y0, z0 + P["disk_t"]], P["disk_R"], P["disk_ic"])   # 7" disk; hafifletme delikleri/yarıkları modellenmedi [VARSAYIM]
    rp = P["disk_pcd"] / 2
    for k in range(4):   # 4 × 5/16" (Ø7,94) delik, PCD 3" [Ürün]
        a = np.radians(45 + 90 * k)
        s = s - cyl([x0 + rp * np.cos(a), y0 + rp * np.sin(a), z0 - 1], [x0 + rp * np.cos(a), y0 + rp * np.sin(a), z0 + P["disk_t"] + 1], P["disk_delik"] / 2)
    s.label = f"fren_diski_{ad}"; s.color = "#b91c1c"; return s

def kaliper(ad):
    """Wilwood PS-1 [Ürün: FL40]: gövde 96,3 boy, disk dış çapının 24,5 üstüne çıkar; iki kulak (Ø20,3 boss, 10,4 kalın) bağlama yüzü
    disk ortasından +21,1. Balata yarığı disk ±1 mm. İç ayrıntı (piston, kanal) yok; dış zarf katalog ölçüsünden, eğrilikler sadeleştirildi."""
    h, wc = kose(ad); x0, y0 = wc[0], wc[1]
    zc = P["disk_z0"] + P["disk_t"] / 2; sx = 1 if ad == "on" else -1; R = P["disk_R"]
    D1 = R - PS1["D1_fark"]; r0 = R - PS1["balata_h"] - 4.0; r1 = R + PS1["dis_fark"]
    z0 = zc + PS1["ofset"] - PS1["gen_kulak"]; z1 = z0 + PS1["gen_govde"]        # gövde zc−13,2 … zc+14,5; kulaklar zc+10,7 … zc+21,1
    g = bd.Box(r1 - r0, PS1["boy"], z1 - z0, align=(bd.Align.MIN if sx > 0 else bd.Align.MAX, bd.Align.CENTER, bd.Align.MIN)).moved(bd.Location((x0 + sx * r0, y0, z0))).solid()
    g = g & cyl([x0, y0, z0 - 1], [x0, y0, z1 + 1], r1)                  # dış yay (R + 24,5)
    g = g - cyl([x0, y0, zc - P["disk_t"] / 2 - 1], [x0, y0, zc + P["disk_t"] / 2 + 1], R + 1.5)   # disk yarığı: köprü disk dış çapının üstünde
    for s in (+1, -1):                                                  # kulaklar
        c = np.array([x0 + sx * D1, y0 + s * PS1["aralik"] / 2])
        k = cyl([c[0], c[1], zc + PS1["ofset"] - PS1["kulak_t"]], [c[0], c[1], zc + PS1["ofset"]], PS1["boss"] / 2)
        k = k + bd.Box(abs(r0 - D1) + 2, PS1["boss"], PS1["kulak_t"], align=(bd.Align.MIN if sx > 0 else bd.Align.MAX, bd.Align.CENTER, bd.Align.MIN)).moved(bd.Location((c[0], c[1], zc + PS1["ofset"] - PS1["kulak_t"]))).solid()
        k = k - cyl([c[0], c[1], zc + PS1["ofset"] - PS1["kulak_t"] - 1], [c[0], c[1], zc + PS1["ofset"] + 1], 3.4)   # dört köşe M8×1,25 dişli kulak (1,12")
        g = g + k
    g = g.solids()[0] if len(g.solids()) == 1 else g
    g.label = f"kaliper_PS1_{ad}"; g.color = "#ef4444"; return g

def kilit_somunu(ad):
    """Ön: SKF KM 6 (M30×1,5) kilitleme somunu + MB 6 tırnaklı pul [katalog]. Arka: yok (aks somunu)."""
    if ad != "on": return None
    h, wc = kose(ad); x0, y0 = wc[0], wc[1]
    s = cyl([x0, y0, 442], [x0, y0, 449], 22.5, 15.0) + cyl([x0, y0, 449], [x0, y0, 450], 21.0, 15.0)
    s.label = f"KM6_MB6_kilit_somunu_{ad}"; s.color = "#111827"; return s

def kollu_merkez(ad, fea=False):   # fea=True: radyal M6 delikleri sadeleştirilir (ayak ucu, düşük gerilme; ağ üretimi için)
    h, wc = kose(ad); x0, y0 = wc[0], wc[1]
    z0, z1 = P["km_z0"], P["km_z1"]
    s = cyl([x0, y0, z0], [x0, y0, z1], P["km_dis"] / 2)
    for i in range(P["kol_say"]):
        a = np.radians(90 + 360 / P["kol_say"] * i); u = np.array([np.cos(a), np.sin(a), 0])
        p0 = np.array([x0, y0, (z0 + z1) / 2]) + u * (P["km_dis"] / 2 - 10); p1 = np.array([x0, y0, (z0 + z1) / 2]) + u * P["ayak_r1"]
        s = s + bar(p0, p1, P["kmkol_en"], z1 - z0) if False else s + (bd.Plane(origin=tuple(p0), x_dir=(0, 0, 1), z_dir=tuple(u)) * bd.extrude(bd.Rectangle(z1 - z0, P["kmkol_en"]), float(np.linalg.norm(p1 - p0)))).solid()
        # ayak: r 163–184, z ayak_z0..z1
        foot = bd.Box(P["ayak_r1"] - P["ayak_r0"], P["kmkol_en"], z1 - P["ayak_z0"], align=(bd.Align.MIN, bd.Align.CENTER, bd.Align.MIN))
        foot = foot.moved(bd.Location((0, 0, 0), (0, 0, np.degrees(a)))).moved(bd.Location((x0, y0, P["ayak_z0"]))).moved(bd.Location(tuple(u * P["ayak_r0"])))
        s = s + foot.solid()
    s = s - cyl([x0, y0, z0 - 1], [x0, y0, z1 + 1], P["km_ic"] / 2)
    for i in range(4):
        a = np.radians(45 + 90 * i); c = np.array([x0 + P["pcd"] / 2 * np.cos(a), y0 + P["pcd"] / 2 * np.sin(a)])
        s = s - cyl([c[0], c[1], z0 - 1], [c[0], c[1], z1 + 1], 5.25)
    # jant iç yüzüne uydur: r>jant_r_ic olan kısmı kes
    s = s - (cyl([x0, y0, 400], [x0, y0, 620], 300) - cyl([x0, y0, 400], [x0, y0, 620], P["ayak_r1"]))   # ayak dış yüzü r=184 silindirik (jant iç yüzüne 1 mm şim/cıvata payı)
    for i in (range(P["kol_say"]) if not fea else []):      # v3: her ayakta janta radyal M6 (matkap Ø5, derinlik 14), z = 515 (jant göbek çukuru)
        a = np.radians(90 + 360 / P["kol_say"] * i); u = np.array([np.cos(a), np.sin(a), 0])
        q0 = np.array([x0, y0, 515.0]) + u * (P["ayak_r1"] + 1); q1 = np.array([x0, y0, 515.0]) + u * (P["ayak_r1"] - 14)
        s = s - cyl(q1, q0, 2.5)
    s = s.solids()[0] if len(s.solids()) == 1 else s
    s.label = f"kollu_merkez_{ad}"; s.color = "#0ea5e9"; return s

def rulman(ad):
    """DAC35720033 (Ø35/Ø72 × 33) — porya yuvasında, flanş milinde (Rev C: montajda modellendi)."""
    h, wc = kose(ad); x0, y0 = wc[0], wc[1]
    s = cyl([x0, y0, P["zb"] - P["rul_gen"] / 2], [x0, y0, P["zb"] + P["rul_gen"] / 2], P["rul_dis"] / 2, P["rul_ic"] / 2)
    s = s - gobek_flansi(ad)                                          # iç bilezik pahı (flanş omzu R0,8)
    s.label = f"rulman_DAC35720033_{ad}"; s.color = "#6b7280"; return s

def jant_vidalari(ad):
    """Kollu merkez–jant: her ayakta 1× M6 (ISO 4762, başı jant göbek çukurunda), z = 515."""
    h, wc = kose(ad); x0, y0 = wc[0], wc[1]; s = None
    for i in range(P["kol_say"]):
        a = np.radians(90 + 360 / P["kol_say"] * i); u = np.array([np.cos(a), np.sin(a), 0])
        c = np.array([x0, y0, 515.0])
        v = cyl(c + u * (P["ayak_r1"] - 12), c + u * 190.0, 2.5) + cyl(c + u * 190.0, c + u * 196.0, 5.0)
        s = v if s is None else s + v
    s.label = f"civata_M6_jant_{ad}"; s.color = "#52525b"; return s

def _devir(ad, prof):
    """(z_bağıl, r) profilini teker ekseni etrafında döndürür (sol köşe)."""
    h, wc = kose(ad); x0, y0, zc = wc
    w = bd.Wire.make_polygon([bd.Vector(x0, y0 + r, zc + z) for z, r in prof], close=True)
    return bd.revolve(bd.Face(w), bd.Axis((x0, y0, zc), (0, 0, 1)), 360).solid()

def jant(ad):
    """16×2,15 Al jant kesiti: göbek çukuru r185–190, topuk oturma r200–203, flanşlar r≤214 (|z| 30–33)."""
    dis = [(-33, 214), (-30, 214), (-30, 203), (-20, 203), (-16, 190), (16, 190), (20, 203), (30, 203), (30, 214), (33, 214)]
    ic = [(33, 200), (23, 200), (18, 185), (-18, 185), (-23, 200), (-33, 200)]
    s = _devir(ad, dis + ic)
    h, wc = kose(ad)
    for i in range(P["kol_say"]):                                   # Rev C: radyal M6 delikleri (Ø5 diş dibi temsili)
        a = np.radians(90 + 360 / P["kol_say"] * i); u = np.array([np.cos(a), np.sin(a), 0]); c = np.array([wc[0], wc[1], 515.0])
        s = s - cyl(c + u * 183, c + u * 192, 2.5)
    s.label = f"jant_{ad}"; s.color = "#cbd5e1"; return s

def lastik(ad):
    """Michelin 95/80 R16 kesiti: topuk r203 (jant flanşları arasında, |z|≤30), yan duvar, sırt r279; iç hava boşluğu."""
    dis = [(-30, 203), (30, 203), (30, 214), (33.5, 216), (42, 228), (47.5, 245), (46, 262), (40, 272), (28, 277.5), (0, 279),
           (-28, 277.5), (-40, 272), (-46, 262), (-47.5, 245), (-42, 228), (-33.5, 216), (-30, 214)]
    bos = [(-24, 208), (24, 208), (36, 228), (41, 245), (37, 261), (25, 271), (0, 273.5), (-25, 271), (-37, 261), (-41, 245), (-36, 228)]
    s = _devir(ad, dis) - _devir(ad, bos)
    s = s.solids()[0] if hasattr(s, "solids") else s
    s.label = f"lastik_{ad}"; s.color = "#1f2937"; return s

@model
def porya_on():
    return porya("on")

@model
def porya_arka():
    return porya("arka")

@model
def gobek_flansi_on():
    return gobek_flansi("on")

@model
def kollu_merkez_on():
    return kollu_merkez("on")

@model
def teker_kosesi_on():
    return bd.Compound(children=[porya("on"), gobek_flansi("on"), disk_tasiyici("on"), disk("on"), kaliper("on"),
                                 kollu_merkez("on"), jant("on"), lastik("on")], label="teker_kosesi_on")

@model
def teker_kosesi_arka():
    return bd.Compound(children=[porya("arka"), gobek_flansi("arka"), disk_tasiyici("arka"), disk("arka"), kaliper("arka"),
                                 kollu_merkez("arka"), jant("arka"), lastik("arka")], label="teker_kosesi_arka")


def fea_jant_kolu(ad, aci_derece):
    """FEA yardımcı: jant halkası (çelik, rijit temsil) + temas noktasına inen kol; kollu merkez ayaklarına değer."""
    h, wc = kose(ad); x0, y0 = wc[0], wc[1]
    ring = cyl([x0, y0, 478], [x0, y0, 532], 196, P["ayak_r1"])     # ayak dış yüzüne değer (gerçekte M6 radyal cıvatalarla sıkılır)
    a = np.radians(aci_derece); u = np.array([np.cos(a), np.sin(a), 0])
    p0 = np.array([x0, y0, 505]) + u * 192; p1 = np.array([x0, y0, 505]) + u * 274
    lev = (bd.Plane(origin=tuple(p0), x_dir=(0, 0, 1), z_dir=tuple(u)) * bd.extrude(bd.Rectangle(50, 40), float(np.linalg.norm(p1 - p0)))).solid()
    s = ring + lev
    s = s.solids()[0] if len(s.solids()) == 1 else s
    s.label = "jant_temsil"; return s

@model
def km_fea_kol_arasi():
    km = kollu_merkez("on", fea=True); km.label = "kollu_merkez"
    return bd.Compound(children=[km, fea_jant_kolu("on", 270.0)], label="km_fea")

@model
def km_fea_kol_altta():
    km = kollu_merkez("on", fea=True); km.label = "kollu_merkez"
    return bd.Compound(children=[km, fea_jant_kolu("on", 234.0)], label="km_fea")

@model
def gobek_km_fea():
    """FEA: göbek flanşı + kollu merkez (flanş yüzüne yapışık) + jant temsili; temas iki kol arasında."""
    g = gobek_flansi("on"); g.label = "gobek_flansi"
    km = kollu_merkez("on"); km.label = "kollu_merkez"
    return bd.Compound(children=[g, km, fea_jant_kolu("on", 270.0)], label="gobek_km_fea")

if __name__ == "__main__":
    for f in (porya_on, porya_arka, gobek_flansi_on, kollu_merkez_on, teker_kosesi_on, teker_kosesi_arka, km_fea_kol_arasi, km_fea_kol_altta, gobek_km_fea):
        h = f(); s = h.shape
        print(f.__name__, "hacim", round(s.volume / 1e3, 1), "cm3", "geçerli", s.is_valid)
