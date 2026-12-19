"""Vaccino v11 ön salıncak paftaları (Rev B 12 Ara: B3/B2 sonrası imalat revizyonu) — v11 STEP'inden (01b süspansiyon) eng_drawing projeksiyonuyla.
Araç koordinatı (X geri, Y yukarı, Z sola) build123d'de Z yukarı olacak şekilde döndürülür.
Çalıştır: cad run araclar/teknik_resim_v11.py .../Vaccino_v11_01b_suspansiyon_direksiyon_teker.step  →  rapor/plan/cizim/VCN-v11-2x0_*.pdf
Not: v8-210 hatalı modelden çıkmıştı (yalnız çatal). v11 salıncakları tek katı, borular dahil (12 Ara düzeltmesi)."""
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
def gez(s):
    ch = list(getattr(s, "children", []) or [])
    if ch:
        for c in ch: gez(c)
    else:
        PAR.setdefault(s.label or "", []).append(s)
gez(A)
def temiz(p, tol=0.05):
    """Boru kesişimlerindeki sıfır uzunluklu kenarları at (çizim doğrulaması bunları reddediyor)."""
    from OCP.ShapeFix import ShapeFix_Wireframe, ShapeFix_Shape
    try:
        q = p.clean()
        w = ShapeFix_Wireframe(q.wrapped); w.SetPrecision(tol); w.ModeDropSmallEdges = True; w.FixSmallEdges(); w.FixWireGaps()
        f = ShapeFix_Shape(w.Shape()); f.Perform(); return bd.Shape.cast(f.Shape())
    except Exception:
        return p
def T(k):
    x, y, z = HP[k]; return (x, -z, y)            # araç → çizim (X ekseni etrafında 90°)
def sec(ad, tol=0.05):
    if ad not in PAR:                              # 19 Ara: tek parça FEA STEP'i (etiket alt_salincak_v11) da kabul
        ad = next(k for k in PAR if ad.startswith(k) or k.startswith(ad.replace("_on_sol", "")))
    L = []
    for p in PAR[ad]:                               # 19 Ara: onarım şekli bozarsa (cad 0.11.30) orijinali kullan
        q = temiz(p, tol)
        L.append(q if q.bounding_box().size.length < 1.5 * p.bounding_box().size.length else p)
    s = L[0] if len(L) == 1 else bd.Compound(L)
    return s.rotate(bd.Axis.X, 90)
REV = [("A", "2026-12-12", "v11 ÖN YAYIN (B3 KARARINDAN ÖNCE)"), ("B", "2026-12-12", "İMALAT: B3 Ø25×3,5+R5, B2 KULAK EKSENİ"),
       ("C", "2026-12-19", "COILOVER A: KULAK PİVOTA 26,6 mm")]
ORT = dict(author="OİB VACCİNO", revision="C", revisions=REV, general_tolerance="ISO 2768-m")
ORTAK = ["SOL PARÇA; SAĞ PARÇA AYNA (Z → −Z). 2 SOL + 2 SAĞ.",
         "İÇ PİVOTLAR v5 HARDPOINT (out/susp_kinematik_v5.json); DIŞ UÇ GE 10 E ROTİL YUVASI Ø19 H7 (v11, DEVIR/14).",
         "ÖLÇÜLER HARDPOINT (PİVOT / ROTİL MERKEZİ) ARASI, ±0,5. KAYNAK FİKSTÜRDE; KAYNAK SONRASI PİVOT EKSENLERİ PARALELLİĞİ ≤0,3 mm.",
         "KAYNAK: TIG, SÜREKLİ KÖŞE DİKİŞİ a≥3 (YUVA VE KULAK ÇEVRESİ a4); KAYNAK SONRASI GERİLİM GİDERME YOK, PENETRANT MUAYENESİ.",
         "M10 GEÇİŞLER Ø10,2 H9 KAYNAKTAN SONRA RAYBALANIR. YÜZEY: ASTAR + BOYA (İÇ YÜZEY DAHİL, BORU UÇLARI KAPALI)."]
def salincak(ad, no, baslik, malz, ek, pts, tol=0.05, gizli=True):
    @eng_drawing(out=str(OUT / f"VCN-v11-{no}_{ad}.pdf"))
    def f():
        g = sec(ad, tol)
        s = Sheet("A3", scale=1 / 3, title=baslik, part_number=f"VCN-v11-{no}", material=malz, **ORT, notes=ORTAK + ek)
        top, front, right, iso = s.three_views(g, iso=True, hidden=gizli)
        front.overall(); right.overall()          # üst görünüş üstte yer dar: toplam ölçüler ön/yan görünüşte
        on_, arka, bj = pts
        top.dim(T(on_), T(arka), text="PİVOT ARASI <>", tol=0.5)
        top.dim(T(on_), T(bj), orientation="h", offset=-10, text="<>", tol=0.5)
        top.dim(T(on_), T(bj), orientation="v", text="PİVOT EKSENİ–ROTİL <>", tol=0.5)
        if abs(HP[bj][1] - HP[on_][1]) > 1: front.dim(T(on_), T(bj), orientation="v", text="<>", tol=0.5)
        return s
    f.__name__ = ad
    return f
alt = salincak("alt_salincak_v11_on_sol", "210", "ALT SALINCAK ÖN SOL (v11)", "E355+N Ø25×3,5 / Ø20×2 BORU, S355 KULAK",
               ["B3: BACAK BORULARI Ø25×3,5 EN 10305-1 E355+N; BAĞ BORUSU Ø20×2. KULAK TABAN PLAKASI 6 mm, KÖŞELER R5; DİK KULAKLAR 4 mm S355.",
                "B2: AMORTİSÖR KULAĞI DELİK EKSENİ COILOVER EKSENİNE DİK (x EKSENİNDEN 4,4°), FİKSTÜR PİMİYLE.",
                "FEA REV B: BORU SF 2,29. REV C: EĞİLME +%19 → BORU SF ≈1,92 [Hesap, oransal]; REV C FEA AÇIK.",
                "KULAK TABANI a4 SÜREKLİ KÖŞE DİKİŞİ, UÇLAR TAŞLANIR.",
                "REV C: AMORTİSÖR ALT GÖZ (502,8; 41,0; 348,4): z 26,6 mm İÇERİ, YÜKSEKLİK AYNI."], ("LF", "LR", "LBJ"))
ust = salincak("ust_salincak_v11_on_sol", "220", "ÜST SALINCAK ÖN SOL (v11)", "E355+N DİKİŞSİZ ÇELİK BORU",
               ["BORULAR Ø20×2 EN 10305-1 E355+N.", "YÜK KÜÇÜK (UBJ 0,51 kN); FEA YAPILMADI, EL HESABI SF >50 (DEVIR/13).", "GİZLİ ÇİZGİLER GÖSTERİLMEDİ (BORU KESİŞİM KENARLARI ÇİZİMİ BOZUYOR)."], ("UF", "UR", "UBJ"), gizli=False)

if __name__ == "__main__":
    print({k: len(v) for k, v in PAR.items() if "salincak_v11_on_sol" in k}, flush=True)
    for fn in [f for f in (alt, ust) if len(sys.argv) < 3 or f.__name__.startswith(sys.argv[2])]:
        try: print(fn(), flush=True)
        except Exception as e: print("HATA", fn.__name__, repr(e)[:400], flush=True)
