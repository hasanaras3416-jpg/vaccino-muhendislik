"""Fren + pedal modülü (v1, 3 Ara 2026) — Madde 51 / IV-412c.
Pedal hattı: fren pedalı (pivot tabanda, oran 4:1, ped 60×45 = 2700 mm² ≥ 2500) → rijit itme çubuğu → TANDEM ana silindir #1 (5/8").
Elektrikli hat: 12 V DC motor + vidalı mil → TANDEM ana silindir #2 (burun bölmesinde).
Birleşme: her devrede (ön / arka) bir MEKİK VALF (shuttle) — yüksek basınçlı kaynak kaliperi besler.
Park freni: pedal kilit mandalı (dişli segment + mandal, sürücü kemerli erişir, 51f). Gaz pedalı: potansiyometreli (STM32 #1).
Koordinat: şase (X geri, Y yukarı, Z sola), mm. Ölçüler katalog öncesi temsilidir [VARSAYIM]; ürünler seçilince güncellenir."""
import sys
from pathlib import Path
import numpy as np
import build123d as bd
from cad import model
sys.path.insert(0, str(Path(__file__).parent))

def cyl(a, b, r, ri=0.0):
    a, b = np.asarray(a, float), np.asarray(b, float); d = b - a; L = float(np.linalg.norm(d))
    pl = bd.Plane(origin=tuple(a), z_dir=tuple(d / L)); s = bd.Solid.make_cylinder(r, L, pl)
    return s - bd.Solid.make_cylinder(ri, L, pl) if ri > 0 else s
def kutu(c, s): return bd.Box(*s).moved(bd.Location(tuple(c))).solid()

Z_FREN, Z_GAZ = -60.0, -150.0                  # sağ ayak: fren içte, gaz dışta
PIV = np.array([592.0, 30.0])                  # pedal pivotu (x, y)
PED = np.array([632.0, 180.0])                 # ped merkezi (ayak topu)
ROD = PIV + (PED - PIV) * 0.25                 # itme çubuğu bağlantısı → oran 4:1
Y_MC1 = ROD[1]
MC1_X = (ROD[0] - 160.0, ROD[0] - 20.0)        # ana silindir #1 gövdesi (x aralığı)

def taban():
    s = kutu([600, 18, -105], [130, 6, 190])                                   # 6 mm 6061 taban plakası (taban borularına cıvatalı)
    for z in (Z_FREN, Z_GAZ):
        for dz in (-14, 14):
            s = s + kutu([PIV[0], 26, z + dz], [26, 18, 5]) - cyl([PIV[0], PIV[1], z + dz - 4], [PIV[0], PIV[1], z + dz + 4], 4.1)
    s = s + kutu([MC1_X[0] - 4, 45, Z_FREN], [8, 60, 60])                       # ana silindir #1 flanş braketi (ön, silindire dayalı)
    for z in (Z_FREN, Z_GAZ):                                                  # M8 pedal pivot pimleri
        s = s + cyl([PIV[0], PIV[1], z - 17], [PIV[0], PIV[1], z + 17], 4.0)
    s.label = "pedal_kutusu_taban"; s.color = "#94a3b8"; return s

def pedal(z, ad, ped=(45.0, 60.0)):
    u = (PED - PIV) / np.linalg.norm(PED - PIV)
    kol = cyl([PIV[0], PIV[1], z], [PED[0], PED[1], z], 6.0) + cyl([PIV[0], PIV[1], z - 9], [PIV[0], PIV[1], z + 9], 8.0)
    n = np.array([u[1], -u[0]])                                              # ped normali (sürücüye)
    pl = bd.Plane(origin=(PED[0] + n[0] * 4, PED[1] + n[1] * 4, z), x_dir=(u[0], u[1], 0), z_dir=(n[0], n[1], 0))
    kol = kol + bd.Box(ped[1], ped[0], 6).moved(pl.location).solid()
    kol = kol - cyl([PIV[0], PIV[1], z - 10], [PIV[0], PIV[1], z + 10], 4.1)
    if ad == "fren_pedali": kol = kol - cyl([ROD[0], ROD[1], z - 10], [ROD[0], ROD[1], z + 10], 4.0)        # itme çubuğu pim deliği
    kol.label = ad; kol.color = "#475569"; return kol

def ana_silindir(x0, x1, y, z, ad):
    """Tandem ana silindir 5/8": gövde Ø40, flanş, iki çıkış portu, rezervuar."""
    s = cyl([x0, y, z], [x1, y, z], 20.0) + cyl([x1 - 6, y, z], [x1, y, z], 26.0)   # gövde + bağlantı flanşı
    s = s + kutu([x0 + 55, y + 34, z], [70, 28, 34])                           # rezervuar
    s = s + cyl([x0 + 55 - 8, y + 18, z], [x0 + 55 - 8, y + 21, z], 6) + cyl([x0 + 55 + 22, y + 18, z], [x0 + 55 + 22, y + 21, z], 6)
    for xp in (x0 + 25, x0 + 70):                                              # çıkış portları (M10×1, alt)
        s = s + cyl([xp, y - 18, z], [xp, y - 28, z], 7)
    s.label = ad; s.color = "#1d4ed8"; return s

def itme_cubugu():
    d = np.array([ROD[0] - MC1_X[1], ROD[1] - Y_MC1]); d /= np.linalg.norm(d); e = np.array(ROD) - d * 8.5
    s = cyl([MC1_X[1], Y_MC1, Z_FREN], [e[0], e[1], Z_FREN], 4.0)                 # çubuk
    pl = bd.Plane(origin=(float(e[0]), float(e[1]), Z_FREN), x_dir=(float(d[0]), float(d[1]), 0), z_dir=(0, 0, 1))
    s = s + bd.Box(3, 16, 19.5, align=(bd.Align.MAX, bd.Align.CENTER, bd.Align.CENTER)).moved(pl.location).solid()     # çatal tabanı
    for sz in (-1, 1):                                                         # çatal plakaları (kolun iki yanı) + M8 pim
        z0 = Z_FREN + sz * 6.5; z1 = Z_FREN + sz * 9.75
        pz = bd.Plane(origin=(float(e[0]), float(e[1]), min(z0, z1)), x_dir=(float(d[0]), float(d[1]), 0), z_dir=(0, 0, 1))
        s = s + bd.Box(8.5, 16, abs(z1 - z0), align=(bd.Align.MIN, bd.Align.CENTER, bd.Align.MIN)).moved(pz.location).solid()
        s = s + cyl([ROD[0], ROD[1], min(z0, z1)], [ROD[0], ROD[1], max(z0, z1)], 8.0)
    s = s + cyl([ROD[0], ROD[1], Z_FREN - 9.75], [ROD[0], ROD[1], Z_FREN + 9.75], 4.0)
    s.label = "fren_itme_cubugu"; s.color = "#334155"; return s

def pot(z, ad):
    s = cyl([PIV[0], PIV[1], z + 17], [PIV[0], PIV[1], z + 30], 8.0)         # pivot ekseninde döner potansiyometre
    s.label = ad; s.color = "#0f172a"; return s

def park_mandali():
    s = kutu([PIV[0] - 30, 36, Z_FREN + 22], [24, 30, 6])
    s.label = "park_freni_mandali"; s.color = "#64748b"; return s

# ---- elektrikli hat: burun bölmesinde motorlu ana silindir #2 + mekik valf bloğu
MC2 = dict(x0=150.0, x1=300.0, y=60.0, z=110.0)
def motorlu_mc():
    m = MC2
    mc = ana_silindir(m["x0"], m["x1"] - 60, m["y"], m["z"], "fren_ana_silindir_2_motorlu")
    vid = cyl([m["x1"] - 60, m["y"], m["z"]], [m["x1"] - 10, m["y"], m["z"]], 14.0)        # vidalı mil gövdesi
    mot = cyl([m["x1"] - 10, m["y"], m["z"]], [m["x1"] + 20, m["y"], m["z"]], 21.0)        # 12 V DC motor Ø42 (temsili, x ≤ 320)
    br = kutu([(m["x0"] + m["x1"]) / 2, 18, m["z"]], [m["x1"] - m["x0"], 6, 60]) + kutu([m["x0"] + 40, 30, m["z"]], [8, 30, 50]) + kutu([m["x1"] - 40, 30, m["z"]], [8, 30, 50])
    akt = vid + mot; akt.label = "fren_motor_vidali_mil"; akt.color = "#7c3aed"
    br = br - cyl([m["x0"] - 5, m["y"], m["z"]], [m["x1"] - 60, m["y"], m["z"]], 20.0) - cyl([m["x1"] - 60, m["y"], m["z"]], [m["x1"] + 25, m["y"], m["z"]], 21.0)          # beşik: silindir / motor yuvası
    br.label = "fren_motorlu_mc_braketi"; br.color = "#94a3b8"
    return [mc, akt, br]

MV = (475.0, 36.0, 60.0)                       # mekik valf bloğu merkezi — x=475 enine taban borusunun üstünde
def mekik_valfler():
    s = kutu(MV, [36, 30, 70])                                                 # 2 mekik valfli blok (ön/arka devre)
    for z in (40, 80):
        s = s + cyl([MV[0], 51, z], [MV[0], 59, z], 6)
    s.label = "fren_mekik_valf_blogu"; s.color = "#ca8a04"
    b = kutu([MV[0], 18, MV[2]], [50, 6, 80]); b.label = "fren_mekik_valf_braketi"; b.color = "#94a3b8"
    return [s, b]

def parcalar():
    return [taban(), pedal(Z_FREN, "fren_pedali"), pedal(Z_GAZ, "gaz_pedali", ped=(40.0, 55.0)), itme_cubugu(),
            ana_silindir(MC1_X[0], MC1_X[1], Y_MC1, Z_FREN, "fren_ana_silindir_1_pedal"),
            pot(Z_FREN, "fren_pedal_potansiyometresi"), pot(Z_GAZ, "gaz_pedal_potansiyometresi"), park_mandali()] + motorlu_mc() + mekik_valfler()

@model
def fren_modulu():
    return bd.Compound(children=parcalar(), label="fren_modulu")

# ---- fren hatları (3/16" boru Ø4,76 + kaliper uçlarında esnek hortum) — mekanik STEP dışı (ELEKTRIK/hat filtresi)
R_HAT = 2.38
def _hat(noktalar, ad, renk="#b91c1c"):
    P = [np.asarray(p, float) for p in noktalar]; s = None
    for a, b in zip(P, P[1:]):
        seg = cyl(a, b, R_HAT); s = seg if s is None else s + seg
    for p in P[1:-1]:
        s = s + bd.Solid.make_sphere(R_HAT).moved(bd.Location(tuple(p)))
    s.label = ad; s.color = renk; return s

def hat_yollari():
    """Fren hatlarının merkez çizgileri (ad, noktalar, renk) — CAD tüpleri ve site akış animasyonu aynı veriden."""
    out = []
    mc1a, mc1b = (MC1_X[0] + 25, Y_MC1 - 28, Z_FREN), (MC1_X[0] + 70, Y_MC1 - 28, Z_FREN)
    mc2a, mc2b = (MC2["x0"] + 25, MC2["y"] - 28, MC2["z"]), (MC2["x0"] + 70, MC2["y"] - 28, MC2["z"])
    xg = MV[0] - 18                                                            # bloğun giriş yüzü
    out.append(([mc1a, (mc1a[0], 30, Z_FREN), (mc1a[0], 30, -16), (440, 30, -16), (440, 30, 40), (xg, 30, 40)], "fren_hatlari_mc1_on", "#b91c1c"))
    out.append(([mc1b, (mc1b[0], 36, Z_FREN), (mc1b[0], 36, -26), (447, 36, -26), (447, 36, 80), (xg, 36, 80)], "fren_hatlari_mc1_arka", "#b91c1c"))
    out.append(([(mc2a[0], 31, MC2["z"]), (mc2a[0], 28.5, MC2["z"]), (mc2a[0], 28.5, 50), (xg, 28.5, 50)], "fren_hatlari_mc2_on", "#7c3aed"))
    out.append(([(mc2b[0], 31, MC2["z"]), (mc2b[0], 28.5, MC2["z"]), (mc2b[0], 28.5, 72), (xg, 28.5, 72)], "fren_hatlari_mc2_arka", "#7c3aed"))
    for sz, k in ((1, "sol"), (-1, "sag")):                                    # ön devre: blok üstü → y=90 koridoru → kaliper üstü (esnek hortum)
        out.append(([(MV[0], 59, 40), (MV[0], 90, 40), (430, 90, 40), (430, 90, sz * 380), (500, 175, sz * 400), (549, 175, sz * 442), (549, 145, sz * 442)],
                        f"fren_hatlari_on_{k}", "#b91c1c"))
    # Rev D (3 Ara 2026): arka ana hat kabin tabanının ALTINDAN geçer. Ön salıncakların arkasında (x=640), burun sacının kenarından (z=270 > 250) iner,
    # taban sacının altında (sac alt yüzü y=−16,5; hat ekseni y=Y_ALT) arkaya gider; bölme sacını delmez.
    Y_ALT = -24.0
    out.append(([(MV[0], 59, 80), (MV[0], 70, 80), (510, 70, 80), (640, 70, 80), (640, 70, 270), (640, Y_ALT, 270), (2265, Y_ALT, 270)], "fren_hatlari_arka_ana", "#b91c1c"))   # iniş ön salıncak bölgesinin arkasında
    for sz, k in ((1, "sol"), (-1, "sag")):
        yol = [(2265, Y_ALT, 270)] + ([(2265, Y_ALT, -270)] if sz < 0 else []) + [(2265, Y_ALT, sz * 330), (2340, 60, sz * 440), (2366, 115, sz * 456), (2379, 115, sz * 456)]
        out.append((yol, f"fren_hatlari_arka_{k}", "#b91c1c"))
    return out

def hatlar():
    return [_hat(n, ad, renk) for n, ad, renk in hat_yollari()]
