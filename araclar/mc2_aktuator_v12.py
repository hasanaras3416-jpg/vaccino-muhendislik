"""MC2 (motorlu ana merkez) aktüatör ünitesi — kavram + kap (gövde) çizimi, 19 Ara 2026.
Hazır kit bulunamadı (DEVIR/19); öneri: SFU1605 bilyalı vidalı mil + BK12 sabit yatak + 57 BLDC 24 V 200 W + 2:1 HTD-3M kayış.
Kuvvet halkası kapalı: MC flanşı → adaptör plaka → U kap yanları → arka plaka → BK12 → vida → somun → itme bloğu → itme çubuğu → MC pistonu
(şaseye eksenel yük gitmez). Yerel eksen: x = itme ekseni (MC flanş yüzü x=0, aktüatör +x tarafında), y yukarı, z yana.
Ölçüler: Wilwood 260-14957 flanş 100×46×10, M8 delik aralığı 81,8–86,4 [Ürün]; SFU1605/BK12/57BLDC tipik katalog ölçüleri [VARSAYIM: üreticiye göre ±2 mm].
Çalıştır: cad run araclar/mc2_aktuator_v12.py → rapor/plan/cizim/VCN-v12-445_mc2_aktuator_unitesi.pdf"""
import sys
from pathlib import Path
import build123d as bd
from cad.eng_drawing import Sheet, eng_drawing
ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "rapor/plan/cizim"; OUT.mkdir(parents=True, exist_ok=True)

T_A, T_R, T_U = 10.0, 10.0, 3.0            # adaptör plaka, arka plaka, U kap sacı
W_IC, H_IC = 64.0, 62.0                     # kap iç genişlik (z) ve yükseklik (y), eksen kap ortasında
X_NUT0, NUT_L, STROK = T_A, 42.0, 30.0      # somun + itme bloğu başlangıcı, somun boyu (SFU1605 tipik), kullanılabilir strok
X_R = X_NUT0 + 14.0 + STROK + NUT_L         # arka plaka iç yüzü (itme bloğu 14)
BK_L, BK_W, BK_H, BK_CH = 25.0, 60.0, 43.0, 25.0     # BK12 [VARSAYIM tipik]: kalınlık 25, genişlik 60, yükseklik 43, eksen yüksekliği 25
X_END = X_R + T_R + BK_L
MZ, MOT = 66.0, (57.0, 57.0, 100.0)        # motor ekseni z ofseti (kayış merkez arası), 57BLDC gövde [VARSAYIM 200 W ≈ 100 mm]
def kutu(c, s): return bd.Box(*s).moved(bd.Location(c))
def sil_x(x0, x1, r, y=0.0, z=0.0, ri=0.0):
    s = bd.Cylinder(r, x1 - x0, rotation=(0, 90, 0)).moved(bd.Location(((x0 + x1) / 2, y, z)))
    return s - bd.Cylinder(ri, x1 - x0 + 1, rotation=(0, 90, 0)).moved(bd.Location(((x0 + x1) / 2, y, z))) if ri else s

def parcalar():
    P = {}
    a = kutu((T_A / 2, 0, 0), (T_A, 70.0, 110.0)) - sil_x(-1, T_A + 1, 12.5)          # adaptör plaka: MC flanşı + kap
    for dz in (-42.0, 42.0):
        a = a - kutu((T_A / 2, 0, dz), (T_A + 2, 8.5, 13.0))                           # M8 oval (81,8–86,4)
    P["A1_adaptor_plaka"] = a
    L = X_R - T_A
    u = kutu((T_A + L / 2, -(H_IC / 2 + T_U / 2), 0), (L, T_U, W_IC + 2 * T_U)) \
        + kutu((T_A + L / 2, 0, W_IC / 2 + T_U / 2), (L, H_IC, T_U)) + kutu((T_A + L / 2, 0, -(W_IC / 2 + T_U / 2)), (L, H_IC, T_U))
    u = u - kutu((T_A + 14 + STROK / 2 + 7, 0, W_IC / 2 + T_U / 2), (STROK + 8, 8.0, T_U + 2))   # yan kızak yarığı (dönme kilidi + pot. kolu)
    P["A2_U_kap"] = u
    r = kutu((X_R + T_R / 2, 0, MZ / 2), (T_R, 70.0, W_IC + 2 * T_U + MZ + 10)) - sil_x(X_R - 1, X_R + T_R + 1, 13.0) - sil_x(X_R - 1, X_R + T_R + 1, 20.0, z=MZ)
    P["A3_arka_plaka"] = r
    P["A4_kapak"] = kutu((T_A + L / 2, H_IC / 2 + 1.0, 0), (L, 2.0, W_IC + 2 * T_U))        # üst kapak 2 mm (sökülebilir)
    P["BK12"] = kutu((X_R + T_R + BK_L / 2, BK_H / 2 - BK_CH, 0), (BK_L, BK_H, BK_W)) - sil_x(X_R + T_R - 1, X_END + 1, 6.0)
    P["SFU1605_vida"] = sil_x(X_NUT0 + 14, X_END + 22, 8.0)
    P["SFU1605_somun"] = sil_x(X_NUT0 + 14, X_NUT0 + 14 + NUT_L, 14.0) + sil_x(X_NUT0 + 14, X_NUT0 + 24, 24.0)
    P["A5_itme_blogu"] = sil_x(X_NUT0, X_NUT0 + 14, 24.0) + kutu((X_NUT0 + 7, 0, W_IC / 2 - 2), (14, 8, 8))   # itme çubuğu yuvası + kilit kulağı
    P["kasnak_40T"] = sil_x(X_END + 4, X_END + 18, 20.0)
    P["kasnak_20T"] = sil_x(X_END + 4, X_END + 18, 10.0, z=MZ)
    P["motor_57BLDC_200W"] = kutu((X_END - MOT[2] / 2, 0, MZ), (MOT[2], MOT[0], MOT[1])) + sil_x(X_END, X_END + 18, 4.0, z=MZ)
    P["itme_cubugu"] = sil_x(-25.0, X_NUT0, 4.0)
    return P

@eng_drawing(out=str(OUT / "VCN-v12-445_mc2_aktuator_unitesi.pdf"))
def aktuator():
    P = parcalar(); m = bd.Compound(children=list(P.values()))
    s = Sheet("A2", scale=1.0, title="MC2 AKTÜATÖR ÜNİTESİ (KAVRAM) — KAP VE YERLEŞİM", part_number="VCN-v12-445", material="KAP: EN AW-6061-T6 (10 / 3 / 2 mm)",
              revision="A", revisions=[("A", "2026-12-19", "İLK YAYIN: KAVRAM, ÖRNEK ÖLÇÜLER")], author="OİB VACCİNO", general_tolerance="ISO 2768-m",
              notes=["AMAÇ: OTONOM FREN İÇİN MC2'Yİ (WILWOOD 260-14957 7/8\") İTMEK. GEREKEN: 47,5 bar → 1,84 kN; ÇALIŞMA STROKU ≈10 mm, EN ÇOK 28 mm; 10 mm ≤0,25 s (≥40 mm/s).",
                     "SATIN ALMA: SFU1605 BİLYALI VİDA (Ø16, ADIM 5) + SOMUN, BK12 SABİT YATAK, 57BLDC 24 V 200 W 0,64 N·m (TEPE 1,9) + SÜRÜCÜ (BLD-750 SINIFI), HTD-3M 20T/40T KAYIŞ (2:1), LİNEER POT. 50 mm VEYA HALL + BASINÇ SENSÖRÜ.",
                     f"HESAP: VİDADA TORK 1,28 N·m (2:1) → F = 2π·T·η/p = 1,45 kN SÜREKLİ, TEPEDE ≈4,3 kN; VİDA HIZI 1500 dev/dk → 125 mm/s. [Hesap, η 0,9]",
                     "KUVVET HALKASI KAPALI: MC FLANŞI → A1 → U KAP → A3 → BK12 → VİDA → SOMUN → A5 → İTME ÇUBUĞU. ŞASEYE YALNIZ AĞIRLIK GİDER (MC2 FLANŞ SORUNU, DEVIR/17, BU PLAKAYLA ÇÖZÜLÜR).",
                     "A1: 10 mm, 2×M8 OVAL (z ±42, 81,8–86,4), Ø25 İTME ÇUBUĞU DELİĞİ. A3: 10 mm, BK12 4×M6 [ÜRÜNE GÖRE]. U KAP 3 mm BÜKÜM, A1/A3'E 4+4 M5. KAPAK 2 mm.",
                     "A5 İTME BLOĞU: SOMUN FLANŞINA 6×M5; YAN KULAK U KAP YARIĞINDA KAYAR (DÖNME KİLİDİ) VE POT. KOLUNU TAŞIR. ENERJİ KESİLİNCE MC YAYI GERİ İTER (BİLYALI VİDA KENDİNİ TUTMAZ) → FREN BIRAKIR.",
                     "[VARSAYIM] SFU1605 SOMUN Ø28/Ø48×42, BK12 25×60×43, MOTOR 57×57×100: ÜRÜN GELİNCE ÖLÇÜLÜR, ÇİZİM GÜNCELLENİR.",
                     f"YERLEŞİM: ÜNİTE MC FLANŞINDAN {X_END + 18:.0f} mm UZAR. ARAÇTA MC2 FLANŞI x 170; KREMAYER x 271'DE BAŞLIYOR → ÜNİTE KREMAYERE GİRER. MC2'NİN YERİ/YÖNÜ YENİDEN SEÇİLMELİ (DEVIR/19)."])
    top, front, right, iso = s.three_views(m, iso=True, gap=40)
    top.overall(); front.overall()
    return s

if __name__ == "__main__":
    print(aktuator())
