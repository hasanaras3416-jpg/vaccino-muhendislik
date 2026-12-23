"""VCN-v12-470: salıncak iç pivotu — Fiat 124 kauçuk-metal burç düzeni (23 Ara 2026, kaptan kararı; sert nokta seçeneği açık, DEVIR/20).
Tipik pivot: salıncak ucunda kaynaklı burç kovanı (E355+N Ø42×5 × 44, iç çap burca pres), burç, şase kulağı çifti (5 mm, çift kesme),
M12×80 10.9 cıvata + pullar + nyloc. Burç ölçüleri ÖLÇÜLMEDİ [VARSAYIM: suspansiyon_cad.BURC].
Çalıştır: cad run araclar/pivot_detay_v12.py  →  rapor/plan/cizim/VCN-v12-470_ic_pivot_fiat124.pdf + out/pivot_v12/ic_pivot_tipik.step"""
import os, sys
from pathlib import Path
import build123d as bd
from cad.eng_drawing import Sheet, eng_drawing
ROOT = Path(__file__).resolve().parent.parent
os.environ["VACCINO_IC_PIVOT"] = "FIAT124"
sys.path.insert(0, str(ROOT / "src"))
import suspansiyon_cad as SC
B = SC.BURC; DK = B["D"] - B["pres"]; KR = SC.KOVAN_R; L = B["L_dis"]; G = B["L_ic"]
OUT = ROOT / "rapor/plan/cizim"

def z(r, h, z0=0.0, ri=0.0):
    s = bd.Solid.make_cylinder(r, h).moved(bd.Location((0, 0, z0)))
    return s - bd.Solid.make_cylinder(ri, h).moved(bd.Location((0, 0, z0))) if ri else s
def kovan():
    """Kovan + bir bacak borusu ucu (Ø25, kovana radyal kaynaklı; temsili)."""
    k = z(KR, L, -L / 2) + bd.Solid.make_cylinder(12.5, 55).moved(bd.Location((0, KR - 4, 0), (-90, 0, 0)))
    return k - z(DK / 2, L + 2, -L / 2 - 1)
def burc():
    return z(DK / 2, L, -L / 2, B["d_ic_kovan"] / 2) + z(B["d_ic_kovan"] / 2, G, -G / 2, B["d_delik"] / 2)
def kulak(sz):
    p = bd.Box(28, 45, 5, align=(bd.Align.CENTER, bd.Align.MAX, bd.Align.MIN)).moved(bd.Location((0, 14, 0)))
    k = (p + bd.Solid.make_cylinder(14, 5)).solid() - bd.Solid.make_cylinder(6.2, 5)
    return k.moved(bd.Location((0, 0, G / 2 if sz > 0 else -G / 2 - 5)))
def civata():
    z0 = -G / 2 - 5 - 2.5                                     # baş altı pul yüzü
    bas = bd.extrude(bd.RegularPolygon(18 / 3 ** 0.5, 6), 7.5).moved(bd.Location((0, 0, z0 - 7.5)))
    gov = z(6, 80, z0)
    pul = z(12, 2.5, z0, 6.4) + z(12, 2.5, G / 2 + 5, 6.4)
    som = bd.extrude(bd.RegularPolygon(18 / 3 ** 0.5, 6), 12).moved(bd.Location((0, 0, G / 2 + 7.5))) - z(6, 12, G / 2 + 7.5)
    return gov + bas + pul + som

@eng_drawing(out=str(OUT / "VCN-v12-470_ic_pivot_fiat124.pdf"))
def pivot():
    kv = kovan(); kv.label = "kovan"; bc = burc(); kl = kulak(1) + kulak(-1); cv = civata()
    mont = bd.Compound([kv, bc, kl, cv])
    bd.export_step(mont, str(ROOT / "out/pivot_v12/ic_pivot_tipik.step"))
    s = Sheet("A3", scale=1, title="SALINCAK İÇ PİVOTU — FIAT 124 BURCU", part_number="VCN-v12-470", material="E355+N Ø42×5 KOVAN · 6061 KULAK",
              author="OİB VACCİNO", revision="A", general_tolerance="ISO 2768-m",
              revisions=[("A", "2026-12-23", "İLK YAYIN: GE 10 E YERİNE FIAT 124 BURCU (SERT NOKTA KARARI AÇIK)")],
              notes=[f"BURÇ: FIAT 124 ALT SALINCAK BURCU (KAUÇUK-METAL). ÖLÇÜLER VARSAYIM: DIŞ Ø{B['D']}, DIŞ BOY {L:.0f}, İÇ KOVAN Ø{B['d_ic_kovan']}×{G:.0f}, DELİK Ø{B['d_delik']}. ÖLÇÜLÜNCE GÜNCELLENİR.",
                     f"KOVAN: E355+N Ø42×5 DİKİŞSİZ BORU, BOY {L:.0f}. İÇ ÇAP = BURÇ DIŞ ÇAPI − 0,15 (ŞİMDİ Ø{DK:.2f} +0,03/0), KAYNAKTAN SONRA TORNA/HONLAMA.",
                     "BACAK BORULARI KOVANA TIG a3 SÜREKLİ; KOVAN İÇİNE TAŞMAZ. KAYNAK SONRASI KOVAN OVALLİĞİ ≤0,05.",
                     "BURÇ PRESLE TAKILIR (YAĞSIZ, SABUNLU SU); DIŞ KOVAN KOVAN UÇLARIYLA HİZALI ±0,5.",
                     f"ŞASE KULAĞI: 6061-T6 5 mm, ÇİFT KESME, İÇ YÜZLER ARASI {G:.0f} (= İÇ KOVAN BOYU, BOŞLUKSUZ); DELİK Ø12,2.",
                     "CIVATA: ISO 4017 M12×80 10.9 + İKİ PUL ISO 7089 + ISO 10511 NYLOC. SIKMA 80 N·m [VARSAYIM, BURÇ ÜRETİCİSİNE GÖRE].",
                     "ÖNEMLİ: CIVATALAR ARAÇ SÜRÜŞ YÜKSEKLİĞİNDE (SÜRÜCÜ + AKÜ YÜKÜ) SIKILIR. SARKIK SIKILIRSA BURÇ ÖN BURULMA ALIR, ARAÇ ≈2 cm YÜKSELİR.",
                     "SERT NOKTA: BU KOVAN BUGÜNKÜ PİVOTLARA SIĞMAZ (ŞASE DİKMESİNE 32 mm); PİVOTLAR 6 mm DIŞA ALINMALI (SEÇENEK A) — DEVIR/20."])
    front, top = s.view(mont, "front", at=(110, 205)), s.view(mont, "top", at=(235, 195))
    front.overall()
    front.dim((-KR, 0, -L / 2), (-KR, 0, L / 2), text="KOVAN <>")
    front.dim((0, -40, -G / 2), (0, -40, G / 2), text="KULAKLAR ARASI <>")
    top.dim((-DK / 2, 0, 0), (DK / 2, 0, 0), text="Ø<> PRES", orientation="h")
    top.dim((-KR, 0, 0), (KR, 0, 0), text="Ø<>", orientation="h")
    s.view(mont, "iso", at=(345, 190))
    return s

if __name__ == "__main__":
    print(pivot())
