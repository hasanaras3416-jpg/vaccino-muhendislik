"""Fren + pedal modülü (v1, 3 Ara 2026) — Madde 51 / IV-412c.
Pedal hattı: fren pedalı (pivot tabanda, oran 5,5:1 [14 Ara], ped 60×45 = 2700 mm² ≥ 2500) → rijit itme çubuğu → TANDEM ana silindir #1
(Wilwood 260-14957, 7/8"; 14 Ara kaptan onayı, sipariş yok).
Elektrikli hat: 12 V DC motor + vidalı mil → TANDEM ana silindir #2 (burun bölmesinde).
Birleşme: her devrede (ön / arka) bir MEKİK VALF (shuttle) — yüksek basınçlı kaynak kaliperi besler. Arka devrede mekikten sonra ayarlı oransal valf (Wilwood 260-8419, 14 Ara).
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
PEDAL_ORANI = 5.5                              # 14 Ara: 7/8" tandem için (elektrik/hesap_fren_v11.py: 0,8 g'de ≈293 N ayak); eski 4:1 (5/8")
ROD = PIV + (PED - PIV) / PEDAL_ORANI          # itme çubuğu bağlantısı
Y_MC1 = ROD[1]
# Wilwood 260-14957 compact tandem 7/8" [Ürün: Wilwood FL467]: flanştan boy 6,55" (166,4), bore ekseninden yükseklik 3,03" (77,0),
# flanş oval delikli, cıvata aralığı 3,22–3,40" (81,8–86,4), strok 1,10" (27,9), her devrede iki çıkış (iki yandan bağlanabilir), entegre rezervuar.
# Gövde çapı, rezervuar genişliği/boyu ve flanş dış ölçüsü katalogda yok [VARSAYIM]: gövde Ø46, rezervuar 96 × 108, flanş 100×46×10 — ürün gelince ölçülecek.
MC = dict(boy=166.4, yuk=77.0, govde_R=23.0, rez_gen=96.0, rez_boy=108.0, flans=(100.0, 46.0, 10.0), civata=84.0, strok=27.9)   # rez_gen/boy [VARSAYIM]; MC1'de direksiyon kardanı ve milinden ≥2 mm
MC1_X = (ROD[0] - 26.0 - MC["boy"], ROD[0] - 26.0)   # ana silindir #1 gövdesi (x aralığı; x1 = flanş yüzü, itme çubuğu tarafı; arkasında 8 mm bağlama plakası)

def taban():
    s = kutu([600, 18, -105], [130, 6, 190])                                   # 6 mm 6061 taban plakası (taban borularına cıvatalı)
    for z in (Z_FREN, Z_GAZ):
        for dz in (-14, 14):
            s = s + kutu([PIV[0], 26, z + dz], [26, 18, 5]) - cyl([PIV[0], PIV[1], z + dz - 4], [PIV[0], PIV[1], z + dz + 4], 4.1)
    # 14 Ara: MC1 bağlama plakası (8 mm, flanşın arkasında; 2×M8 oval delikli flanş) + iki yan dikme tabana; itme çubuğu deliği Ø12
    xp = MC1_X[1] + 4.0
    pl = kutu([xp, 59, Z_FREN], [8, 46, 100]) + kutu([xp, 28.5, Z_FREN - 45], [8, 15, 10]) + kutu([xp, 28.5, Z_FREN + 45], [8, 15, 10])
    pl = pl - cyl([xp - 5, Y_MC1, Z_FREN], [xp + 5, Y_MC1, Z_FREN], 6.0)
    for dz in (-MC["civata"] / 2, MC["civata"] / 2):
        pl = pl - cyl([xp - 5, Y_MC1, Z_FREN + dz], [xp + 5, Y_MC1, Z_FREN + dz], 4.2)
    s = s + pl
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

def mc_portlari(x0, x1, y, z):
    """Wilwood compact tandem: her devrede bir çıkış (öndeki = ikincil/ön devre, ortadaki = birincil/arka devre), +z yanında. [VARSAYIM konum]"""
    return [(x0 + 30.0, y, z + MC["govde_R"] + 6.0), (x0 + 95.0, y, z + MC["govde_R"] + 6.0)]

def ana_silindir(x0, x1, y, z, ad):
    """Wilwood 260-14957 compact tandem 7/8" (MC1 ve MC2 aynı ürün). x1: bağlama flanşı (itme çubuğu tarafı), gövde −x yönünde."""
    s = cyl([x0, y, z], [x1, y, z], MC["govde_R"])                                     # döküm gövde (bore Ø22,2)
    fl = kutu([x1 - MC["flans"][2] / 2, y, z], [MC["flans"][2], MC["flans"][1], MC["flans"][0]])
    for dz in (-MC["civata"] / 2, MC["civata"] / 2):                                  # oval delikler (3,22–3,40" aralık) — M8
        fl = fl - kutu([x1 - MC["flans"][2] / 2, y, z + dz], [MC["flans"][2] + 2, 8.5, 13.0])
    s = s + fl
    xr0 = x1 - MC["flans"][2] - 8.0 - MC["rez_boy"]                                   # entegre rezervuar (ön/arka hazne) + kapak
    s = s + kutu([xr0 + MC["rez_boy"] / 2, y + (MC["yuk"] - 8) / 2 + 4, z], [MC["rez_boy"], MC["yuk"] - 8, MC["rez_gen"] - 30])
    s = s + kutu([xr0 + MC["rez_boy"] / 2, y + MC["yuk"] - 4, z], [MC["rez_boy"] + 4, 8, MC["rez_gen"]])
    for p in mc_portlari(x0, x1, y, z):                                               # çıkış portları (3/8-24 IF, katalog dişi teyitsiz)
        s = s + cyl([p[0], p[1], p[2] - 10], [p[0], p[1], p[2]], 7)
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
    s = kutu([PIV[0] + 20, 36, Z_FREN + 22], [24, 30, 6])        # 14 Ara: pivotun arkasına (MC1 flanşı ve bağlama plakası önde)
    s.label = "park_freni_mandali"; s.color = "#64748b"; return s

# ---- elektrikli hat: burun bölmesinde motorlu ana silindir #2 + mekik valf bloğu
MC2 = dict(x=110.0, y=60.0, zf=0.0)   # 19 Ara (kaptan onayı, DEVIR/19): MC2 + aktüatör ünitesi ENİNE (z ekseni): flanş z 0, gövde +z (sol), aktüatör −z (sağ);
#   burunda B001 (x 0) ile B019 (x 175) taban borularının üstünde taban plakası. Önceki: boyuna x 3,6–250 (aktüatör kremayere giriyordu).
def _mc2(s, ad=None, renk=None):
    q = s.rotate(bd.Axis.Y, 90).moved(bd.Location((MC2["x"], MC2["y"], MC2["zf"])))   # yerel (x,y,z) → araç (x0+z, y0+y, −x)
    if ad: q.label = ad
    if renk: q.color = renk
    return q
def mc2_nokta(p):
    x, y, z = p; return (MC2["x"] + z, MC2["y"] + y, MC2["zf"] - x)
def motorlu_mc():
    import mc2_aktuator as AK
    P = AK.parcalar(); out = [_mc2(ana_silindir(-MC["boy"], 0.0, 0.0, 0.0, "fren_ana_silindir_2_motorlu"), "fren_ana_silindir_2_motorlu", "#1d4ed8")]
    kap = P["A1_adaptor_plaka"] + P["A2_U_kap"] + P["A3_arka_plaka"] + P["A4_kapak"]
    out.append(_mc2(kap, "fren_mc2_aktuator_kabi", "#94a3b8"))
    out.append(_mc2(P["BK12"] + P["SFU1605_vida"] + P["SFU1605_somun"] + P["A5_itme_blogu"] + P["kasnak_40T"] + P["kasnak_20T"] + P["itme_cubugu"],
                    "fren_mc2_vidali_mil_grubu", "#7c3aed"))
    out.append(_mc2(P["motor_57BLDC_200W"], "fren_mc2_motor_57BLDC", "#4c1d95"))
    # taban plakası (6 mm 6061) B001 ve B019 üstünde + MC gövdesi beşiği + kap altı dayamaları (fren_motorlu_mc_braketi, VCN-v12-440 Rev B)
    yb = -(AK.H_IC / 2 + AK.T_U)                                            # kap alt yüzü (yerel y)
    br = kutu([95.0, 18.0, -30.0], [200.0, 6.0, 300.0])                  # x −5…195, y 15–21, z −180…120
    br = br + kutu([MC2["x"], (21 + MC2["y"] - MC["govde_R"]) / 2 + 0.0, 120.0], [40.0, MC2["y"] - MC["govde_R"] - 21 + 4, 12.0])     # beşik (gövde altı)
    for zz in (-30.0, -120.0):
        br = br + kutu([MC2["x"], (21 + MC2["y"] + yb) / 2, zz], [60.0, MC2["y"] + yb - 21, 12.0])                                   # kap dayaması
    br = br - _mc2(cyl([-MC["boy"] - 1, 0, 0], [1, 0, 0], MC["govde_R"] + 0.5))                   # beşik oyuğu (gövde Ø46 + 1)
    br.label = "fren_motorlu_mc_braketi"; br.color = "#94a3b8"; out.append(br)
    return out

def mc2_portlari():
    return [mc2_nokta(p) for p in mc_portlari(-MC["boy"], 0.0, 0.0, 0.0)]

MV = (475.0, 36.0, 60.0)                       # mekik valf bloğu merkezi — x=475 enine taban borusunun üstünde
def mekik_valfler():
    s = kutu(MV, [36, 30, 70])                                                 # 2 mekik valfli blok (ön/arka devre)
    for z in (40, 80):
        s = s + cyl([MV[0], 51, z], [MV[0], 59, z], 6)
    s.label = "fren_mekik_valf_blogu"; s.color = "#ca8a04"
    b = kutu([MV[0], 18, MV[2]], [50, 6, 80]); b.label = "fren_mekik_valf_braketi"; b.color = "#94a3b8"
    return [s, b]

# ---- arka devre ayarlı oransal valf (14 Ara, kaptan: "Valfi ekle") — Wilwood 260-8419 [Ürün: Wilwood DS-488B rev 06-25-12]:
# en çok %57 basınç düşürme, giriş/çıkış 1/8-27 NPT (3/8-24 ters havşa adaptörleri dahil), 2 × Ø0,250" yan bağlantı deliği aralık 1,00" (25,4),
# kütle 5,2 oz (147 g); ayar 150–1200 psi [Ürün: wilwood.com 260-8419 sayfası]. Gövde ve topuz ölçüleri katalogda yok [VARSAYIM 51×25×25, topuz Ø28×20].
# Yer: mekik valf bloğundan sonra arka ana hatta (MC1 ve MC2 ikisini de düzeltir), burunda x 530–581, sürücü ayağının (x ≥ 628) önünde.
OV = dict(x0=530.0, x1=581.0, y=70.0, z=80.0, a=25.0, topuz_R=14.0, topuz_h=20.0, delik=25.4)
def oransal_valf():
    o = OV; xc = (o["x0"] + o["x1"]) / 2
    g = kutu([xc, o["y"], o["z"]], [o["x1"] - o["x0"], o["a"], o["a"]])
    g = g + cyl([xc, o["y"] + o["a"] / 2, o["z"]], [xc, o["y"] + o["a"] / 2 + o["topuz_h"], o["z"]], o["topuz_R"])          # ayar topuzu (+y, ayar sonrası telle kilitlenir)
    for s in (-1, 1):                                                                                                      # 2 × Ø6,35 yan delik (z yönünde)
        g = g - cyl([xc + s * o["delik"] / 2, o["y"], o["z"] - 20], [xc + s * o["delik"] / 2, o["y"], o["z"] + 20], 3.3)
    g.label = "fren_oransal_valf_arka"; g.color = "#dc2626"
    zt = o["z"] - o["a"] / 2                                                                                               # valfin −z yan yüzü (bağlama yüzü)
    b = kutu([(o["x0"] + o["x1"]) / 2, (18 + o["y"] + 12) / 2, zt - 3], [o["x1"] - o["x0"] + 10, o["y"] + 12 - 18, 6])     # dik kulak (6 mm), ayağa gömülü
    b = b + kutu([(500 + o["x1"] + 5) / 2, 18, zt - 3 + 17], [o["x1"] + 5 - 500, 6, 40])                                     # taban ayağı: mekik valf braketine (x 500) bitişik
    for s in (-1, 1):
        b = b - cyl([xc + s * o["delik"] / 2, o["y"], zt - 8], [xc + s * o["delik"] / 2, o["y"], zt + 1], 3.3)
    b.label = "fren_oransal_valf_braketi"; b.color = "#94a3b8"
    return [g, b]

def parcalar():
    return [taban(), pedal(Z_FREN, "fren_pedali"), pedal(Z_GAZ, "gaz_pedali", ped=(40.0, 55.0)), itme_cubugu(),
            ana_silindir(MC1_X[0], MC1_X[1], Y_MC1, Z_FREN, "fren_ana_silindir_1_pedal"),
            pot(Z_FREN, "fren_pedal_potansiyometresi"), pot(Z_GAZ, "gaz_pedal_potansiyometresi"), park_mandali()] + motorlu_mc() + mekik_valfler() + oransal_valf()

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
    dis = lambda p: (p[0], p[1], p[2] + 3.0)                                  # port yüzünden 3 mm dışarı, sonra iner
    (p1a, p1b), (p2a, p2b) = mc_portlari(MC1_X[0], MC1_X[1], Y_MC1, Z_FREN), mc2_portlari()   # 19 Ara: MC2 enine, portlar +x yüzünde   # 14 Ara: yan çıkışlar (+z)
    mc1a, mc1b = dis(p1a), dis(p1b); dx = lambda p: (p[0] + 3.0, p[1], p[2]); mc2a, mc2b = dx(p2a), dx(p2b)
    xg = MV[0] - 18                                                            # bloğun giriş yüzü
    out.append(([p1a, mc1a, (mc1a[0], 30, mc1a[2]), (mc1a[0], 30, -16), (440, 30, -16), (440, 30, 40), (xg, 30, 40)], "fren_hatlari_mc1_on", "#b91c1c"))
    out.append(([p1b, mc1b, (mc1b[0], 36, mc1b[2]), (mc1b[0], 36, -26), (447, 36, -26), (447, 36, 80), (xg, 36, 80)], "fren_hatlari_mc1_arka", "#b91c1c"))
    out.append(([p2a, mc2a, (mc2a[0] + 12, mc2a[1], mc2a[2]), (mc2a[0] + 12, 28.5, mc2a[2]), (230, 28.5, mc2a[2]), (230, 28.5, 50), (xg, 28.5, 50)], "fren_hatlari_mc2_on", "#7c3aed"))
    out.append(([p2b, mc2b, (mc2b[0] + 22, mc2b[1], mc2b[2]), (mc2b[0] + 22, 34.5, mc2b[2]), (240, 34.5, mc2b[2]), (240, 34.5, 72), (xg, 34.5, 72)], "fren_hatlari_mc2_arka", "#7c3aed"))
    for sz, k in ((1, "sol"), (-1, "sag")):                                    # ön devre: blok üstü → y=90 koridoru → kaliper üstü (esnek hortum)
        out.append(([(MV[0], 59, 40), (MV[0], 90, 40), (430, 90, 40), (430, 90, sz * 380), (500, 175, sz * 400), (549, 175, sz * 442), (549, 145, sz * 442)],
                        f"fren_hatlari_on_{k}", "#b91c1c"))
    # Rev D (3 Ara 2026): arka ana hat kabin tabanının ALTINDAN geçer. Ön salıncakların arkasında (x=640), burun sacının kenarından (z=270 > 250) iner,
    # taban sacının altında (sac alt yüzü y=−16,5; hat ekseni y=Y_ALT) arkaya gider; bölme sacını delmez.
    Y_ALT = -24.0
    out.append(([(MV[0], 59, 80), (MV[0], 70, 80), (OV["x0"], 70, 80)], "fren_hatlari_arka_valf_girisi", "#b91c1c"))   # 14 Ara: oransal valf "IN"
    out.append(([(OV["x1"], 70, 80), (640, 70, 80), (640, 70, 270), (640, Y_ALT, 270), (2265, Y_ALT, 270)], "fren_hatlari_arka_ana", "#b91c1c"))   # iniş ön salıncak bölgesinin arkasında
    for sz, k in ((1, "sol"), (-1, "sag")):
        yol = [(2265, Y_ALT, 270)] + ([(2265, Y_ALT, -270)] if sz < 0 else []) + [(2265, Y_ALT, sz * 330), (2340, 60, sz * 440), (2366, 115, sz * 442), (2379, 115, sz * 442)]   # 14 Ara: PS-1 iç yüzünde biter
        out.append((yol, f"fren_hatlari_arka_{k}", "#b91c1c"))
    return out

def hatlar():
    return [_hat(n, ad, renk) for n, ad, renk in hat_yollari()]
