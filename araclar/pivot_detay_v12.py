"""VCN-v12-470 Rev B: salıncak iç pivotu — GE 10 E (23 Ara 2026, kaptan kararı D; Rev A Fiat 124 burcu iptal: sert noktalara sığmadı, DEVIR/20).
Tipik pivot (16 adet, ön/arka, alt/üst aynı): salıncak ucunda kaynaklı yuva (torna parçası Ø30×36, iç Ø19 H7, iki DIN 472-19 segman kanalı),
ortada SKF GE 10 E pres, iki ara burç (Ø14/Ø10,2 × 17,5) iç bilezikten şase kulağı iç yüzüne, şase kulağı çifti (6061 5 mm, çift kesme),
M10×70 10.9 + pullar + nyloc. Ölçüler src/suspansiyon_cad.py (GE, H_YUVA, X_KULAK) ile aynı.
Çalıştır: cad run araclar/pivot_detay_v12.py  →  rapor/plan/cizim/VCN-v12-470_ic_pivot_GE10E.pdf + out/pivot_v12/ic_pivot_tipik.step"""
import sys
from pathlib import Path
import build123d as bd
from cad.eng_drawing import Sheet, eng_drawing
ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "src"))
import suspansiyon_cad as SC
GE = SC.GE; H = SC.H_YUVA; XI, XD = SC.X_KULAK; YR = SC.KOVAN_R
OUT = ROOT / "rapor/plan/cizim"

def z(r, h, z0=0.0, ri=0.0):
    s = bd.Solid.make_cylinder(r, h).moved(bd.Location((0, 0, z0)))
    return s - bd.Solid.make_cylinder(ri, h).moved(bd.Location((0, 0, z0))) if ri else s
def yuva():
    """Yuva + bir bacak borusu ucu (Ø25, temsili). Segman kanalları: GE yüzlerinde Ø20 × 1,1."""
    k = z(YR, 2 * H, -H) + bd.Solid.make_cylinder(12.5, 50).moved(bd.Location((0, YR - 4, 0), (-90, 0, 0)))
    k -= z(GE["D"] / 2, 2 * H + 2, -H - 1)
    for s_ in (1, -1):
        k -= z(10.0, 1.1, s_ * (GE["B"] / 2 + 0.0) - (1.1 if s_ < 0 else 0.0))
    return k
def rulman(): return z(GE["D"] / 2, GE["B"], -GE["B"] / 2, GE["d"] / 2)
def ara(): return z(7.0, XI - GE["B"] / 2, GE["B"] / 2, 5.1) + z(7.0, XI - GE["B"] / 2, -XI, 5.1)
def kulak(sz):
    p = bd.Box(26, 45, XD - XI, align=(bd.Align.CENTER, bd.Align.MAX, bd.Align.MIN)).moved(bd.Location((0, 13, 0)))
    k = (p + bd.Solid.make_cylinder(13, XD - XI)).solid() - bd.Solid.make_cylinder(5.2, XD - XI)
    return k.moved(bd.Location((0, 0, XI if sz > 0 else -XD)))
def civata():
    z0 = -XD - 2.0
    bas = bd.extrude(bd.RegularPolygon(16 / 3 ** 0.5, 6), 6.4).moved(bd.Location((0, 0, z0 - 6.4)))
    gov = z(5, 70, z0)
    pul = z(10, 2.0, z0, 5.3) + z(10, 2.0, XD, 5.3)
    som = bd.extrude(bd.RegularPolygon(16 / 3 ** 0.5, 6), 10).moved(bd.Location((0, 0, XD + 2))) - z(5, 10, XD + 2)
    return gov + bas + pul + som

@eng_drawing(out=str(OUT / "VCN-v12-470_ic_pivot_GE10E.pdf"))
def pivot():
    mont = bd.Compound([yuva(), rulman(), ara(), kulak(1) + kulak(-1), civata()])
    bd.export_step(mont, str(ROOT / "out/pivot_v12/ic_pivot_tipik.step"))
    s = Sheet("A3", scale=1, title="SALINCAK İÇ PİVOTU — GE 10 E", part_number="VCN-v12-470", material="E355+N YUVA · SKF GE 10 E · 6061 KULAK",
              author="OİB VACCİNO", revision="B", general_tolerance="ISO 2768-m",
              revisions=[("A", "2026-12-23", "FIAT 124 BURCU — İPTAL (SIĞMADI)"), ("B", "2026-12-23", "GE 10 E İÇ PİVOT DETAYI (KARAR D)")],
              notes=["16 İÇ PİVOT AYNI (ÖN/ARKA, ALT/ÜST). SERT NOKTALAR DEĞİŞMEDİ (v5).",
                     "YUVA: E355+N / S355 TORNA PARÇASI Ø30×36; İÇ Ø19 H7; GE YÜZLERİNDE İKİ DIN 472-19 SEGMAN KANALI (Ø20 × 1,1). KAYNAKTAN SONRA İÇ ÇAP KONTROL (H7), GEREKİRSE RAYBA.",
                     "BACAK BORULARI YUVAYA TIG a3 SÜREKLİ; YUVA İÇİNE TAŞMAZ. KAYNAK SIRASINDA GE TAKILI DEĞİL (ISI).",
                     "SKF GE 10 E (d10, D19, B9, C6) PRESLE ORTAYA; İKİ SEGMAN. ALTERNATİF: GE 10 C (BAKIM GEREKTİRMEZ, PTFE) — ÖNERİLİR.",
                     "ARA BURÇ ×2: Ø14 / Ø10,2 × 17,5, S355 / 42CrMo4; İÇ BİLEZİKTEN KULAK İÇ YÜZÜNE (EĞİM PAYI ≈8°).",
                     "ŞASE KULAĞI: 6061-T6 5 mm, ÇİFT KESME, İÇ YÜZLER ARASI 44; DELİK Ø10,4.",
                     "CIVATA: ISO 4017 M10×70 10.9 + 2 PUL ISO 7089 + ISO 10511 NYLOC, 60 N·m [VARSAYIM]. GE 10 E İSE MONTAJDA GRESLE; TOZ İÇİN ARA BURÇ–YUVA ARASINA O-HALKA [ÖNERİ]."])
    front, top = s.view(mont, "front", at=(110, 205)), s.view(mont, "top", at=(235, 195))
    front.overall()
    front.dim((-YR, 0, -H), (-YR, 0, H), text="YUVA <>")
    front.dim((0, -35, -XI), (0, -35, XI), text="KULAKLAR ARASI <>")
    top.dim((-GE["D"] / 2, 0, 0), (GE["D"] / 2, 0, 0), text="Ø<> H7", orientation="h")
    top.dim((-YR, 0, 0), (YR, 0, 0), text="Ø<>", orientation="h")
    s.view(mont, "iso", at=(345, 190))
    return s

if __name__ == "__main__":
    print(pivot())
