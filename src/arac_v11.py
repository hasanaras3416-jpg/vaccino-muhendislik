"""Vaccino v11 (12 Ara 2026) — v10 + ön köşe v11 (kaptan onayı 12 Ara, 08 madde 5).
Değişen: ön sol/sağ porya, alt/üst salıncak ve rot → src/on_kose_v11.py (GE 10 E salıncak ucundaki yuvada, M10 cıvata kingpin
yönünde, poryada K'ya dik iki plakalı çatal + Ø14 ara burçlar). Eklenen: GE 10 E iç/dış bilezik, ara burçlar, M10 rotil cıvataları.
Değişmeyen: göbek, disk, kaliper, jant, lastik, coilover, şase kulakları, kremayer (v10). Sağ köşe sol köşenin z aynası.
Kinematik noktalar (LBJ, UBJ, TRo, TRi) v10 ile aynı.
12 Ara kaptan kararları: A1 (46h sökülebilir boru + bagaj kabı, src/bagaj_46h.py), A2 (kemer kulakları, src/kemer.py), B1 (rot başı
çift kesme, gobek/suspansiyon_cad/on_kose_v11), B2 (coilover gözleri), B3 (ön alt salıncak Ø25×3 + R5). Çalıştır: cad run src/arac_v11.py · zincir: araclar/v11_zincir.sh"""
import sys
from pathlib import Path
import build123d as bd
from cad import model
sys.path.insert(0, str(Path(__file__).parent))
import arac_v10 as A10
import on_kose_v11 as OK
L, GK, STEP = A10.L, A10.GK, None

ESKI = {"porya_on", "porya_on_sag", "alt_salincak_on_sol", "alt_salincak_on_sag", "ust_salincak_on_sol", "ust_salincak_on_sag",
        "rot_on_sol", "rot_on_sag"}
YENI = ("alt_salincak_v11", "ust_salincak_v11", "porya_v11_on", "rot_on", "GE10E_", "ara_burc_", "civata_M10_rotil_",
        "rot_ara_burc", "rot_basi_ic", "civata_M10_rot")                  # 12 Ara B1: rot başı çift kesme

def _ad(ad, yan):
    """Sol/sağ son eki; rotil parçaları STEP grubunda süspansiyona düşsün diye 'rotil_' önekli."""
    on = "rotil_" if ad.startswith(("GE10E_", "ara_burc_", "civata_M10_rotil_")) else ""
    taban = ad.replace("_v11_on", "_v11").replace("rot_on", "rot")
    return f"{on}{taban}_on_{yan}"

def on_kose_v11_parcalar():
    out = []
    for q in OK.kose(0.0).children:
        if not L(q).startswith(YENI) or L(q).startswith("GE10E_ic_pivot"): continue   # 23 Ara: iç pivot A10 gövdesinde zaten var (çift sayılıyordu)
        s = q.moved(bd.Location()); s.label, s.color = _ad(L(q), "sol"), q.color; out.append(s)
        m = q.mirror(bd.Plane.XY); m.label, m.color = _ad(L(q), "sag"), q.color; out.append(m)
    return out

def _sase_46h(P):
    """A1: şasedeki B066 (düğüm 33–35) borusunu çıkarır; yerine bagaj_46h parçaları (sökülebilir boru, flanşlar, bagaj kabı)."""
    import bagaj_46h as BG
    out = []
    for p in P:
        if L(p) == "sase":
            ch = [c for c in p.children if not L(c).startswith("B066")]
            assert len(ch) == len(p.children) - 1, "B066 bulunamadı"
            q = bd.Compound(children=ch, label="sase"); q.color = p.color; out.append(q)
        else: out.append(p)
    return out + BG.parcalar()

def tum_parcalar_v11(surucu="adc_hafif"):
    P = [p for p in A10.tum_parcalar_v10(surucu) if L(p) not in ESKI]
    return _sase_46h(P) + on_kose_v11_parcalar()

@model
def vaccino_v11():
    return bd.Compound(children=tum_parcalar_v11(), label="Vaccino_v11_GT")

@model
def on_kose_v11_montaj():
    """Hızlı kontrol: yalnız v11 ön köşe parçaları (iki yan)."""
    return bd.Compound(children=on_kose_v11_parcalar(), label="on_kose_v11_iki_yan")

if __name__ == "__main__":
    if "kose" in sys.argv: print("on_kose_v11_montaj", on_kose_v11_montaj().id)
    else: print("vaccino_v11", vaccino_v11().id)
