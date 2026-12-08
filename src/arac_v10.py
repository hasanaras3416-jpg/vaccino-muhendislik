"""Vaccino v10 (8 Ara 2026) — üretime hazırlık turu. v9 + :
1) Kabuk profili yumuşatıldı (src/kabuk_profil.py; kaput–ön cam çukuru ve keskin cam inişi giderildi).
2) Bağlantı elemanları GERÇEK kabuk ve şase yüzeyine oturur: ayaklar boruya eyer kaynaklı (borudan çıkarılır), ped kabuk iç
   yüzüne, Dzus başı dış yüzüne, menteşe/kilit gövdesi iç yüze değer (v9'da yaklaşık iç gövdeye ışın atıldığı için 5–9 mm boşluk vardı).
3) Boşta duran kutular (ADC bilgisayarı, BMS/kontaktör, joulemetre, ışık/korna kutusu, kablo demeti, SEM-G4) için montaj braketleri.
4) Uydurma geçişi: iç içe geçen trim/cam/iç çamurluk/ped parçaları baskın parçadan çıkarılır (tam mesh kontrolünde bulunan 75 çakışma).
Bilinçli temaslar (dokunulmaz, raporda listelenir): jant–lastik oturma, porya–rulman sıkı geçme, kemerin koltuk/D8 borusundan geçişi,
koltuğun kendi alt gövdeleri, motor kelepçesi.
Çalıştır: cad run src/arac_v10.py · STEP: cad run src/step_v10.py · kontroller: araclar/v10_zincir.sh"""
import sys
from pathlib import Path
import numpy as np
import build123d as bd
from cad import model
sys.path.insert(0, str(Path(__file__).parent))
import arac_v9 as A9
A8, GK, TD = A9.A8, A9.GK, A9.A8.TD
# Montajda B-spline dönüşümü (nurbsla, ShapeFix: önbelleğe alınamıyor, iki kez çalışıp belleği taşırıyordu) yapılmaz; yalnız STEP'te
# (src/step_v10.py → _donustur). Görüntü, GLB ve kontroller ofset yüzlü katılarla aynı geometriyi kullanır.
GK.parcalar_ham = GK._parcalar_ham

def L(p): return p.label or ""
def kutu_kes(a, b, pay=1.0):
    A, B = a.bounding_box(), b.bounding_box()
    return not (A.max.X < B.min.X - pay or B.max.X < A.min.X - pay or A.max.Y < B.min.Y - pay or B.max.Y < A.min.Y - pay
                or A.max.Z < B.min.Z - pay or B.max.Z < A.min.Z - pay)
def katilar(s):
    try: return list(s.solids())
    except Exception: return [s]
def cikar(p, kesiciler, oran=0.3):
    """p'den bbox'ı kesişen kesicileri çıkarır; en büyük katıyı tutar; geçersiz/çok küçülürse p olduğu gibi kalır."""
    q = p; v0 = p.volume
    for k in kesiciler:
        for kk in katilar(k):
            if not kutu_kes(q, kk): continue
            try:
                r = q - kk
                ss = [x for x in katilar(r) if x.volume > 1.0]
                if not ss: continue
                r = max(ss, key=lambda x: x.volume) if len(ss) > 1 else ss[0]
                if r.is_valid and r.volume > oran * v0: q = r
            except Exception as e: print("çıkarma atlandı", L(p), L(k), str(e)[:60])
    if q is not p: q.label, q.color = p.label, p.color
    try: q.material = p.material
    except Exception: pass
    return q

# ---------------- 2) bağlantı elemanları: gerçek yüzeyler
KABUK = []                                                # tum_parcalar_v10 içinde doldurulur (kabuk + cam parçaları)
def yuzey_isabetleri(p, d):
    o = bd.Vector(*p); dv = bd.Vector(*d); ts = []
    for k in KABUK:
        for kk in katilar(k):
            try: hs = kk.find_intersection_points(bd.Axis(tuple(p), tuple(d)))
            except Exception: continue
            for h in hs:
                v = h[0] if isinstance(h, tuple) else h; t = (v - o).dot(dv)
                if t > 20: ts.append(t)
    return sorted(ts)
def ayak_v10(ad, p, d, tip="dzus"):
    p, d = np.array(p, float), np.array(d, float) / np.linalg.norm(d)
    ts = yuzey_isabetleri(p, d)
    if ts:
        q_in = p + d * ts[0]
        q_out = p + d * ts[1] if len(ts) > 1 and ts[1] - ts[0] < 12 else q_in + d * GK.KAL
    else:                                                                 # yedek: v8 yaklaşık iç gövde (sonra kabuktan çıkarılarak oturtulur)
        h = _isabet_v8(p, d)
        if h is None: print("bağlantı: kabuk bulunamadı", ad); return []
        q_in = np.array([h.X, h.Y, h.Z]); q_out = q_in + d * GK.KAL; print("bağlantı: yaklaşık yüzey kullanıldı", ad)
    a0 = p + d * 10.0                                                     # boru içinden başlar; borudan çıkarılınca eyer kaynak yüzü
    out = []
    if tip in ("dzus", "gizli"):
        b = q_in - d * 4.0
        if (b - a0) @ d > 5:
            st = TD.cyl(a0, b, 8, 6); st.label = f"baglanti_ayagi_{ad}"; st.color = "#9aa1aa"; out.append(st)
        ped = TD.cyl(b, q_in + d * 3.0, 12); ped.label = f"baglanti_pedi_{ad}"; ped.color = "#9aa1aa"; out.append(ped)   # kabuktan çıkarılınca iç yüze oturur
        if tip == "dzus":
            bas = TD.cyl(q_out - d * 3.0, q_out + d * 1.4, 7); bas.label = f"dzus_{ad}"; bas.color = "#c9ced6"; out.append(bas)
    else:
        Lb = 22.0 if tip == "mentese" else 18.0
        b1 = q_in + d * 3.0; b0 = q_in - d * Lb
        if (b0 - a0) @ d > 5:
            st = TD.cyl(a0, b0, 8, 6); st.label = f"baglanti_ayagi_{ad}"; st.color = "#9aa1aa"; out.append(st)
        olc = np.where(np.abs(d) > 0.5, Lb + 3.0, 34.0 if tip == "mentese" else 26.0)
        bx = bd.Box(*olc).moved(bd.Location(tuple((b0 + b1) / 2))); bx.label = f"{tip}_{ad}"; bx.color = "#6b7280"; out.append(bx)
    return out
_isabet_v8 = A8.isabet
A8.ayak = ayak_v10

# ---------------- 3) montaj braketleri
BOSTA = ("ADC_bilgisayar", "BMS_kontaktor_sigorta_acil_durdurma", "joulemetre", "isik_korna_silecek_ayna", "semg4_kutu", "kablolar")
YAPI = ("taban_saci", "bolme_saci", "aku_tepsi", "aku_kutu")
def braketler(P, sase):
    """Kutu ile en yakın yapı (şase borusu, taban/bölme sacı, akü) arasındaki en kısa doğru üzerinde Ø20 çubuk braket; iki ucundan
    kutuya ve yapıya 3 mm gömülüp ikisinden de çıkarılır → iki yüzeye de oturur. Kablo demeti için 3 kelepçe."""
    yapi = katilar(sase) + [k for p in P if L(p).startswith(YAPI) for k in katilar(p)]
    out = []
    for p in P:
        if L(p) not in BOSTA: continue
        b = p.bounding_box()
        parcalar = [p]
        if L(p) == "kablolar":
            parcalar = []
            for j, f in enumerate((0.15, 0.5, 0.85)):
                x = b.min.X + f * b.size.X
                parcalar.append(p & bd.Box(40, 400, 400).moved(bd.Location((x, b.center().Y, b.center().Z))))
        for j, q in enumerate(parcalar):
            en = None
            for k in yapi:
                if not kutu_kes(q, k, 250): continue
                try:
                    d = q.distance_to(k)
                    if en is None or d < en[0]: en = (d, k)
                except Exception: continue
            if en is None: print("braket: yapı bulunamadı", L(p)); continue
            try:
                a_, b_ = q.closest_points(en[1]); a_, b_ = np.array(tuple(a_)), np.array(tuple(b_))
                u = (b_ - a_) / max(np.linalg.norm(b_ - a_), 1e-6)
                br = TD.cyl(a_ - u * 3.0, b_ + u * 3.0, 10)
                br = cikar(br, [p, en[1]], oran=0.05)
            except Exception as e: print("braket atlandı", L(p), e); continue
            br.label = f"montaj_braketi_{L(p)}" + (f"_{j + 1}" if len(parcalar) > 1 else ""); br.color = "#9aa1aa"; out.append(br)
    return out

# ---------------- 4) uydurma kuralları: (kesilen önekler, kesen önekler)
KURAL = [
    (("baglanti_pedi_", "dzus_", "mentese_", "kilit_"), ("kabuk_", "cam_", "bagaj_paneli")),
    (("ic_camurluk_",), ("kabuk_", "SASE")),
    (("cam_", "bagaj_paneli"), ("kabuk_",)),
    (("arka_maske",), ("kabuk_arka_panel", "isik_bandi", "sinyal_pence_", "maske_altin_cizgi", "arka_yazi_vaccino")),
    (("isik_bandi", "sinyal_pence_", "maske_altin_cizgi", "arka_valans", "kabuk_arka_tampon", "acil_durdurma_tabani"), ("kabuk_arka_panel",)),
    (("acil_durdurma_tabani",), ("kabuk_arka_tampon",)),
    (("sinyal_on_",), ("far_", "kabuk_")),
    (("hava_girisi_", "far_sol_insert", "far_sag_insert", "izgara_insert"), ("kabuk_on_clamshell", "kabuk_on_tampon")),
    (("kapi_kolu_",), ("kabuk_kapi_",)),
    (("teker_arkasi_kanatcik_",), ("kabuk_arka_clamshell",)),
    (("teker_onu_kanatcik_",), ("kabuk_on_tampon", "hava_girisi_")),
    (("silecek_kolu",), ("cam_on", "silecek_mili")),
    (("silecek_motoru", "silecek_motor_braketi"), ("kabuk_",)),
    (("sensor_taci",), ("kabuk_kabin_ust", "cam_on")),
    (("gosterge_kirisi",), ("direksiyon_kolonu",)),
    (("fren_hatlari_on_sag",), ("fren_hatlari_on_sol",)),
    (("P3_motor_kelepcesi",), ("motor_diferansiyel",)),
    (("bagaj_mandal_yuvasi_",), ("SASE",)),
]

def tum_parcalar_v10(surucu="adc_hafif"):
    global KABUK
    KABUK = [k for k in GK.parcalar_ham() if L(k).startswith(("kabuk_", "cam_"))]
    P = A9.tum_parcalar_v9(surucu)
    sase = next(p for p in P if L(p).startswith("sase"))
    # 46h: BMS/kontaktör ve joulemetre bagaj hacminin (z ±100) dışına
    for i, p in enumerate(P):
        dz = {"BMS_kontaktor_sigorta_acil_durdurma": 40.0, "joulemetre": -25.0}.get(L(p))
        if dz:
            q = p.moved(bd.Location((0, 0, dz))); q.label, q.color = p.label, p.color
            try: q.material = p.material
            except Exception: pass
            P[i] = q
    # ayaklar: şase borularından çıkar (eyer)
    for i, p in enumerate(P):
        if L(p).startswith("baglanti_ayagi_"): P[i] = cikar(p, katilar(sase), oran=0.5)
    P += braketler(P, sase)
    for kesilen, kesen in KURAL:
        ks = [q for q in P if L(q).startswith(tuple(x for x in kesen if x != "SASE"))] + (katilar(sase) if "SASE" in kesen else [])
        if kesen == ("direksiyon_kolonu",):                                # dönen kolon: 2 mm boşluklu delik
            ks2 = []
            for k in ks:
                try: ks2.append(bd.offset(k, 2.0))
                except Exception: ks2.append(k)
            ks = ks2
        for i, p in enumerate(P):
            if L(p).startswith(kesilen): P[i] = cikar(p, [k for k in ks if k is not p])
    return P

def mekanik_parcalar_v10(surucu="adc_hafif"):
    kab = set(L(k) for k in GK.parcalar_ham()) | {"bagaj_paneli_cam_arka"}
    return [p for p in tum_parcalar_v10(surucu) if L(p) not in kab]

@model
def vaccino_v10():
    return bd.Compound(children=tum_parcalar_v10(), label="Vaccino_v10_GT")

if __name__ == "__main__":
    print("vaccino_v10", vaccino_v10().id)
