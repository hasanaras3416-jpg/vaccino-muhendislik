"""Vaccino tam montaj: şase v3.1 (+B paketi yeşil) + süspansiyon v1 + göbek/teker v2 (4 köşe) + arka tahrik.
# Rev C (2 Ara 2026): kapılar çizimde yok; direksiyon hattı, kemer, rulman, jant vidaları eklendi.
Sağ taraf parçaları sol tarafın z aynası. Görsel modeller Y-yukarı → Z-yukarı döndürülmüş."""
import sys
from pathlib import Path
import numpy as np
import build123d as bd
from cad import model
sys.path.insert(0, str(Path(__file__).parent))
import malzeme as MZ
import on_yapi as OY, direksiyon as DR, kemer as KM, fren as FR, aku as AK, sase_konfig, suspansiyon_cad as SC, gobek as GB, tahrik as TH, kapi as KP, surucu_karti as SK, ic_donanim as ID, surucu_model as SM, koltuk as KL, tahrik_detay as TD
import gosterge_paneli as GP, saclar as SAC

def aynala(s):
    m = s.mirror(bd.Plane.XY); m.label = s.label.replace("_on", "_on_sag").replace("_arka", "_arka_sag") if s.label else "sag"
    m.color = s.color; return m

def gobek_kosesi(ad, side, lastik_saydam=False):
    parts = [GB.porya(ad), GB.rulman(ad), GB.gobek_flansi(ad), GB.disk_tasiyici(ad), GB.disk(ad), GB.kaliper(ad), GB.kollu_merkez(ad),
             GB.jant_vidalari(ad), GB.jant(ad), GB.lastik(ad)]
    if GB.kilit_somunu(ad) is not None: parts.insert(2, GB.kilit_somunu(ad))
    if lastik_saydam:
        parts[-1].color = bd.Color(0.12, 0.16, 0.22, 0.35); parts[-2].color = bd.Color(0.8, 0.84, 0.88, 0.5)
    if side < 0: parts = [aynala(p) for p in parts]
    return parts

def susp_kose(ad, side):
    return SC.corner(ad, side, teker=False)

SURUCU = "adc"   # ekibin Blender modeli: "adc" (eller kucakta) | "mileage" (eller simitte)

KAYNAKLI = ("P2_kulak", "P3_motor_kelepcesi", "mentese_kulagi", "kilit_karsiligi", "bolme_saci", "amortisor_ust_braketi", "salincak_kulagi", "toe_kulagi", "cekme_kancasi", "direksiyon_kolon_yatagi", "kremayer_braketi", "kemer_kulagi", "pedal_kutusu_taban", "fren_motorlu_mc_braketi", "fren_mekik_valf_braketi", "aku_celik_tepsi")

def kaynakli_kes(parts):
    """Boruya kaynaklı/oturan parçalar boru yüzeyine göre kesilir (montajda boruyla hacim paylaşmasın)."""
    dolu = sase_konfig.boru_dolulari()
    out = []
    for c in parts:
        if (c.label or "").startswith(KAYNAKLI):
            bb = c.bounding_box(); s2 = c
            for d in dolu:
                if bb.overlaps(d.bounding_box()) if hasattr(bb, "overlaps") else True:
                    try:
                        s2 = s2 - d
                    except Exception:
                        pass
            s2.label, s2.color = c.label, c.color
            out.append(s2)
        else:
            out.append(c)
    return out

def _yapraklar(parts):
    for c in parts:
        ch = list(getattr(c, "children", []) or [])
        if ch and isinstance(c, bd.Compound):
            yield from _yapraklar(ch)
        else:
            yield c

def malzeme_ata(parts):
    for c in _yapraklar(parts):
        m = MZ.ata(c.label or "")
        if m:
            try:
                oz = next((v for k, v in MZ.OZEL_GORUNUM.items() if (c.label or "").startswith(k)), None)
                cm = MZ.cad_malzemesi(m["anahtar"], oz)
                if cm is not None: c.material = cm
                g = oz or MZ.GORUNUM.get(m["anahtar"])
                if g:
                    col = bd.Color(g[0]); r_, g_, b_, _ = col.to_tuple() if hasattr(col, "to_tuple") else tuple(col)
                    c.color = bd.Color(r_, g_, b_, g[1])
            except Exception:
                pass
    return parts

def tum_parcalar(saydam=False):
    p = [sase_konfig.kur(True)]
    for ad in ("on", "arka"):
        for side in (1, -1):
            p += susp_kose(ad, side) + gobek_kosesi(ad, side, saydam)
    p.append(SC.kremayer()); p += TD.detay_parcalari() + OY.parcalar() + DR.parcalar() + KM.parcalar() + FR.parcalar() + AK.parcalar() + FR.hatlar()
    p += KP.parcalar(1) + KP.parcalar(-1) + SK.parcalar() + ID.cad_parcalar() + KL.parcalar() + SM.kabuklar(SURUCU) + GP.parcalar() + SAC.parcalar()
    p = KM.oyuklar(kaynakli_kes(p))
    hat = []   # Rev D: arka fren hattı taban altından geçer, bölme sacında rakor deliği gerekmez
    for i, c in enumerate(p):
        if (c.label or "").startswith("bolme_saci"):
            q = c
            for h in hat:
                try:
                    b = h.bounding_box(); cb = c.bounding_box()
                    if b.max.X < cb.min.X or b.min.X > cb.max.X: continue
                    q = q - bd.Solid.make_cylinder(4.0, 40, bd.Plane(origin=(cb.min.X - 15, 22, 232), z_dir=(1, 0, 0)))
                except Exception:
                    pass
            q.label, q.color = c.label, c.color; p[i] = q
    return malzeme_ata(p)

@model
def arac_tam():
    return bd.Compound(children=tum_parcalar(), label="vaccino_arac")

@model
def gorsel_kapi_acik():
    """Sol kapı 75° açık, sağ kapalı: kapı açıklığı ve menteşe ekseni."""
    p = [c for c in tum_parcalar() if not (c.label or "").startswith(("kapi_alt_sol", "kapi_cam_sol"))]
    p += [c for c in KP.parcalar(1, 75) if c.label.startswith("kapi_")]
    return bd.Compound(children=p, label="kapi_acik").rotate(bd.Axis.X, 90)

@model
def gorsel_kabin_mileage():
    """Kapısız kabin: Mileage sürücüsü (eller simitte), koltuk, simit, pedal, bölme."""
    p = [c for c in tum_parcalar() if not (c.label or "").startswith(("kapi_", "surucu_"))] + SM.kabuklar("mileage")
    return bd.Compound(children=p, label="kabin_mileage").rotate(bd.Axis.X, 90)

@model
def arac_tam_surucusuz():
    """STEP paylaşımı için: sürücü kabuğu hariç (sürücü ayrı: surucu_model.py)."""
    return bd.Compound(children=[c for c in tum_parcalar() if not (c.label or "").startswith("surucu_")], label="vaccino_arac_surucusuz")

@model
def arac_tam_surucu_hafif():
    """STEP paylaşımı: tam araç + seyreltilmiş ADC sürücüsü."""
    p = [c for c in tum_parcalar() if not (c.label or "").startswith("surucu_")] + SM.kabuklar("adc_hafif")
    return bd.Compound(children=p, label="vaccino_arac_surucu_hafif")

def mekanik_parcalar(surucu=None, kapi=False):
    """Yalnız mekanik bileşenler: kablolar, fren hatları, elektronik kutuları ve ışık/sensör yer tutucuları hariç.
    Rev C: kapılar (panel, cam, menteşe/kilit kulakları) varsayılan olarak çizimde yok (kapi=True ile eklenir)."""
    import re
    p = [c for c in tum_parcalar() if not re.match(MZ.ELEKTRIK, c.label or "")
         and (kapi or not (c.label or "").startswith(("kapi_", "mentese_kulagi", "kilit_karsiligi")))]
    return p + (SM.kabuklar(surucu) if surucu else [])

@model
def arac_mekanik():
    return bd.Compound(children=mekanik_parcalar(), label="vaccino_mekanik")

@model
def arac_mekanik_surucu():
    return bd.Compound(children=mekanik_parcalar("adc_hafif"), label="vaccino_mekanik_surucu")

@model
def gorsel_arac_mekanik():
    return bd.Compound(children=mekanik_parcalar("adc_hafif"), label="vaccino_mekanik_surucu").rotate(bd.Axis.X, 90)

@model
def gorsel_arac_tam():
    return bd.Compound(children=tum_parcalar(), label="vaccino_arac").rotate(bd.Axis.X, 90)

def yakin_sase(x0, x1):
    """Şaseden yalnız x0..x1 arasındaki ve sol yarıdaki borular (yakın plan bağlamı)."""
    sc = sase_konfig.kur(True); keep = []
    for c in sc.children:
        bb = c.bounding_box()
        if bb.max.X > x0 and bb.min.X < x1 and bb.max.Z > 150: keep.append(c)
    return keep

@model
def gorsel_kose_on():
    p = yakin_sase(200, 800) + susp_kose("on", 1) + gobek_kosesi("on", 1, True) + [SC.kremayer()]
    return bd.Compound(children=p, label="kose_on").rotate(bd.Axis.X, 90)

@model
def gorsel_kose_arka():
    p = yakin_sase(2200, 2800) + susp_kose("arka", 1) + gobek_kosesi("arka", 1, True) + TH.montaj_parcalari()
    return bd.Compound(children=p, label="kose_arka").rotate(bd.Axis.X, 90)

def baglanti_kosesi(ad):
    p = [GB.porya(ad), GB.gobek_flansi(ad), GB.disk_tasiyici(ad), GB.disk(ad), GB.kaliper(ad)]
    return p

@model
def gorsel_baglanti_on():
    """Lastik/jant/kollu merkez gizli: porya gözleri, çatallar, rot başı, amortisör görünür."""
    p = yakin_sase(250, 700) + susp_kose("on", 1) + baglanti_kosesi("on") + [SC.kremayer()]
    return bd.Compound(children=p, label="baglanti_on").rotate(bd.Axis.X, 90)

@model
def gorsel_baglanti_arka():
    p = yakin_sase(2300, 2650) + susp_kose("arka", 1) + baglanti_kosesi("arka") + TH.montaj_parcalari()
    return bd.Compound(children=p, label="baglanti_arka").rotate(bd.Axis.X, 90)

def teker_salincak(ad):
    """Şasesiz tek köşe: salıncaklar + amortisör + rot/toe kolu + porya + flanş + disk + kaliper + kollu merkez + jant/lastik (saydam)."""
    p = susp_kose(ad, 1) + gobek_kosesi(ad, 1, True)
    p[-1].color = bd.Color(0.12, 0.16, 0.22, 0.18); p[-2].color = bd.Color(0.8, 0.84, 0.88, 0.35)
    if ad == "arka": p.append(TH.aks_mili("sol"))
    return p

@model
def gorsel_teker_salincak_on():
    return bd.Compound(children=teker_salincak("on"), label="teker_salincak_on").rotate(bd.Axis.X, 90)

@model
def gorsel_teker_salincak_arka():
    return bd.Compound(children=teker_salincak("arka"), label="teker_salincak_arka").rotate(bd.Axis.X, 90)

if __name__ == "__main__":
    for f in (arac_tam, gorsel_arac_tam, gorsel_kose_on, gorsel_kose_arka, gorsel_baglanti_on, gorsel_baglanti_arka, gorsel_teker_salincak_on, gorsel_teker_salincak_arka, gorsel_kapi_acik, gorsel_kabin_mileage, arac_tam_surucusuz, arac_tam_surucu_hafif, arac_mekanik, arac_mekanik_surucu, gorsel_arac_mekanik):
        h = f(); print(f.__name__, h.id, len(h.shape.solids()))
