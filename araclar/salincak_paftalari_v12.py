"""Salıncak paftaları (23 Ara 2026): ön VCN-v11-210 Rev D / 220 Rev C, arka VCN-v12-230 Rev B (25 Ara: t4 takviyesi) / 240 Rev A.
Rev D: iç pivot GE 10 E detayı (yuva iç Ø19 H7, VCN-v12-470); ön alt: amortisör kulağı taban plakası 100 mm + bacağa alt yarım kovan (FEA SF ≥2).
Girdi: araclar/salincak_v12.py'nin STEP'leri (out/pivot_v12/). Çalıştır: cad run araclar/salincak_paftalari_v12.py [ad_öneki]"""
import sys, json
from pathlib import Path
import build123d as bd
from cad.eng_drawing import Sheet, eng_drawing

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "out/pivot_v12"; OUT = ROOT / "rapor/plan/cizim"
KIN = json.loads((ROOT / "out/susp_kinematik_v5.json").read_text())

def oku(ad):
    s = bd.import_step(str(SRC / f"{ad}.step"))
    s = s.solids()[0] if len(s.solids()) == 1 else s
    try:                                            # boru kesişimlerindeki küçük kenar/yüzler çizim doğrulamasını bozuyor
        from OCP.ShapeUpgrade import ShapeUpgrade_UnifySameDomain
        from OCP.BRepAlgoAPI import BRepAlgoAPI_Defeaturing
        u = ShapeUpgrade_UnifySameDomain(s.wrapped, True, True, True); u.Build(); q = bd.Shape.cast(u.Shape())
        kucuk = [fc for fc in q.faces() if fc.area < 2.0]
        if kucuk:
            d = BRepAlgoAPI_Defeaturing(); d.SetShape(q.wrapped)
            for fc in kucuk: d.AddFaceToRemove(fc.wrapped)
            d.SetRunParallel(False); d.Build()
            if d.IsDone(): q = bd.Shape.cast(d.Shape())
        from OCP.ShapeFix import ShapeFix_Shape, ShapeFix_Wireframe
        w = ShapeFix_Wireframe(q.wrapped); w.SetPrecision(0.1); w.ModeDropSmallEdges = True; w.FixSmallEdges(); w.FixWireGaps()
        f = ShapeFix_Shape(w.Shape()); f.Perform(); q2 = bd.Shape.cast(f.Shape())
        if q2.bounding_box().size.length < 1.05 * q.bounding_box().size.length: q = q2
        if abs(q.volume - s.volume) < 0.002 * s.volume: s = q
    except Exception as e: print("temizlik atlandı", ad, e)
    return s.rotate(bd.Axis.X, 90)
def T(kose, k):
    x, y, z = KIN[kose]["hardpoint"][k]; return (x, -z, y)            # araç → çizim (X ekseni etrafında 90°)

ORTAK = ["SOL PARÇA; SAĞ PARÇA AYNA (Z → −Z). 2 SOL + 2 SAĞ.",
         "İÇ PİVOTLAR v5 HARDPOINT (DEĞİŞMEDİ). İÇ PİVOT DETAYI VCN-v12-470: YUVA Ø30×36 İÇ Ø19 H7, GE 10 E + 2 SEGMAN, ARA BURÇ, M10×70.",
         "DIŞ UÇ: ÖN GE 10 E ROTİL YUVASI Ø19 H7 (KİNGPİN YÖNÜNDE, v11); ARKA ÇATAL.",
         "ÖLÇÜLER HARDPOINT (PİVOT / ROTİL MERKEZİ) ARASI ±0,5. KAYNAK FİKSTÜRDE; PİVOT EKSENLERİ PARALELLİĞİ ≤0,3.",
         "TIG SÜREKLİ KÖŞE DİKİŞİ a≥3 (YUVA VE KULAK ÇEVRESİ a4); PENETRANT. ASTAR + BOYA, BORU UÇLARI KAPALI."]

def pafta(ad, kose, no, rev, revler, baslik, malz, ek, pts, gizli=True, izo=True, kagit="A3", olcek=1 / 3):
    @eng_drawing(out=str(OUT / f"{no}_{ad}.pdf"))
    def f():
        g = oku(ad)
        s = Sheet(kagit, scale=olcek, title=baslik, part_number=no, material=malz, author="OİB VACCİNO", revision=rev,
                  revisions=revler, general_tolerance="ISO 2768-m", notes=ORTAK + ek)
        vs = s.three_views(g, iso=izo, hidden=gizli); top, front, right = vs[:3]
        front.overall(); right.overall()
        a, b, bj = pts
        top.dim(T(kose, a), T(kose, b), text="PİVOT ARASI <>", tol=0.5)
        top.dim(T(kose, a), T(kose, bj), orientation="h", offset=-10, text="<>", tol=0.5)
        top.dim(T(kose, a), T(kose, bj), orientation="v", text="PİVOT EKSENİ–ROTİL <>", tol=0.5)
        hp = KIN[kose]["hardpoint"]
        if abs(hp[bj][1] - hp[a][1]) > 1: front.dim(T(kose, a), T(kose, bj), orientation="v", text="<>", tol=0.5)
        return s
    f.__name__ = ad
    return f

R210 = [("B", "2026-12-12", "İMALAT: B3 Ø25×3,5+R5, B2"), ("C", "2026-12-19", "COILOVER A: KULAK 26,6 mm İÇERİ"),
        ("D", "2026-12-23", "GE 10 E İÇ PİVOT (Ø19 H7); KULAK PLAKASI 100 + YARIM KOVAN")]
PAFTALAR = [
    pafta("alt_salincak_on_sol", "on", "VCN-v11-210", "D", R210, "ALT SALINCAK ÖN SOL", "E355+N Ø25×3,5 / Ø20×2 BORU, S355 KULAK",
          ["BACAKLAR Ø25×3,5 EN 10305-1 E355+N; BAĞ BORUSU Ø20×2. AMORTİSÖR KULAKLARI 4 mm S355, DELİK EKSENİ COILOVER'A DİK (B2).",
           "REV D: KULAK TABAN PLAKASI 6 mm × 100 (BORU BOYUNCA, ROTİLE DOĞRU 20 mm KAÇIK), KÖŞELER R5; ALTINDA BACAĞA YARIM KOVAN Ø29×2 × 100, a3.",
           "FEA REV D (3 g + 0,8 g FREN, AMORTİSÖR KUVVETİ DENGESİ): BORU 160 MPa SF 2,22; ROTİL YUVASI SF 2,3; KULAK İÇ KÖŞESİ a4 KÖŞE DİKİŞİ ŞART.",
           "AMORTİSÖR ALT GÖZ (502,8; 41,0; 348,4)."], ("LF", "LR", "LBJ")),
    pafta("ust_salincak_on_sol", "on", "VCN-v11-220", "C",
          [("B", "2026-12-12", "İMALAT REVİZYONU"), ("C", "2026-12-23", "GE 10 E İÇ PİVOT (Ø19 H7, VCN-v12-470)")],
          "ÜST SALINCAK ÖN SOL", "E355+N DİKİŞSİZ ÇELİK BORU",
          ["BORULAR Ø20×2 EN 10305-1 E355+N.", "YÜK KÜÇÜK (UBJ 0,51 kN); EL HESABI SF >50.", "GİZLİ ÇİZGİLER GÖSTERİLMEDİ."], ("UF", "UR", "UBJ"), gizli=False),
    pafta("alt_salincak_arka_sol", "arka", "VCN-v12-230", "B", [("A", "2026-12-23", "İLK YAYIN"), ("B", "2026-12-25", "TAKVİYE t4: Ø25×3,5, PLAKA 8×100, YARIM KOVAN")],
          "ALT SALINCAK ARKA SOL", "E355+N Ø25×3,5 / Ø20×2 BORU, S355 KULAK",
          ["BACAKLAR Ø25×3,5 EN 10305-1 E355+N; BAĞ BORUSU Ø20×2. DİK KULAKLAR 4 mm S355, DELİK EKSENİ COILOVER'A DİK.",
           "REV B: KULAK TABAN PLAKASI 8 mm × 100 (BORU BOYUNCA, ROTİLE DOĞRU 20 mm KAÇIK), ÖN BACAĞI BOYUNCA TÜMÜYLE ÖRTER, KÖŞELER R5; ALTINDA BACAĞA YARIM KOVAN Ø29×2 × 100, a3.",
           "FEA REV B (3 g + 0,8 g FREN ZARFI, AMORTİSÖR 5,27 kN DENGESİ): BORU 127 MPa SF 2,8; KULAK/ROTİL SF 2,3; PİVOT SF 3,1. KULAK–PLAKA İÇ KÖŞESİ a4 KÖŞE DİKİŞİ ŞART.",
           "AMORTİSÖR ALT GÖZ (2395,0; 41,0; 379,7). DIŞ UÇ: ÇATAL (ARKA PORYA).", "GİZLİ ÇİZGİLER GÖSTERİLMEDİ."], ("LF", "LR", "LBJ"), gizli=False, kagit="A2", olcek=1 / 2),
    pafta("ust_salincak_arka_sol", "arka", "VCN-v12-240", "A", [("A", "2026-12-23", "İLK YAYIN")], "ÜST SALINCAK ARKA SOL", "E355+N DİKİŞSİZ ÇELİK BORU",
          ["BORULAR Ø20×2 EN 10305-1 E355+N.", "GİZLİ ÇİZGİLER GÖSTERİLMEDİ."], ("UF", "UR", "UBJ"), gizli=False),
]

if __name__ == "__main__":
    on = sys.argv[1] if len(sys.argv) > 1 else ""
    for fn in [f for f in PAFTALAR if f.__name__.startswith(on)]:
        try: print(fn(), flush=True)
        except Exception as e: print("HATA", fn.__name__, repr(e)[:500], flush=True)
