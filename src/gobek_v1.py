"""Vaccino göbek/porya v1 (sol köşe; sağ = z aynası). Teker: Michelin 95/80 R16 (Ø558×95) + 16×2.15 Al jant + CNC kollu merkez.
Sabit: porya (7075-T6 CNC), DAC35720033 rulman, kaliper. Dönen: göbek flanşı (42CrMo4 ıslah), disk taşıyıcı, disk Ø160×3.5,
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
    yuva_dis=96.0, yuva_z0=471.0, yuva_z1=510.5,           # porya rulman yuvası
    gozdis=32.0, goz_ic=19.0, goz_boy=12.0,                # GE 10 E gözleri (dış Ø19)
    rot_goz_dis=24.0, rot_delik=10.2, rot_goz_boy=12.0,    # rot başı (SIKAC 10 M) cıvata gözü
    kol_en=16.0, kol_derin=24.0,                           # porya kolları kesiti
    fl_cap=110.0, fl_z0=544.0, fl_z1=552.0, pcd=80.0, saplama=10.0,   # göbek flanşı, 4×M10 PCD80
    spigot=40.0, spigot_z1=558.0, boyun=44.0,
    disk_R=80.0, disk_t=3.5, disk_z0=454.5,                # Ø160×3.5 disk
    tasiyici_z0=450.0, tasiyici_cap=66.0,
    km_z0=552.0, km_z1=572.0, km_ic=41.0, km_dis=124.0,   # kollu merkez (20 mm derin kollar)
    kol_say=5, kmkol_en=26.0, ayak_r0=163.0, ayak_r1=184.0, ayak_z0=510.0,
    jant_r_ic=185.0, jant_r_dis=190.0, jant_z=(472.0, 538.0), flans_r=214.0,
    lastik_r=(203.0, 279.0), lastik_gen=95.0,
)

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
    body = body + kol(tro, "y") + cyl(tro - [0, P["rot_goz_boy"] / 2, 0], tro + [0, P["rot_goz_boy"] / 2, 0], P["rot_goz_dis"] / 2)
    # kaliper kulakları (+x tarafı, disk içeri tarafında): plaka + 2 delik (M8), eksen z
    zk = P["disk_z0"] + P["disk_t"] / 2 + 20.5          # kaliper gövdesinin dış yüzü; kulak bunun dışında
    kul = bd.Box(62, 70, 12, align=(bd.Align.MIN, bd.Align.CENTER, bd.Align.MIN)).moved(bd.Location((x0 + 38, y0, zk)))
    body = body + kul.solid()
    # delikler
    body = body - cyl([x0, y0, P["yuva_z0"] - 20], [x0, y0, P["yuva_z1"] + 5], P["rul_dis"] / 2)       # rulman yuvası
    body = body + cyl([x0, y0, P["yuva_z0"]], [x0, y0, P["yuva_z0"] + 3.5], P["rul_dis"] / 2, 33.0)   # iç omuz (dayama)
    body = body - cyl(h["LBJ"] - [10, 0, 0], h["LBJ"] + [10, 0, 0], P["goz_ic"] / 2)
    body = body - cyl(h["UBJ"] - [10, 0, 0], h["UBJ"] + [10, 0, 0], P["goz_ic"] / 2)
    body = body - cyl(tro - [0, 10, 0], tro + [0, 10, 0], P["rot_delik"] / 2)
    for s in (+1, -1):
        hc = np.array([x0 + 70, y0 + s * 26, 0.0])
        body = body - cyl([hc[0], hc[1], zk - 5], [hc[0], hc[1], zk + 20], 4.2)
    # disk için boşluk: disk zarfının (R+4, disk ±4 mm) porya ile kesişmesini kaldır
    zc = P["disk_z0"] + P["disk_t"] / 2
    body = body - cyl([x0, y0, zc - 6], [x0, y0, zc + 6], P["disk_R"] + 4)
    body = body.solids()[0] if len(body.solids()) else body
    body.label = f"porya_{ad}"; body.color = "#94a3b8"
    return body

def gobek_flansi(ad):
    h, wc = kose(ad); x0, y0 = wc[0], wc[1]
    s = cyl([x0, y0, 440], [x0, y0, P["zb"] + P["rul_gen"] / 2], P["rul_ic"] / 2)          # mil (yatak + somun bölgesi)
    s = s + cyl([x0, y0, P["zb"] + P["rul_gen"] / 2], [x0, y0, P["fl_z0"]], P["boyun"] / 2)
    s = s + cyl([x0, y0, P["fl_z0"]], [x0, y0, P["fl_z1"]], P["fl_cap"] / 2)
    s = s + cyl([x0, y0, P["fl_z1"]], [x0, y0, P["spigot_z1"]], P["spigot"] / 2)
    for i in range(4):
        a = np.radians(45 + 90 * i); c = np.array([x0 + P["pcd"] / 2 * np.cos(a), y0 + P["pcd"] / 2 * np.sin(a)])
        s = s - cyl([c[0], c[1], P["fl_z0"] - 1], [c[0], c[1], P["fl_z1"] + 1], 5.0)
    bore = 26.0 if ad == "arka" else 20.0           # arka: kamalı delik (aks saplaması), ön: hafifletme
    s = s - cyl([x0, y0, 430], [x0, y0, 570], bore / 2)
    s.label = f"gobek_flansi_{ad}"; s.color = "#475569"
    return s

def disk_tasiyici(ad):
    h, wc = kose(ad); x0, y0 = wc[0], wc[1]
    s = cyl([x0, y0, P["tasiyici_z0"]], [x0, y0, P["zb"] - P["rul_gen"] / 2], 25.0, P["rul_ic"] / 2)
    s = s + cyl([x0, y0, P["tasiyici_z0"]], [x0, y0, P["tasiyici_z0"] + 4.5], P["tasiyici_cap"] / 2, P["rul_ic"] / 2)
    s.label = f"disk_tasiyici_{ad}"; s.color = "#64748b"; return s

def disk(ad):
    h, wc = kose(ad); x0, y0 = wc[0], wc[1]; z0 = P["disk_z0"]
    s = cyl([x0, y0, z0], [x0, y0, z0 + P["disk_t"]], P["disk_R"], 27.0)
    s.label = f"fren_diski_{ad}"; s.color = "#b91c1c"; return s

def kaliper(ad):
    h, wc = kose(ad); x0, y0 = wc[0], wc[1]
    zc = P["disk_z0"] + P["disk_t"] / 2
    b = bd.Box(44, 60, 40, align=(bd.Align.MIN, bd.Align.CENTER, bd.Align.MAX)).moved(bd.Location((x0 + 52, y0, zc + 20)))
    b = b.solid(); b.label = f"kaliper_zarfi_{ad}"; b.color = "#ef4444"; return b

def kollu_merkez(ad):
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
    s = s.solids()[0] if len(s.solids()) == 1 else s
    s.label = f"kollu_merkez_{ad}"; s.color = "#0ea5e9"; return s

def jant(ad):
    h, wc = kose(ad); x0, y0 = wc[0], wc[1]; za, zb_ = P["jant_z"]
    s = cyl([x0, y0, za + 4], [x0, y0, zb_ - 4], P["jant_r_dis"], P["jant_r_ic"])
    s = s + cyl([x0, y0, za], [x0, y0, za + 4], P["flans_r"], P["jant_r_ic"]) + cyl([x0, y0, zb_ - 4], [x0, y0, zb_], P["flans_r"], P["jant_r_ic"])
    s.label = f"jant_{ad}"; s.color = "#cbd5e1"; return s

def lastik(ad):
    h, wc = kose(ad); x0, y0 = wc[0], wc[1]
    s = cyl([x0, y0, wc[2] - P["lastik_gen"] / 2], [x0, y0, wc[2] + P["lastik_gen"] / 2], P["lastik_r"][1], P["lastik_r"][0])
    s = s.fillet(15, s.edges().filter_by(bd.GeomType.CIRCLE).filter_by(lambda e: e.radius > 270))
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
    km = kollu_merkez("on"); km.label = "kollu_merkez"
    return bd.Compound(children=[km, fea_jant_kolu("on", 270.0)], label="km_fea")

@model
def km_fea_kol_altta():
    km = kollu_merkez("on"); km.label = "kollu_merkez"
    return bd.Compound(children=[km, fea_jant_kolu("on", 234.0)], label="km_fea")

if __name__ == "__main__":
    for f in (porya_on, porya_arka, gobek_flansi_on, kollu_merkez_on, teker_kosesi_on, teker_kosesi_arka, km_fea_kol_arasi, km_fea_kol_altta):
        h = f(); s = h.shape
        print(f.__name__, "hacim", round(s.volume / 1e3, 1), "cm3", "geçerli", s.is_valid)
