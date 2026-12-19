"""MC2 aktüatör ünitesi geometrisi (19 Ara 2026) — SFU1605 + BK12 + 57BLDC 200 W + HTD-3M 2:1, kap 6061.
Yerel eksen: x = itme ekseni (MC flanş yüzü x=0, aktüatör +x), y yukarı, z yana. Ölçüler [VARSAYIM tipik katalog] — araclar/mc2_aktuator_v12.py notları."""
import build123d as bd
T_A, T_R, T_U = 10.0, 10.0, 3.0            # adaptör plaka, arka plaka, U kap sacı
W_IC, H_IC = 64.0, 62.0                     # kap iç genişlik (z) ve yükseklik (y), eksen kap ortasında
X_NUT0, NUT_L, STROK = T_A, 42.0, 30.0      # somun + itme bloğu başlangıcı, somun boyu (SFU1605 tipik), kullanılabilir strok
BK_L, BK_W, BK_H, BK_CH = 25.0, 60.0, 43.0, 25.0     # BK12 [VARSAYIM tipik]: kalınlık 25, genişlik 60, yükseklik 43, eksen yüksekliği 25
X_BK = X_NUT0 + 14.0 + STROK + NUT_L       # BK12 ön yüzü (somun stroku sonunda); 19 Ara Rev C: BK12 A3'ün İÇ yüzünde
X_R = X_BK + BK_L                           # arka plaka iç yüzü
X_END = X_R + T_R                           # arka plaka dış yüzü; kasnaklar dışarıda
MZ, MOT = 66.0, (57.0, 57.0, 100.0)        # motor ekseni z ofseti (kayış merkez arası), 57BLDC gövde [VARSAYIM 200 W ≈ 100 mm]
def kutu(c, s): return bd.Box(*s).moved(bd.Location(c))
def sil_x(x0, x1, r, y=0.0, z=0.0, ri=0.0):
    s = bd.Cylinder(r, x1 - x0, rotation=(0, 90, 0)).moved(bd.Location(((x0 + x1) / 2, y, z)))
    return s - bd.Cylinder(ri, x1 - x0 + 1, rotation=(0, 90, 0)).moved(bd.Location(((x0 + x1) / 2, y, z))) if ri else s

def parcalar():
    """Rev C (19 Ara, zincir bulgusu): motor flanşı A3 iç yüzünde (gövde kabın yanında), BK12 A3 iç yüzünde, kasnaklar A3 dışında;
    itme çubuğu yalnız MC dışında; kasnak delikleri; kızak yarığı kulak stroku boyunca."""
    P = {}
    a = kutu((T_A / 2, 0, 0), (T_A, 70.0, 110.0)) - sil_x(-1, T_A + 1, 12.5)          # adaptör plaka: MC flanşı + kap
    for dz in (-42.0, 42.0):
        a = a - kutu((T_A / 2, 0, dz), (T_A + 2, 8.5, 13.0))                           # M8 oval (81,8–86,4)
    P["A1_adaptor_plaka"] = a
    L = X_R - T_A
    u = kutu((T_A + L / 2, -(H_IC / 2 + T_U / 2), 0), (L, T_U, W_IC + 2 * T_U)) \
        + kutu((T_A + L / 2, 0, W_IC / 2 + T_U / 2), (L, H_IC, T_U)) + kutu((T_A + L / 2, 0, -(W_IC / 2 + T_U / 2)), (L, H_IC, T_U))
    u = u - kutu((X_NUT0 + 7 + STROK / 2, 0, W_IC / 2 + T_U / 2), (STROK + 18, 10.0, T_U + 2))   # yan kızak yarığı: kulak stroku + 2 mm pay
    P["A2_U_kap"] = u
    r = kutu((X_R + T_R / 2, 0, MZ / 2), (T_R, 70.0, W_IC + 2 * T_U + MZ + 10)) - sil_x(X_R - 1, X_END + 1, 7.0) - sil_x(X_R - 1, X_END + 1, 20.0, z=MZ)
    P["A3_arka_plaka"] = r
    P["A4_kapak"] = kutu((T_A + L / 2, H_IC / 2 + 1.0, 0), (L, 2.0, W_IC + 2 * T_U))        # üst kapak 2 mm (sökülebilir)
    P["BK12"] = kutu((X_BK + BK_L / 2, BK_H / 2 - BK_CH, 0), (BK_L, BK_H, BK_W)) - sil_x(X_BK - 1, X_R + 1, 6.0)
    P["SFU1605_vida"] = sil_x(X_NUT0 + 14, X_BK, 8.0) + sil_x(X_BK, X_END + 12, 6.0)        # mil ucu Ø12 yatakta ve kasnakta
    P["SFU1605_somun"] = sil_x(X_NUT0 + 14, X_NUT0 + 14 + NUT_L, 14.0, ri=8.0) + sil_x(X_NUT0 + 14, X_NUT0 + 24, 24.0, ri=14.0)
    P["A5_itme_blogu"] = sil_x(X_NUT0, X_NUT0 + 14, 24.0) + kutu((X_NUT0 + 7, 0, W_IC / 2 - 2), (14, 8, 8))   # itme çubuğu yuvası + kilit kulağı
    P["kasnak_40T"] = sil_x(X_END + 1, X_END + 11, 20.0, ri=6.0)
    P["kasnak_20T"] = sil_x(X_END + 1, X_END + 11, 10.0, z=MZ, ri=4.0)
    P["motor_57BLDC_200W"] = kutu((X_R - MOT[2] / 2, 0, MZ), (MOT[2], MOT[0], MOT[1])) + sil_x(X_R, X_END + 11, 4.0, z=MZ)   # flanş A3 iç yüzünde
    P["itme_cubugu"] = sil_x(0.0, X_NUT0, 4.0)
    return P
