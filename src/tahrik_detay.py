"""Vaccino arka tahrik — detay v2 (2 Ara 2026). Sol taraf parçaları; sağ = z aynası (sağ asma plaka motor için ayrı profil).
Kaynaklar: src/aks_mili_v2.py (mafsal yerleşimi, dayanım), src/tahrik.py (birim ölçüleri, VARSAYIMLAR).
Parçalar (imalat):
  P1 asma plaka sol/sağ — 6061-T6 levha, lazer/su jeti, kalınlık T_PLAKA (FEA: src/tahrik_fea.py)
  P2 çapraz boru kulağı — 6061-T6 5 mm, enine borulara (x 2385/2565, y 246) kaynaklı, M8
  P3 motor kelepçesi + askı — 6061-T6 3 mm bant + 5 mm askı, ön enine boruya kaynaklı (motor gövdesinde delik bilinmiyor)
  P4 iç saplama ×2 — orijinal aks milinden kesilir (diferansiyel kaması), Ø20, iç mafsala Ø6 pim
  P5 kardan mafsal ×4 — DIN 808 tekli iğne yataklı, delik 20, Ø42×82 (norelem 23406-20082, 19 Ara)
  P6 kayar kamalı ara mil ×2 — 42CrMo4 QT, DIN ISO 14 6×16×20 dış kama
  P7 kayar kovan ×2 — 42CrMo4 QT, Ø32, iç kama 6×16×20, temas 60 mm
  P8 dış saplama ×2 — 42CrMo4 QT, Ø20 mafsal ucu / Ø54 yaka / 6×23×28 kama (25 mm) / Ø22 gövde / M20×1,5
  P9 taçlı somun M20×1,5 + kopilya ×2; P10 kardan körüğü ×4; P11 mil muhafazası (1 mm Al U kanal) ×2
  P12 faz ve akü kabloları (4 mm²) — güzergâh"""
import sys
from pathlib import Path
import numpy as np
import build123d as bd
from cad import model
sys.path.insert(0, str(Path(__file__).parent))
import tahrik as TH, surucu_karti as SK

XA, YA = TH.XA, TH.YA
A2 = TH.T["a"] / 2                          # keçe yüzü z
T_PLAKA = 6.0
Z_IC, Z_DIS, MAF_L, MAF_D = 125.0, 396.0, 82.0, 42.0   # src/aks_mili_v2.py. 19 Ara: gerçek DIN 808 iğneli tekli 20/42/82 [Ürün: norelem 23406-20082] (önce Ø40×104 temsili)
X_ON, X_ARKA, Y_BORU = 2385.0, 2565.0, 246.0
KULAK_V = 101.0                             # kulak deliği: aks ekseninden yukarı (y = 216)
MOTOR = TH.motor_merkez(); MOTOR_R = TH.T["c"] / 2


def cyl(a, b, r, ri=0.0):
    return TH.cyl(a, b, r, ri)


def _zarf(daireler):
    pts = []
    for (cu, cv, r) in daireler:
        a = np.linspace(0, 2 * np.pi, 90, endpoint=False)
        pts += list(zip(cu + r * np.cos(a), cv + r * np.sin(a)))
    P = np.array(pts)
    P = P[np.lexsort((P[:, 1], P[:, 0]))]

    def cross(o, a, b):
        return (a[0] - o[0]) * (b[1] - o[1]) - (a[1] - o[1]) * (b[0] - o[0])
    lo, hi = [], []
    for p in P:
        while len(lo) >= 2 and cross(lo[-2], lo[-1], p) <= 0:
            lo.pop()
        lo.append(tuple(p))
    for p in P[::-1]:
        while len(hi) >= 2 and cross(hi[-2], hi[-1], p) <= 0:
            hi.pop()
        hi.append(tuple(p))
    return lo[:-1] + hi[:-1]


def keskin_yuvarla(yuz, r=4.0, esik=20.0):
    """Yüzün yalnız keskin (>esik°) köşelerini yuvarlatır; olmazsa daha küçük yarıçap dener."""
    vs = []
    for v in yuz.vertices():
        es = [e for e in yuz.edges() if (e.start_point() - bd.Vector(v)).length < 1e-6 or (e.end_point() - bd.Vector(v)).length < 1e-6]
        if len(es) != 2:
            continue
        t = [e.tangent_at(0 if (e.start_point() - bd.Vector(v)).length < 1e-6 else 1) for e in es]
        if np.degrees(np.arccos(np.clip(abs(t[0].dot(t[1])), 0, 1))) > esik:
            vs.append(v)
    for rr in (r, r / 2, r / 4):
        try:
            return bd.fillet(vs, rr) if vs else yuz
        except Exception:
            pass
    return yuz


def plaka_profili(taraf):
    """2B profil, u = x − XA, v = y − YA (aks ekseni orijinde)."""
    ears = [(X_ON - XA, KULAK_V), (X_ARKA - XA, KULAK_V)]
    kenarlar = bd.Circle(45.0).edges() + sum([(bd.Pos(u, v) * bd.Circle(14.0)).edges() for u, v in ears], bd.ShapeList())
    f = bd.make_hull(kenarlar)                                  # gerçek yaylardan dışbükey zarf (teğet doğrular)
    ic = bd.offset(f, -14.0)
    ic = ic - bd.Circle(55.0)
    for u, v in ears:
        ic = ic - bd.Pos(u, v) * bd.Circle(26.0)
    if taraf == "sag":     # motor gövdesi (Ø125) + 6 mm boşluk plakadan çıkarılır
        f = f - bd.Pos(MOTOR[0] - XA, MOTOR[1] - YA) * bd.Circle(MOTOR_R + 6.0)
        f = keskin_yuvarla(f.faces()[0] if hasattr(f, "faces") else f, 6.0)
        ic = ic - bd.Pos(MOTOR[0] - XA, MOTOR[1] - YA) * bd.Circle(MOTOR_R + 20.0)
    yuv = []
    for yuz in (ic.faces() if hasattr(ic, "faces") else [ic]):              # hafifletme köşeleri R4 (gerilme yığılması)
        yuv.append(keskin_yuvarla(yuz, 4.0))
    for yuz in yuv:
        f = f - yuz
    f = f - bd.Circle(23.0)                                                    # keçe/aks geçişi Ø46
    for k in range(4):                                                         # 4×Ø8,5 (M8) PCD62 [VARSAYIM]
        a = np.radians(45 + 90 * k)
        f = f - bd.Pos(31 * np.cos(a), 31 * np.sin(a)) * bd.Circle(4.25)
    for u, v in ears:
        f = f - bd.Pos(u, v) * bd.Circle(4.25)
    return f


def plaka(taraf):
    s_ = 1 if taraf == "sol" else -1
    f = plaka_profili(taraf)
    sol = bd.extrude(f, T_PLAKA)
    sols = sol.solids()
    sol = sols[0] if len(sols) == 1 else bd.Compound(children=list(sols))
    z0 = A2 if s_ > 0 else -A2 - T_PLAKA
    sol = sol.moved(bd.Location((XA, YA, z0)))
    sol.label = f"P1_asma_plaka_{taraf}"
    sol.color = "#a3a3a3"
    return sol


def kulaklar(taraf):
    s_ = 1 if taraf == "sol" else -1
    out = []
    z0 = A2 + T_PLAKA if s_ > 0 else -A2 - T_PLAKA - 5.0
    for x in (X_ON, X_ARKA):
        h = Y_BORU - (YA + KULAK_V) + 14
        k = bd.Box(36, h, 5, align=(bd.Align.CENTER, bd.Align.MAX, bd.Align.MIN)).moved(bd.Location((x, Y_BORU, z0))).solid()
        k = k - cyl([x, YA + KULAK_V, z0 - 1], [x, YA + KULAK_V, z0 + 6], 4.25)
        k.label = f"P2_kulak_{taraf}_{int(x)}"
        k.color = "#94a3b8"
        out.append(k)
    return out


def motor_kelepcesi():
    zc = -A2 - TH.T["b"] + 22                                   # motor dış ucundan 46 mm içeride
    bant = cyl([MOTOR[0], MOTOR[1], zc - 12.5], [MOTOR[0], MOTOR[1], zc + 12.5], MOTOR_R + 3, MOTOR_R)
    xs = X_ON - 5
    aski = bd.Box(30, Y_BORU - (MOTOR[1] + MOTOR_R) + 2, 5, align=(bd.Align.CENTER, bd.Align.MIN, bd.Align.CENTER)).moved(
        bd.Location((xs, MOTOR[1] + MOTOR_R, zc))).solid()
    s = bant + aski
    s.label = "P3_motor_kelepcesi_aski"
    s.color = "#94a3b8"
    return s


def mafsal(zc, s_):
    """DIN 808 tipi tek kardan: iki göbek Ø40 + haç (temsili)."""
    g1 = cyl([XA, YA, s_ * (zc - MAF_L / 2)], [XA, YA, s_ * (zc - 6)], MAF_D / 2)
    g2 = cyl([XA, YA, s_ * (zc + 6)], [XA, YA, s_ * (zc + MAF_L / 2)], MAF_D / 2)
    hac = bd.Box(MAF_D + 4, MAF_D + 4, 12).moved(bd.Location((XA, YA, s_ * zc))).solid()
    s = g1 + g2 + hac
    for z0, z1 in ((zc - MAF_L / 2 - 1, zc - MAF_L / 2 + 25), (zc + MAF_L / 2 - 25, zc + MAF_L / 2 + 1)):   # Ø20 göbek delikleri
        s = s - cyl([XA, YA, s_ * z0], [XA, YA, s_ * z1], 10.05)
    for zz in (zc - MAF_L / 2 + 10, zc + MAF_L / 2 - 10):        # Ø6 pim delikleri
        s = s - cyl([XA, YA - 25, s_ * zz], [XA, YA + 25, s_ * zz], 3.0)
    return s


def mil_zinciri(taraf):
    s_ = 1 if taraf == "sol" else -1
    out = []

    def z(v):
        return s_ * v

    def ekle(sh, ad, renk):
        sh.label = f"{ad}_{taraf}"
        sh.color = renk
        out.append(sh)
    ekle(cyl([XA, YA, z(A2 - 10)], [XA, YA, z(Z_IC - MAF_L / 2 + 25)], 10), "P4_ic_saplama", "#57534e")   # 30 mm diferansiyelde, 25 mm mafsalda
    for zc, ad in ((Z_IC, "P5_kardan_ic"), (Z_DIS, "P5_kardan_dis")):
        ekle(mafsal(zc, s_), ad, "#334155")
    z_mil0 = Z_IC + MAF_L / 2 - 25                       # ara mil iç mafsala 25 mm (Ø6 pim)
    z_kovan1 = Z_DIS - MAF_L / 2 - 2                     # kovan gövdesi dış mafsal göbeğinin 2 mm önünde biter
    z_kovan0 = z_kovan1 - 90
    ekle(cyl([XA, YA, z(z_mil0)], [XA, YA, z(z_kovan0 + 75)], 10), "P6_kayar_ara_mil", "#78716c")   # kovanda 75 mm (60 temas + dalma)
    kov = cyl([XA, YA, z(z_kovan0)], [XA, YA, z(z_kovan1 - 10)], 16, 10) + cyl([XA, YA, z(z_kovan1 - 10)], [XA, YA, z(z_kovan1)], 16) + cyl([XA, YA, z(z_kovan1)], [XA, YA, z(z_kovan1 + 27)], 10)
    ekle(kov, "P7_kayar_kovan", "#a8a29e")               # Ø20 ucu dış mafsala 25 mm (Ø6 pim)
    dis = cyl([XA, YA, z(Z_DIS + MAF_L / 2 - 25)], [XA, YA, z(442)], 10) + cyl([XA, YA, z(442)], [XA, YA, z(450)], 27) \
        + cyl([XA, YA, z(450)], [XA, YA, z(475)], 14) + cyl([XA, YA, z(475)], [XA, YA, z(556)], 11) + cyl([XA, YA, z(556)], [XA, YA, z(579)], 10)   # v3: Ø44 yaka; v3b: 6×23×28 kama yalnız 450–475, sonra Ø22 gövde
    for k in range(4):                                   # yakada 4×Ø5 pim deliği (taşıyıcıya), PCD 43 (Rev E, 28 Ara)
        a = np.radians(90 + 90 * k); px, py = XA + 21.5 * np.cos(a), YA + 21.5 * np.sin(a)
        dis = dis - cyl([px, py, z(441)], [px, py, z(451)], 2.5)
    ekle(dis, "P8_dis_saplama", "#57534e")
    ekle(cyl([XA, YA, z(561)], [XA, YA, z(577)], 15, 10.1), "P9_tacli_somun_M20x1.5", "#1f2937")
    ekle(cyl([XA, YA, z(558)], [XA, YA, z(561)], 18.5, 10.5), "P9b_pul_M20", "#9ca3af")          # Rev E: Ø22 gövde flanştan 2 mm uzundu, somun omuza dayanıp flanşı sıkmıyordu
    pim = None
    for k in range(4):                                   # P13 pim ISO 8734 Ø5×16 (yaka 8 + taşıyıcı 8)
        a = np.radians(90 + 90 * k); px, py = XA + 21.5 * np.cos(a), YA + 21.5 * np.sin(a)
        pp = cyl([px, py, z(442)], [px, py, z(458)], 2.48); pim = pp if pim is None else pim + pp
    ekle(pim, "P13_pim_D5x16_x4", "#9ca3af")
    for i, zc in enumerate((Z_IC, Z_DIS)):
        kor = cyl([XA, YA, z(zc - 30)], [XA, YA, z(zc + 30)], 36, 33) + cyl([XA, YA, z(zc - 36)], [XA, YA, z(zc - 30)], 36, MAF_D / 2) \
            + cyl([XA, YA, z(zc + 30)], [XA, YA, z(zc + 36)], 36, MAF_D / 2)          # 19 Ara: kelepçe iç çapı mafsal göbeğine (Ø42)          # Rev C: uçlar mafsal göbeğine (Ø40) kelepçeli
        ekle(kor, f"P10_kardan_korugu_{'ic' if i == 0 else 'dis'}", "#111827")
    z_a, z_b = sorted((z(A2 + T_PLAKA), z(Z_DIS - 40)))                 # Rev C: asma plakasının dış yüzüne dayalı, 2× M5 ile bağlı
    ust = bd.Box(80, 1.0, z_b - z_a).moved(bd.Location((XA, YA + 57, (z_a + z_b) / 2))).solid()
    on = bd.Box(1.0, 112, z_b - z_a).moved(bd.Location((XA - 40, YA + 1, (z_a + z_b) / 2))).solid()
    arka = bd.Box(1.0, 112, z_b - z_a).moved(bd.Location((XA + 40, YA + 1, (z_a + z_b) / 2))).solid()
    ekle(ust + on + arka, "P11_mil_muhafazasi", "#cbd5e1")
    return out


def kablo(noktalar, r, ad, renk):
    s = None
    for a, b in zip(noktalar, noktalar[1:]):
        seg = cyl(a, b, r) + bd.Solid.make_sphere(r).moved(bd.Location(tuple(b)))
        s = seg if s is None else s + seg
    s.label = ad
    s.color = renk
    return s


def kablolar():
    out = []
    kx = SK.KX0 + 30
    for i, (X, Y) in enumerate(((27.5, 9), (63.5, 9), (99.5, 9))):   # faz A/B/C
        p = SK.kart2arac(X, Y, 8)
        yol = [(kx, p[1], -125.0), (kx, p[1], -150.0 - 10 * i), (2300.0, 196.0 + 6 * i, -150.0 - 10 * i),
               (2360.0, 196.0 + 6 * i, -135.0 - 12 * i)]
        out.append(kablo(yol, 4.5, f"P12_faz_kablosu_{'ABC'[i]}", ["#dc2626", "#facc15", "#2563eb"][i]))
    for i, X in enumerate((4.0, 16.0)):                               # akü +/− (kutu rakorları)
        p = SK.kart2arac(X, 0, 8)
        yol = [(kx, p[1], -125.0), (kx, p[1], -175.0 - 12 * i), (kx, 28.0, -175.0 - 12 * i), (2560.0, 28.0, -175.0 - 12 * i),
               (2566.0, 70.0, -110.0 - 40 * i)]                  # muhafazanın altından (y 28), akü uçları 40 mm ayrık
        out.append(kablo(yol, 4.5, f"P12_aku_kablosu_{'arti' if i == 0 else 'eksi'}", ["#b91c1c", "#111827"][i]))
    return out


def detay_parcalari():
    p = [TH.birim(), motor_kelepcesi()] + kablolar()
    for t in ("sol", "sag"):
        p += [plaka(t)] + kulaklar(t) + mil_zinciri(t)
    return p


@model
def tahrik_detay():
    return bd.Compound(children=detay_parcalari(), label="tahrik_detay")


@model
def gorsel_tahrik_detay():
    """Ekran: Y-yukarı → Z-yukarı."""
    import sase_konfig
    yakin = [c for c in sase_konfig.kur(True).children if c.bounding_box().min.X < 2650 and c.bounding_box().max.X > 2300
             and c.bounding_box().min.Y > 200]
    return bd.Compound(children=detay_parcalari() + yakin, label="tahrik_gorsel").rotate(bd.Axis.X, 90)


@model
def asma_plaka_sol():
    return plaka("sol")


@model
def asma_plaka_sag():
    return plaka("sag")


@model
def asma_plaka_sol_2b():
    f = plaka_profili("sol")
    f.label = "asma_plaka_sol"
    return f


@model
def asma_plaka_sag_2b():
    f = plaka_profili("sag")
    f.label = "asma_plaka_sag"
    return f


if __name__ == "__main__":
    for fn in (tahrik_detay, gorsel_tahrik_detay, asma_plaka_sol, asma_plaka_sag, asma_plaka_sol_2b, asma_plaka_sag_2b):
        print(fn.__name__, fn().id)
