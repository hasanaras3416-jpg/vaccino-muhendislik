"""Vaccino v3.1 teknik çizim paketi (rapor Cilt 1, Ek A). Görünüşler CAD geometrisinden projekte edilir; ölçüler model
noktaları arasında ölçülür (model değişince çizim de değişir).
Koordinat: araç X geri, Y yukarı, Z sola → çizim için X ekseni etrafında +90° döndürülür: (x, y, z) → (x, −z, y), Z yukarı.
Çalıştır: CIZIM=000,100,210,211,220,221,300,500 cad run araclar/cizimler.py → rapor/cizim/VCN-<kod>.pdf (her sayfa ayrı dosya)"""
import sys, os, json, re
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "src"))
import build123d as bd
from cad.eng_drawing import Sheet, eng_drawing
import cad.eng_drawing as _E
_proj0 = _E._project_to_viewport
def _saglam(e):
    """Kaynaklı/süpürülmüş katılarda HLR bazen sıfır boylu ya da parametresi bozuk kenar üretir; bunlar çizimden çıkarılır."""
    try:
        if e.length < 1e-3: return False
        e.position_at(0.0); e.position_at(0.5); e.position_at(1.0); return True
    except Exception:
        return False
def _proj(*a, **k):
    vis, hid = _proj0(*a, **k)
    return [e for e in vis if _saglam(e)], [e for e in hid if _saglam(e)]
_E._project_to_viewport = _proj
import arac_tam as AT, step_disa as SD, gosterge_paneli as GP

ROOT = Path(__file__).resolve().parent.parent
HP = json.loads((ROOT / "out/susp_kinematik.json").read_text())
REV = [("A", "2026-11-27", "ILK YAYIN (v3)"), ("B", "2026-12-01", "SUSPANSIYON / GOBEK REV B"), ("C", "2026-12-03", "v3.1, GOSTERGE PANELI")]
YAZAR = "VACCINO / H. A. ASLAN"
ON, AR = HP["on"]["hardpoint"], HP["arka"]["hardpoint"]

def R(p): return (float(p[0]), float(-p[2]), float(p[1]))
def cevir(parts):
    """Parçaları tek OCC bileşiğinde toplar ve X etrafında +90° döndürmeyi geometriye işler (konum değil: HLR konumu görmez)."""
    from OCP.TopoDS import TopoDS_Compound
    from OCP.BRep import BRep_Builder
    from OCP.gp import gp_Trsf, gp_Ax1, gp_Pnt, gp_Dir
    from OCP.BRepBuilderAPI import BRepBuilderAPI_Transform
    b = BRep_Builder(); k = TopoDS_Compound(); b.MakeCompound(k)
    for c in parts:
        try:
            if c.is_valid: b.Add(k, c.wrapped)
        except Exception: pass
    t = gp_Trsf(); t.SetRotation(gp_Ax1(gp_Pnt(0, 0, 0), gp_Dir(1, 0, 0)), 1.5707963267948966)
    return bd.Compound(BRepBuilderAPI_Transform(k, t, True).Shape())
_MEK = None
def mek():
    global _MEK
    if _MEK is None: _MEK = list(AT._yapraklar(AT.mekanik_parcalar()))
    return _MEK
def sec(desen): return [c for c in mek() if re.match(desen, c.label or "")]

def kontrol(q, ad):
    if not q.solids(): raise ValueError(f"{ad}: çizilecek katı yok")
    return q

def s000():
    s = Sheet("A2", scale=0.1, title="VACCINO v3.1 - GENEL GORUNUS", part_number="VCN-000", material="-", revision="C", author=YAZAR,
              general_tolerance="ISO 2768-c", revisions=REV, notes=["SURUCU, KABLO VE KABUK GOSTERILMEDI.", "DINGIL 2000, IZ 1010 (TEKER MERKEZI).", "STATIK YUKSUZ KONUM."])
    # genel görünüşte küçük bağlantı elemanları çıkarılır (okunabilirlik ve süre)
    q = cevir([c for c in mek() if not re.match(r"^(civata|KM6_|rulman_|kemer_|jant_vidalari|P1[0-3]?_kor|fren_hatlari)", c.label or "")])
    top, front, right, iso = s.three_views(q, iso=True, hidden=False)
    top.overall(); front.overall(); right.overall()
    front.dim(R((475, 115, 505)), R((2475, 115, 505)), text="<> DINGIL")
    right.dim(R((475, 115, 505)), R((475, 115, -505)), text="<> IZ")
    return s

def s100():
    s = Sheet("A2", scale=0.1, title="KAYNAKLI SASE MONTAJI", part_number="VCN-100", material="EN AW-6061-T6 O30x2 + 6061-T651", revision="C", author=YAZAR,
              general_tolerance="ISO 13920-BF", revisions=REV,
              notes=["105 BORU; KESIM LISTESI out/sase_kesim_listesi.csv.", "TIG (AC), DOLGU ER4043; KAYNAK SONRASI ISIL ISLEM YOK.",
                     "KULAK DELIKLERI KAYNAKTAN SONRA RAYBALANIR (KONUM +-0,5).", "FIKSTURDE 8 HARDPOINT OLCUMU."])
    q = cevir(SD.set01_sase())
    top, front, right, iso = s.three_views(q, iso=True, hidden=False, gap=52)
    top.overall(); front.overall(); right.overall()
    front.dim(R((1150, 557.2, 600)), R((2150, 550, 600)), text="<> ON-ANA HALKA")
    front.dim(R(ON["LF"]), R(AR["LF"]), text="<> ALT KULAK ON-ARKA")
    right.dim(R((2150, 950, 320)), R((2150, 950, -320)), text="<> ANA HALKA TEPE")
    return s

def salincak(ad, kod, hp):
    p = [c for c in sec(rf"^{ad}") if (c.bounding_box().min.Z + c.bounding_box().max.Z) > 0]   # sol taraf
    print(ad, [c.label for c in p])
    alt = ad.startswith("alt")
    s = Sheet("A2", scale=0.5, title=ad.upper().replace("_", " ") + " (SOL; SAG AYNA)", part_number=kod, material="E355+N O25x2,5 / O20x2 + S355J2",
              revision="B", author=YAZAR, general_tolerance="ISO 13920-BF", revisions=REV[1:],
              notes=["MAFSAL MERKEZLERI FIKSTURDE KONTROL EDILIR.", "KAYNAK SONRASI KUMLAMA + TOZ BOYA.", "BURC: M10 CIVATA, IC ARA BURC S355."])
    q = kontrol(cevir(p), ad)
    # A2 (594×420): görünüşler elle yerleştirilir (otomatik düzende üst ölçüler çerçeveden taşıyordu)
    top = s.view(q, "top", at=(190, 270)); front = s.view(q, "front", at=(190, 120)); right = s.view(q, "right", at=(400, 120))
    iso = s.view(q, "iso", at=(420, 280), label="IZOMETRIK")
    top.overall(); front.overall()
    a, b, c = (hp["LF"], hp["LR"], hp["LBJ"]) if alt else (hp["UF"], hp["UR"], hp["UBJ"])
    top.dim(R(a), R(b), text="<> PIVOT")
    top.dim(R(a), R(c), orientation="v", text="<> KOL")
    return s

def s300():
    s = Sheet("A2", scale=0.1, title="ARKA TAHRIK BIRIMI MONTAJI", part_number="VCN-300", material="BKZ. PARCA LISTESI", revision="C", author=YAZAR,
              general_tolerance="ISO 2768-m", revisions=REV,
              notes=["PARCA CIZIMLERI: tahrik_parcalari.pdf (P1-P13).", "MAFSAL ACILARI +-25 MM HAREKETTE KONTROL EDILDI.", "ASMA PLAKA CIVATALARI M8 10.9, 25 N.m."])
    q = cevir(sec(r"^(motor_diferansiyel|P\d+_)"))
    top, front, right, iso = s.three_views(q, iso=True, hidden=False)
    top.overall(); front.overall(); right.overall()
    return s

def s500():
    s = Sheet("A2", scale=0.1, title="GOSTERGE PANELI MONTAJI (7in NEXTION)", part_number="VCN-500", material="ASA/PETG-CF + 6061", revision="A", author=YAZAR,
              general_tolerance="ISO 2768-m", revisions=[("A", "2026-12-03", "ILK YAYIN")],
              notes=["EKRAN DIS OLCUSU VARSAYIM; TEDARIKTE TEYIT.", "KIRIS ON HALKA DIKMELERINE KELEPCE ILE; SASEYE KAYNAK YOK.", "EKRAN YUZU SURUCU GOZUNE DIK, EGIM 8 DERECE."])
    q = cevir(GP.parcalar())
    top, front, right, iso = s.three_views(q, iso=True, hidden=False)
    top.overall(); front.overall(); right.overall()
    return s

def s210(): return salincak("alt_salincak_on", "VCN-210", ON)
def s211(): return salincak("ust_salincak_on", "VCN-211", ON)
def s220(): return salincak("alt_salincak_arka", "VCN-220", AR)
def s221(): return salincak("ust_salincak_arka", "VCN-221", AR)
SAYFA = {"000": s000, "100": s100, "210": s210, "211": s211, "220": s220, "221": s221, "300": s300, "500": s500}

if __name__ == "__main__":
    import traceback
    out = ROOT / "rapor/cizim"; out.mkdir(parents=True, exist_ok=True)
    for k in (os.environ.get("CIZIM") or ",".join(SAYFA)).split(","):
        try:
            SAYFA[k].__name__ = f"VCN-{k}"                     # başlık bloğundaki çizim kimliği
            fn = eng_drawing(out=str(out / f"VCN-{k}.pdf"))(SAYFA[k]); print(k, fn())
        except Exception:
            print(k, "HATA"); traceback.print_exc(limit=6)
