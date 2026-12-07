"""v9 hedefli çakışma: tam montajın `cad model interference`ı 16 GB'a sığmadı. Kabuk ve v9'da eklenen/değişen parçalar ile
sınır kutusu kesişen her parça çifti için gerçek ortak hacim ölçülür → out/cakisma_v9.json. Çalıştır: cad run src/cakisma_v9.py"""
import sys, json, gc
from pathlib import Path
import build123d as bd
from cad import model
sys.path.insert(0, str(Path(__file__).parent))
import arac_v9 as A9
ROOT = Path(__file__).parent.parent
HEDEF = ("kabuk_", "cam_", "bagaj_", "silecek", "kapi_kolu", "ic_camurluk", "sinyal_", "baglanti_ayagi_kabin_ust_on", "baglanti_pedi_kabin_ust_on",
         "dzus_kabin_ust_on", "ayna_kamerasi", "far_", "izgara", "hava_girisi", "arka_", "isik_bandi", "maske", "difuzor", "plaka", "acil_durdurma",
         "sensor_taci", "teker_arkasi")

def hesapla(P):
    def L(p): return p.label or "?"
    kut = [p.bounding_box() for p in P]
    def kes(a, b, pay=0.5):
        return not (a.max.X < b.min.X - pay or b.max.X < a.min.X - pay or a.max.Y < b.min.Y - pay or b.max.Y < a.min.Y - pay or a.max.Z < b.min.Z - pay or b.max.Z < a.min.Z - pay)
    sonuc, hata, n = [], [], 0
    for i, p in enumerate(P):
        if not L(p).startswith(HEDEF): continue
        for j, q in enumerate(P):
            if j == i or (L(q).startswith(HEDEF) and j < i) or not kes(kut[i], kut[j]): continue
            n += 1
            try:
                v = (p & q).volume
                if v > 1.0: sonuc.append(dict(a=L(p), b=L(q), hacim_mm3=round(v, 1)))
            except Exception as e: hata.append(dict(a=L(p), b=L(q), hata=str(e)[:80]))
            gc.collect()
    sonuc.sort(key=lambda r: -r["hacim_mm3"])
    # Madde 46b ön: dingil ortası (y115) ve üstünde, önden bakınca ön lastik dış omzunun görünen bandı
    ON = {}
    for t in [p for p in P if L(p) in ("lastik_on", "lastik_on_sag")]:
        bt = t.bounding_box(); sz = 1 if bt.center().Z > 0 else -1; on_k = [p for p in P if L(p).startswith(("kabuk_on", "hava_girisi", "far_", "izgara", "sinyal_on"))]
        acik = []
        for y in (115, 118, 121, 125, 130, 140, 160):
            for zz in (570, 576, 580, 584, 587):
                z = sz * zz; isabet = None
                for p in on_k:
                    for h in p.find_intersection_points(bd.Axis((-2000, y, z), (1, 0, 0))):
                        v = h[0] if isinstance(h, tuple) else h
                        if isabet is None or v.X < isabet: isabet = v.X
                if isabet is None or isabet > bt.min.X + 30: acik.append((y, zz))
        ON[L(t)] = acik
    (ROOT / "out/cakisma_v9.json").write_text(json.dumps(dict(not_="Hedefli: kabuk + v9 parçaları × sınır kutusu kesişen tüm parçalar; >1 mm³ ortak hacim listelenir. Mekanik–mekanik çiftler (v8'den) bu taramada yok.",
        on_lastik_46b_acik_noktalar=ON, cift_sayisi=n, cakisma_sayisi=len(sonuc), cakismalar=sonuc, olculemeyen=hata), ensure_ascii=False, indent=1))
    print("çift", n, "çakışma", len(sonuc), "ölçülemeyen", len(hata))
    for r in sonuc[:40]: print(r)
    return sonuc

@model
def cakisma_v9_hesap():
    """İşçide çalışır: montaj bir kez kurulur, çakışmalar aynı süreçte ölçülür (16 GB'a iki kopya sığmıyor). Sonuç json olarak yazılır."""
    hesapla(A9.tum_parcalar_v9())
    return bd.Box(1, 1, 1)

if __name__ == "__main__":
    print("cakisma_v9_hesap", cakisma_v9_hesap().id)
