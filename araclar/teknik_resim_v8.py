"""Vaccino v8 teknik resim seti — en son mekanik STEP'ten (export/vaccino_v8) projeksiyonla.
Araç koordinatı (X geri, Y yukarı, Z sola) build123d'de Z yukarı olacak şekilde döndürülür: (X, Y, Z) → (X, −Z, Y).
Çalıştır: cad run araclar/teknik_resim_v8.py STEP_YOLU   →  rapor/plan/cizim/VCN-v8-*.pdf"""
import sys, json
from pathlib import Path
import build123d as bd
from cad.eng_drawing import Sheet, eng_drawing

ROOT = Path(__file__).resolve().parent.parent
STEP = Path([a for a in sys.argv[1:] if a.endswith(".step")][0])
OUT = ROOT / "rapor/plan/cizim"; OUT.mkdir(parents=True, exist_ok=True)
HP = json.loads((ROOT / "out/susp_kinematik_v5.json").read_text())["on"]["hardpoint"]
A = bd.import_step(str(STEP))
PAR = {}
def gez(s, loc=None):
    ch = list(getattr(s, "children", []) or [])
    if ch:
        for c in ch: gez(c, s.location if (s.label or "").startswith("koltuk") else loc)
    else:
        PAR.setdefault(s.label or "", []).append(s.moved(loc) if loc is not None else s)
gez(A)
def T(x, y, z): return (x, -z, y)
def dondur(s): return s.rotate(bd.Axis.X, 90)
def temiz(p):
    """Boru kesişimlerindeki sıfır uzunluklu kenarları at (çizim doğrulaması bunları reddediyor)."""
    from OCP.ShapeFix import ShapeFix_Wireframe, ShapeFix_Shape
    try:
        q = p.clean()
        w = ShapeFix_Wireframe(q.wrapped); w.SetPrecision(0.05); w.ModeDropSmallEdges = True; w.FixSmallEdges(); w.FixWireGaps()
        f = ShapeFix_Shape(w.Shape()); f.Perform(); return bd.Shape.cast(f.Shape())
    except Exception:
        return p
def sec(*desen):
    import fnmatch
    L = [temiz(p) for ad, ps in PAR.items() for p in ps if any(fnmatch.fnmatch(ad, d) for d in desen)]
    return dondur(bd.Compound(L))
REV = [("A", "2026-12-07", "v8 MONTAJINDAN İLK YAYIN")]
ORT = dict(author="OİB VACCİNO", revision="A", revisions=REV, general_tolerance="ISO 2768-m")

@eng_drawing(out=str(OUT / "VCN-v8-000_genel_gorunus.pdf"))
def genel():
    g = sec("B[0-9]*", "*salincak_*", "coilover*", "jant*", "lastik*", "porya*", "kollu_merkez*", "motor_diferansiyel*", "kremayer*", "toe_kolu*", "rot_*",
            "direksiyon*", "koltuk_pfd*", "*saci*")
    s = Sheet("A2", scale=0.1, title="VACCINO v8 — GENEL GÖRÜNÜŞ (KABUKSUZ)", part_number="VCN-v8-000", material="—", **ORT,
              notes=["ÖLÇÜLER mm. ARAÇ KOORDİNATI: X GERİ, Y YUKARI, Z SOLA.", "KABUKLU ÖLÇÜLER: 3250 × 1232 (AYNALAR) × 1210.",
                     "DİNGİL 2000, İZ 1080 (TEKER MERKEZİ ±540)."])
    top, front, right, iso = s.three_views(g, iso=True, hidden=False)
    top.overall(); front.overall(); right.overall()
    front.dim(T(475, -164, 540), T(2475, -164, 540), text="DİNGİL <>")
    right.dim(T(475, 115, 540), T(475, 115, -540), text="İZ <>")
    return s

@eng_drawing(out=str(OUT / "VCN-v8-100_sase.pdf"))
def sase():
    g = sec("B[0-9]*")
    s = Sheet("A2", scale=0.1, title="KAYNAKLI ŞASE v4 — 6061-T6 Ø30×2", part_number="VCN-v8-100", material="EN AW-6061-T6 BORU Ø30×2", **ORT,
              notes=["105 BORU; KESİM LİSTESİ: export/kesim_listesi_v32.csv (v4 DÜĞÜMLERİ: out/v4_graph.json).", "KAYNAK: TIG, KAYNAKLI AKMA 103 MPa İLE HESAPLANDI.",
                     "KÖŞEBENT 3 mm, UÇLAR R≥10 (BÖLÜM 4.2).", "KÖŞEGEN FARKI ≤3 mm; HARDPOINT ±1,5 mm."])
    top, front, right, iso = s.three_views(g, iso=True, hidden=False)
    top.overall(); front.overall(); right.overall()
    return s

def salincak(ad, no, baslik, pts):
    @eng_drawing(out=str(OUT / f"VCN-v8-{no}_{ad}.pdf"))
    def f():
        g = sec(ad)
        s = Sheet("A3", scale=0.5, title=baslik, part_number=f"VCN-v8-{no}", material="E355+N DİKİŞSİZ ÇELİK BORU", **ORT,
                  notes=["SOL PARÇA; SAĞ PARÇA AYNA (Z → −Z).", "PİVOT VE ROTİL NOKTALARI v5 HARDPOINT TABLOSUNDAN (out/susp_kinematik_v5.json).",
                         "KAYNAKTAN SONRA ROTİL EKSENİ PARALELLİĞİ ≤0,3 mm."])
        top, front, right, iso = s.three_views(g, iso=True)
        top.overall(); front.overall()
        return s
    return f
alt = salincak("alt_salincak_on_sol", "210", "ALT SALINCAK ÖN SOL (v5)", ("LF", "LR", "LBJ"))
ust = salincak("ust_salincak_on_sol", "220", "ÜST SALINCAK ÖN SOL (v5)", ("UF", "UR", "UBJ"))

def parca(ad, no, baslik, malz, notlar, olcek=1.0, boyut="A3"):
    @eng_drawing(out=str(OUT / f"VCN-v8-{no}_{ad}.pdf"))
    def f():
        g = sec(ad)
        s = Sheet(boyut, scale=olcek, title=baslik, part_number=f"VCN-v8-{no}", material=malz, **ORT, notes=notlar)
        top, front, right, iso = s.three_views(g, iso=True)
        top.overall(); front.overall(); right.overall()
        return s
    return f
porya = parca("porya_on", "310", "PORYA ÖN SOL", "EN AW-7075-T6", ["CNC; AYRINTILI İMALAT RESMİ: cizim/gobek_cnc_parcalari.pdf.", "RULMAN YUVASI DAC35720033 (Ø72)."], 1.0)
kollu = parca("kollu_merkez_on", "320", "KOLLU MERKEZ (5 KOL)", "EN AW-7075-T6", ["CNC; JANT 16×2.15 İÇİN.", "AYRINTI: cizim/gobek_cnc_parcalari.pdf."], 0.5)
flans = parca("gobek_flansi_on", "330", "GÖBEK FLANŞI ÖN", "42CrMo4 +QT", ["4×M10 PCD 80; BOYUN Ø42, R5.", "AYRINTI: cizim/gobek_cnc_parcalari.pdf."], 1.0)
asma = parca("P1_asma_plaka_sag", "510", "MOTOR ASMA PLAKASI SAĞ", "EN AW-6061-T651 6 mm", ["LAZER / SU JETİ; DXF: cizim/asma_plaka_sag.dxf.", "KÖŞELER R4 / R6."], 0.5)

if __name__ == "__main__":
    for fn in (genel, sase, ust):
        try: print(fn(), flush=True)
        except Exception as e: print("HATA", fn.__name__ if hasattr(fn, "__name__") else fn, e, flush=True)
