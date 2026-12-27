"""Tahrik imalat resimleri → cizim/tahrik_parcalari.pdf (her parça bir sayfa). Ölçüler modelden ölçülür."""
import sys
from pathlib import Path
import numpy as np
sys.path.insert(0, str(Path(__file__).parent))
from cad.eng_drawing import Sheet, eng_drawing
import tahrik_parca as TP, tahrik_detay as TD

GENEL = "ISO 2768-m"
AY = "CIZEN: Vaccino mekanik (2 Ara 2026)"

def plaka_sayfasi(taraf):
    part = TP.plaka_yerel(taraf); t = TD.T_PLAKA
    sh = Sheet("A2", title=f"MOTOR ASMA PLAKASI - {'SOL' if taraf == 'sol' else 'SAG'}", part_number=f"VAC-TAH-P1-{'L' if taraf == 'sol' else 'R'}",
               material=f"EN AW-6061-T6 LEVHA {t:g} mm", revision="A", general_tolerance=GENEL,
               notes=["LAZER / SU JETI KESIM, DXF: cizim/asma_plaka_%s.dxf" % taraf, "CAPAK ALINACAK, KESKIN KENAR KIRILACAK.",
                      "4xM8 DELIK KONUMU (PCD 62) VARSAYIMDIR: DIFERANSIYEL YAN YUZUNDEN OLCULUP TEYIT EDILECEK.",
                      "ORIJIN: AKS EKSENI (DIFERANSIYEL CIKISI)."] + (["SAG PLAKA: MOTOR GOVDESI ICIN R68.5 BOSLUK (MOTOR D125 + 6 mm)."] if taraf == "sag" else []))
    ust = sh.view(part, "top", at=(260, 250))
    yan = sh.view(part, "front", at=(260, 120))
    ust.overall()
    d = 31 / np.sqrt(2)
    ust.hole((d, d, t), 8.5, thru=True, count=4, angle=30)
    ust.hole((0, 0, t), 46, thru=True, angle=135)
    ust.hole((TD.X_ON - TD.XA, TD.KULAK_V, t), 8.5, thru=True, count=2, angle=150)
    ust.dim((TD.X_ON - TD.XA, TD.KULAK_V, t), (TD.X_ARKA - TD.XA, TD.KULAK_V, t))
    ust.dim((0, 0, t), (TD.X_ARKA - TD.XA, TD.KULAK_V, t), orientation="v")
    ust.dim((-d, -d, t), (d, -d, t)); ust.dim((d, -d, t), (d, d, t))
    yan.dim((104, 0, 0), (104, 0, t), orientation="v")
    return sh

def mil_sayfasi(part, baslik, pn, malzeme, notlar, olculer, delikler):
    sh = Sheet("A3", title=baslik, part_number=pn, material=malzeme, revision="D", general_tolerance=GENEL, notes=notlar,
               revisions=[("D", "2026-12-27", "P7: KOR DELIK 80 + DOLU DIP 10 + HAVA DELIGI (ONCEKI MODELDE KOVAN ILE UC BIRLESMIYORDU)"), ("C", "2026-12-19", "MAFSAL DIN 808 20/42/82 (ONCE 40x104); P6 +35 VE P8 UCU IZ 1080 ICIN (ARAC MODELIYLE ESLESTI)")])
    v = sh.view(part, "front", at=(300, 140)); iso = sh.view(part, "iso", at=(110, 200), scale=0.6, label="ISO (1:1.7)")
    v.overall()
    for (a, b, kw) in olculer: v.dim(a, b, **kw)
    for (c, dd, kw) in delikler: v.hole(c, dd, **kw)
    return sh

@eng_drawing(out="../cizim/tahrik_parcalari.pdf")
def tahrik_cizim():
    s = [plaka_sayfasi("sol"), plaka_sayfasi("sag")]
    L4 = TP.P4_Z[1] - TP.P4_Z[0]; zp4 = TP.PIM_IC[0] - TP.P4_Z[0]
    s.append(mil_sayfasi(TP.p4(), "IC SAPLAMA (DIFERANSIYEL - IC KARDAN)", "VAC-TAH-P4", "ORIJINAL AKS MILINDEN",
        ["ORIJINAL AKS MILININ KAMALI UCU KESILIR; DIFERANSIYELE 30 mm GIRER.", "MAFSAL TARAFI D20 h7, PIM DELIGI D6 H8 (MAFSAL ILE BIRLIKTE DELINIR).",
         "ISLAHLI MILE KAYNAK YAPILMAZ."],
        [((-10, 0, 0), (10, 0, 0), dict(fit="h7")), ((10, 0, 0), (10, 0, zp4), {})],
        [((0, 0, zp4), 6, dict(thru=True, fit="H8"))]))
    L6 = TP.P6_Z1 - TP.P6_Z0; zp6 = TP.PIM_IC[1] - TP.P6_Z0
    s.append(mil_sayfasi(TP.p6(), "KAYAR KAMALI ARA MIL", "VAC-TAH-P6", "42CrMo4 +QT (ISLAH, 28-32 HRC)",
        ["DIS KAMA DIN ISO 14 - 6x16x20, KAMA BOYU 90 mm (KOVAN UCU), YUZEY Ra 0.8.", "PIM UCU D20 h7, PIM DELIGI D6 H8 MAFSAL ILE BIRLIKTE.",
         "KAMA YUZEYINE MoS2 GRES; KOVANDA TEMAS 60 mm, DALMA +/-10 mm.", "TASARIM TORKU 149 N.m (TEKER KAYMA SINIRI): KAMA KOKU 186 MPa, SF 2.0."],
        [((-10, 0, 0), (10, 0, 0), dict(fit="h7")), ((10, 0, 0), (10, 0, zp6), {}), ((10, 0, L6 - 90), (10, 0, L6), dict(text="KAMA <>"))],
        [((0, 0, zp6), 6, dict(thru=True, fit="H8"))]))
    L7a = TP.KOV1 - TP.KOV0; zp7 = TP.PIM_DIS[0] - TP.P7_Z[0]
    s.append(mil_sayfasi(TP.p7(), "KAYAR KOVAN", "VAC-TAH-P7", "42CrMo4 +QT (ISLAH, 28-32 HRC)",
        ["IC KAMA DIN ISO 14 - 6x16x20, KOR DELIK 80 mm (Z 0-80): DALMA EROZYON YA DA VARGEL; BROS GECMEZ. DIPTE D20.5 x 4 TAKIM BOSALTMA.", "Z 80-90 DOLU DIP (REV D, 27 ARA). Z 78: D3 HAVA DELIGI.", "MAFSAL UCU D20 h7, PIM DELIGI D6 H8 MAFSAL ILE BIRLIKTE.",
         "KAMA AGZINA 1x30 PAH; TOZ KECESI/KORUK ILE KORUNUR."],
        [((-10, 0, L7a), (10, 0, L7a), dict(fit="h7")), ((16, 0, 0), (16, 0, L7a), {}), ((16, 0, 0), (16, 0, L7a - TP.P7_DIP), dict(text="DELIK <>"))],
        [((0, 0, zp7), 6, dict(thru=True, fit="H8"))]))
    z0 = TP.P8_Z[0]; zp8 = TP.PIM_DIS[1] - z0
    s.append(mil_sayfasi(TP.p8(), "DIS SAPLAMA (DIS KARDAN - GOBEK FLANSI)", "VAC-TAH-P8", "42CrMo4 +QT (ISLAH, 28-32 HRC)",
        ["KAMA DIN ISO 14 - 6x23x28, BOY 25 (Z 450-475), GOBEK FLANSI (VAC-GBK-FL-R) IC KAMASI ILE ESLESIR. REV B: DEVAMI D22 h11 GOVDE.", "UC DIS M20x1.5-6g; TACLI SOMUN DIN 935 + KOPILYA D4 (DELIK).",
         "D44 YAKA: RULMAN PAKETINI SIKAR (SOMUN TORKU 180 N.m [VARSAYIM, TEYIT]); 3xD6 H8 PIM DELIGI r23 -> DISK TASIYICI (FREN TORKU).",
         "MAFSAL UCU D20 h7, PIM DELIGI D6 H8 MAFSAL ILE BIRLIKTE."],
        [((-10, 0, 0), (10, 0, 0), dict(fit="h7")), ((-14, 0, 450 - z0), (14, 0, 450 - z0), dict(text="KAMA 6x23x28")),
         ((-22, 0, 446 - z0), (22, 0, 446 - z0), {}), ((22, 0, 442 - z0), (22, 0, 450 - z0), {}),
         ((14, 0, 0), (14, 0, 442 - z0), {}), ((14, 0, 450 - z0), (14, 0, 475 - z0), {}), ((-11, 0, 500 - z0), (11, 0, 500 - z0), dict(fit="h11")), ((11, 0, 475 - z0), (11, 0, 560 - z0), {}),
         ((10, 0, 560 - z0), (10, 0, TP.P8_Z[1] - z0), dict(text="M20x1.5 - <>"))],
        [((0, 0, zp8), 6, dict(thru=True, fit="H8"))]))
    return s

if __name__ == "__main__":
    tahrik_cizim()
