# /// script
# dependencies = ["cad[build123d]", "scipy"]
# ///
"""VCN-v11-410 Rot iç uç adaptörü (15 Ara 2026, kaptan: "Geçilsin"): Kaz kremayeri iç mafsalı ↔ ön rot.
İç mafsal düzeni [Ürün: Kaz Technologies ETG-0215.A.00 montaj resmi, ETG-0234.C.00 çatal; kaztechnologies.com/steering-rack]:
  kremayer ucu dişi 1/4-28 (iç dişli uzatma) → Kaz Al çatalı (6061-T6, yarık 0,50", delik Ø0,328", pim merkezi taban yüzünden 0,80";
  kremayerle birlikte gelir, 1/4" top hat + cıvata dahil) → 1/4" rot başı, ERKEK 1/4-28 saplı [VARSAYIM: Aurora AM-4 sınıfı; ürün seçilmedi]
  → kontra somun 1/4-28 → BU ADAPTÖR (dişi 1/4-28 UNF sağ | dişi M10×1,25 SOL) → kontra somun M10×1,25 SOL → rot (Ø14 çubuk, iç uç
  erkek M10×1,25 sol, dış uç erkek M10×1,25 sağ → SKF SIKAC 10 M dişi). Rot döndürülünce boy değişir (2,5 mm/tur): toe ayarı sökmeden.
Çatal pimi dikey (y): mafsal sapmasının yatay bileşeni (13,4°) pim etrafında serbest dönüş; rot başına kalan düşey sapma 10,05° [Hesap,
mafsal_aci tarama ızgarası, 15 Ara]. Kötüye kullanım rot kuvveti 2,1 kN (simite 250 N [VARSAYIM], DEVIR/16).
Çalıştır: cad run src/rot_adaptor.py  →  model rot_ic_adaptor + rapor/plan/cizim/VCN-v11-410_rot_ic_adaptor.pdf"""
import math
from pathlib import Path
import build123d as bd
from cad import model
from cad.eng_drawing import Sheet, eng_drawing

INC = 25.4
A = dict(boy=44.0, AF=17.0, pah_D=16.0,
         d14_matkap=5.5, d14_dis_derinlik=14.0, d14_matkap_derinlik=17.0, d14_havsa=7.0,       # 1/4-28 UNF-2B (matkap #3 = 5,41 → 5,5)
         m10_matkap=8.8, m10_dis_derinlik=16.0, m10_matkap_derinlik=19.0, m10_havsa=11.0,       # M10×1,25-LH-6H
         sol_oluk_x=4.0, sol_oluk_d=0.6)                                                       # sol diş tanıtım oluğu (M10 ucunda)

def _altigen(AF, L):
    return bd.extrude(bd.RegularPolygon(AF / 2 / math.cos(math.pi / 6), 6, major_radius=True), L)

def adaptor():
    a = A; L = a["boy"]
    g = _altigen(a["AF"], L)
    r0, r1 = a["pah_D"] / 2, 10.5; h = (r1 - r0) * math.tan(math.radians(30))                     # 30° pah (Ø16), iki uç
    prof = bd.Polyline((0, 0), (r0, 0), (r1, h), (r1, L - h), (r0, L), (0, L), close=True)
    dev = bd.revolve(bd.make_face(bd.Plane.XZ * prof), bd.Axis.Z, 360)
    g = g & dev
    def delik(z0, yon, matkap, derin, havsa):
        pl = bd.Plane.XY.offset(z0) if yon > 0 else bd.Plane(origin=(0, 0, z0), z_dir=(0, 0, -1))
        d = bd.Solid.make_cylinder(matkap / 2, derin, pl) + bd.Solid.make_cone(matkap / 2, 0.0, matkap / 2 / math.tan(math.radians(59)), pl.offset(derin))
        d = d + bd.Solid.make_cone(havsa / 2, matkap / 2, (havsa - matkap) / 2, pl)                                   # 90° havşa
        return d
    g = g - delik(0.0, +1, a["d14_matkap"], a["d14_matkap_derinlik"], a["d14_havsa"])
    g = g - delik(L, -1, a["m10_matkap"], a["m10_matkap_derinlik"], a["m10_havsa"])
    z = L - a["sol_oluk_x"]                                                                                           # sol diş oluğu (V, 0,6 derin)
    oluk = bd.Solid.make_cylinder(30, 1.2, bd.Plane.XY.offset(z - 0.6)) - bd.Solid.make_cylinder(a["AF"] / 2 - a["sol_oluk_d"], 1.2, bd.Plane.XY.offset(z - 0.6))
    g = g - oluk
    g.label = "rot_ic_adaptor"; g.color = "#9ca3af"
    return g

@model
def rot_ic_adaptor():
    return adaptor()

def hesap():
    """[Hesap] 2,1 kN kötüye kullanım (çekme/basma) için gerilmeler."""
    F = 2101.0
    As_14 = 0.7854 * (0.25 - 0.9743 / 28) ** 2 * INC ** 2          # 1/4-28 UNF gerilme alanı (mm²)
    As_m10 = 61.2                                                    # M10×1,25 ince diş (mm²)
    ic_mn = (A["AF"] ** 2 * math.sqrt(3) / 2 - math.pi / 4 * A["m10_matkap"] ** 2)   # M10 tarafı en ince kesit (altıgen − matkap)
    return dict(F_N=F, sap_14_MPa=round(F / As_14), rot_m10_MPa=round(F / As_m10), adaptor_kesit_MPa=round(F / ic_mn, 1),
                not_="42CrMo4 +QT Rp0,2 ≥ 650 MPa (Ø ≤ 40): adaptörde SF > 50; 1/4-28 rot başı sapı ≈90 MPa → rot başı ürününün kopma yükü ≥ 2× 2,1 kN olmalı")

REV = [("A", "2026-12-15", "İLK YAYIN (KAZ İÇ MAFSALI, 1/4-28 ↔ M10 SOL)")]
@eng_drawing(out=str(Path(__file__).resolve().parent.parent / "rapor/plan/cizim/VCN-v11-410_rot_ic_adaptor.pdf"))
def cizim():
    a = A; h = hesap(); L = a["boy"]
    g = adaptor().rotate(bd.Axis.Y, 90)                     # eksen çizimde X: uç A (1/4-28) x = 0, uç B (M10 sol, oluklu) x = 44
    s = Sheet("A3", scale=2.0, title="ROT İÇ UÇ ADAPTÖRÜ 1/4-28 UNF / M10×1,25 SOL", part_number="VCN-v11-410", material="42CrMo4 +QT",
              author="OİB VACCİNO", revision="A", revisions=REV, general_tolerance="ISO 2768-mK",
              notes=["MALZEME: 42CrMo4 +QT (EN 10083-3), ALTIGEN ÇEKME ÇUBUK SW17 VEYA Ø20 ÇUBUKTAN; Rp0,2 ≥ 650 MPa. 4 ADET (2 + 2 YEDEK); SOL VE SAĞ AYNI.",
                     "UÇ A (DÜZ): 1/4-28 UNF-2B SAĞ, DİŞ DERİNLİĞİ 14, MATKAP Ø5,5 DERİNLİK 17. UÇ B (OLUKLU): M10×1,25-LH-6H SOL, DİŞ DERİNLİĞİ 16, MATKAP Ø8,8 DERİNLİK 19.",
                     "SOL DİŞ TANITIMI: UÇ B'DEN 4 mm'DE ÇEVRE V OLUĞU 0,6 DERİN. İKİ UÇTA 90° HAVŞA (Ø7 / Ø11). ALTIGEN KÖŞELERİ 30° PAH (Ø16).",
                     "İKİ DİŞ EKSENİ EŞ EKSENLİ 0,1. YÜZEY: SİYAH OKSİT + YAĞ (VEYA Fe/Zn 8). KESKİN KENARLAR 0,2×45°.",
                     "DÜZEN: KAZ ÇATALI + 1/4\" ROT BAŞI (ERKEK 1/4-28) + KONTRA SOMUN → ADAPTÖR → M10 SOL KONTRA SOMUN → ROT (Ø14, M10 SOL | M10 SAĞ) → SKF SIKAC 10 M.",
                     f"[HESAP] 2,1 kN KÖTÜYE KULLANIM: ADAPTÖR KESİTİ {h['adaptor_kesit_MPa']} MPa (SF > 50); 1/4-28 SAP {h['sap_14_MPa']} MPa; ROT M10 {h['rot_m10_MPa']} MPa.",
                     "DİŞ KAVRAMA EN AZ 1,5d: 1/4-28 ≥ 9,5 mm, M10 ≥ 15 mm (KONTRA SOMUNLAR TORK: 1/4-28 12 N·m, M10 SOL 35 N·m [VARSAYIM]).",
                     "AÇIK: ROT BAŞI ÜRÜNÜ (1/4\", ≥ ±10,1° DÜŞEY SAPMA, TOP HAT İLE) VE ROT ÇUBUĞU PAFTASI; KAZ İÇ MAFSAL KONUMU ↔ TRi ±333 UYUŞMAZLIĞI (DEVIR/15 §3)."])
    top, front, right, iso = s.three_views(g, iso=True)
    front.overall(); top.overall()
    right.hole((L, 0, 0), a["m10_matkap"], depth=a["m10_dis_derinlik"], thread="M10×1,25-LH-6H", label="UÇ B (SOL)", angle=45)
    return s

if __name__ == "__main__":
    print(hesap())
    print(cizim())
