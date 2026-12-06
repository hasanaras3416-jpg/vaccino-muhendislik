"""Ön yapı (Rev B, 2 Ara 2026): çekme kancası (Madde 46j) + ön darbe emici (Madde 26a, ezilme payı; tavsiye).
Koordinat: şase (X geri, Y yukarı, Z sola; mm). Burun çerçevesi x=0: B001 (y0), B010 (y250), dikmeler z=±250 (Ø30).

ÇEKME KANCASI — 46j: önde, araç ağırlığını taşır, ağız ≥30 mm, rijitse gövdenin altında kalır.
  10 mm EN AW-6061-T6 yatay göz plakası, B001 ve D14 borularının altına kaynaklı; göz Ø35 (dikey eksen), merkez x=−35;
  iki 5 mm dikey takviye (z=±21..26), B001 ön yüzüne kaynaklı. Göz altı y=−25 → yerden 134 mm (45g ≥100).
DARBE EMİCİ — kuralda ayrıca istenmiyor (26a: sürücüyü ön çarpmada koruyan yapı + ezilme payı); tavsiye:
  1,5 mm 5754 darbe plakası x=0 çerçevesine 6× M6 + 5052 Al bal peteği blok 380×200×150 (3/8"-0,0010, σ_ez ≈0,55 MPa)."""
import sys
from pathlib import Path
import numpy as np
import build123d as bd
from cad import model
sys.path.insert(0, str(Path(__file__).parent))

def cyl(a, b, r):
    a, b = np.asarray(a, float), np.asarray(b, float); d = b - a; L = float(np.linalg.norm(d))
    return bd.Solid.make_cylinder(r, L, bd.Plane(origin=tuple(a), z_dir=tuple(d / L)))

KANCA = dict(x_goz=-35.0, R=30.0, delik=35.0, t=10.0, y_ust=-15.0, x_arka=120.0)
EMICI = dict(x0=-15.0, plaka_t=1.5, y0=20.0, y1=265.0, z=265.0, blok=(150.0, 200.0, 380.0), blok_y=(40.0, 240.0))

def cekme_kancasi():
    k = KANCA; yu, ya = k["y_ust"], k["y_ust"] - k["t"]
    pl = bd.Plane(origin=(0, ya, 0), x_dir=(1, 0, 0), z_dir=(0, 1, 0))    # yerel x = şase x, yerel y = şase −z
    prof = bd.make_hull((bd.Pos(k["x_goz"], 0) * bd.Circle(k["R"])).edges() + bd.Rectangle(k["x_arka"] - k["x_goz"], 2 * k["R"], align=(bd.Align.MIN, bd.Align.CENTER)).moved(bd.Location((k["x_goz"], 0))).edges())
    s = bd.extrude(pl * prof, k["t"]).solid()
    s = s - cyl([k["x_goz"], ya - 1, 0], [k["x_goz"], yu + 1, 0], k["delik"] / 2)
    for sz in (1, -1):        # dikey takviyeler: plaka üstünden y=+12'ye, göz önünden B001'e
        s = s + bd.Box(57.0, 27.0, 5.0, align=(bd.Align.MIN, bd.Align.MIN, bd.Align.CENTER)).moved(bd.Location((-62.0, yu, sz * 23.5))).solid()
    s = s.solids()[0] if len(s.solids()) == 1 else s
    s.label = "cekme_kancasi_on"; s.color = "#94a3b8"; return s

def darbe_plakasi():
    e = EMICI
    s = bd.Box(e["plaka_t"], e["y1"] - e["y0"], 2 * e["z"], align=(bd.Align.MAX, bd.Align.MIN, bd.Align.CENTER)).moved(bd.Location((e["x0"], e["y0"], 0))).solid()   # x0−t … x0, boru ön yüzüne oturur
    for y in (40.0, 250.0):                                 # 6× Ø6,5 (M6, perçin somunlu borulara): üst 3, dikmelere 2+1
        for z in (-250.0, 0.0, 250.0):
            if y == 40.0 and z == 0.0: continue
            yy = y if y == 250.0 else 140.0
            s = s - cyl([e["x0"] - 5, yy, z], [e["x0"] + 5, yy, z], 3.25)
    s.label = "on_darbe_plakasi"; s.color = "#cbd5e1"; return s

def darbe_emici():
    e = EMICI; L, H, W = e["blok"]
    s = bd.Box(L, H, W, align=(bd.Align.MAX, bd.Align.MIN, bd.Align.CENTER)).moved(bd.Location((e["x0"] - e["plaka_t"], e["blok_y"][0], 0))).solid()
    s = s.fillet(10.0, s.edges().filter_by(bd.Axis.Y))
    s.label = "on_darbe_emici_bal_petegi"; s.color = "#e5e7eb"; return s

def parcalar(emici=False):   # Rev C: darbe emici kaldırıldı (26a burun kafesiyle karşılanıyor)
    return [cekme_kancasi()] + ([darbe_plakasi(), darbe_emici()] if emici else [])

def hesap(m_kg=218.0):
    """El hesabı: kanca dayanımı ve emici enerji kapasitesi."""
    g = 9.81; k = KANCA; F = 2900.0                       # şase analiziyle aynı tasarım yükü (araç ağırlığı ≈2,14 kN; 1,35×)
    net = 2 * (k["R"] - k["delik"] / 2) * k["t"]; sig_net = F / net
    M = F * np.sin(np.radians(30)) * (abs(k["x_goz"]) + 15)              # 30° aşağı/yan çekişte eğilme kolu B001 önüne
    I = 2 * 5 * 27 ** 3 / 12 + 60 * 10 ** 3 / 12 + 60 * 10 * 15 ** 2       # takviye + plaka (kaba T kesit)
    sig_b = M / (I / 25.0)                                                # M N·mm
    e = EMICI; L, H, W = e["blok"]; sc = 0.55; A = H * W; Fe = sc * A; s_use = 0.75 * L
    E = Fe * s_use / 1e3; v = np.sqrt(2 * E / m_kg)
    return dict(kanca_tasarim_N=F, arac_agirligi_N=round(m_kg * g), net_kesit_MPa=round(sig_net, 1), egilme_30_MPa=round(sig_b, 1),
                HAZ_akma_MPa=103, SF_min=round(103 / max(sig_net, sig_b), 2), emici_kuvvet_kN=round(Fe / 1e3, 1), emici_strok_mm=round(s_use),
                emici_enerji_kJ=round(E / 1e3, 2), karsiladigi_hiz_kmh=round(v * 3.6, 1), ort_yavaslama_g=round(Fe / (m_kg * g), 1),
                emici_kutle_kg=round(A * L * 37e-9 + e["plaka_t"] * (e["y1"] - e["y0"]) * 2 * e["z"] * 2.68e-6, 2))

@model
def on_yapi():
    return bd.Compound(children=parcalar(), label="on_yapi")

if __name__ == "__main__":
    import json
    print(json.dumps(hesap(), ensure_ascii=False))
