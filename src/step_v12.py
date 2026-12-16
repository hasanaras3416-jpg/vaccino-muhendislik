"""Vaccino v12 STEP paketi → export/vaccino_v12/Vaccino_v12_STEP.zip (01 mekanik + 02 kabuk ve camlar; aynı koordinat).
Büyük kabuk/cam parçalarında ofset (iç) yüzler atılır → dış yüzey + kenar şeridi (DEVIR/07 madde 12); diğer parçalardaki ofset
yüzler B-spline'a çevrilir. Her iki dosyada OFFSET_SURFACE = 0 hedeflenir. Çalıştır: cad run src/step_v11.py"""
import sys, zipfile
from pathlib import Path
import build123d as bd
from cad import model
sys.path.insert(0, str(Path(__file__).parent))
import arac_v11 as A10
GK = A10.GK
OUT = Path(__file__).resolve().parent.parent / "export/vaccino_v12"
BUYUK = ("kabuk_", "cam_", "bagaj_paneli", "ic_camurluk")

def _donustur(P, yuzey_hepsi=False):
    out = []
    for p in P:
        GK.YUZEY_MODU = yuzey_hepsi or A10.L(p).startswith(BUYUK)
        try: out.append(GK.nurbsla(p))
        finally: GK.YUZEY_MODU = False
    return out

def _ayir():
    P = A10.tum_parcalar_v11()
    kab = set(A10.L(k) for k in GK.parcalar_ham()) | {"bagaj_paneli_cam_arka"}
    return [p for p in P if A10.L(p) not in kab], [p for p in P if A10.L(p) in kab]

GRUPLAR = [
    ("01a_sase_saclar", ("sase", "taban_saci", "bolme_saci", "cekme_kancasi", "aku_tepsi", "bagaj_kabi")),
    ("01b_suspansiyon_direksiyon_teker", ("alt_salincak", "ust_salincak", "rot_", "coilover", "amortisor", "porya", "rulman", "gobek", "jant",
                                          "lastik", "fren_disk", "disk_", "kaliper", "kremayer", "direksiyon", "teker_", "salincak", "pinyon", "kolon", "rotil_")),
    ("01c_tahrik_fren_enerji", ("P", "motor", "aks", "fren", "aku", "BMS", "joulemetre", "ADC", "semg4", "kablolar", "isik_korna", "montaj_braketi", "kontaktor")),
    ("01g_surucu_modeli", ("surucu",)),
    ("01d_ic_donanim", ("koltuk", "kemer", "gosterge", "nextion", "pedal", "ADC_", "kask")),
    ("01e_baglantilar_sensorler", ("baglanti_", "dzus_", "mentese_", "kilit_", "bagaj_mandal", "ayna", "sensor", "lidar", "otonom", "kamera")),
]
def _grup(ad):
    for g, on in GRUPLAR:
        if ad.startswith(on): return g
    return "01f_diger"

@model
def vaccino_v12_step_mekanik():
    """Mekanik STEP'ler alt sistem başına ayrı dosya, işçinin içinde yazılır (tek dosya 16 GB'a sığmadı). STEP_MODU: kabuğa göre kırpılan
    bağlantılar ofsetsiz yaklaşık kabuk hacmiyle kırpılır (ofset yüzlerin B-spline dönüşümü devasa dosya üretiyordu; fark ≤ ~1,3 mm)."""
    import gc
    A10.A10.STEP_MODU = True
    try: m, _ = _ayir()
    finally: A10.A10.STEP_MODU = False
    m = _donustur(m)
    gr = {}
    for p in m: gr.setdefault(_grup(A10.L(p)), []).append(p)
    OUT.mkdir(parents=True, exist_ok=True); yaz = []
    for g, L in sorted(gr.items()):
        f = OUT / f"Vaccino_v12_{g}.step"
        if f.exists() and f.stat().st_size > 1000: yaz.append(f"{g}: önceden yazılmış"); continue      # yeniden başlamaya dayanıklı
        bd.export_step(bd.Compound(children=L, label=f"Vaccino_v12_{g}"), str(f)); yaz.append(f"{g}: {len(L)} parça"); gc.collect()
    print("MEKANIK_STEP", yaz)
    return bd.Box(1, 1, 1)

KGRUP = [("02a_kabuk_panelleri", ("kabuk_",)), ("02b_camlar", ("cam_", "bagaj_paneli"))]
@model
def vaccino_v12_step_kabuk():
    """Kabuk STEP'leri: paneller / camlar / trim–lamba–aksesuar ayrı dosya, işçide yazılır. Büyük kabuk ve camlarda ofset (iç) yüzler atılır
    (dış yüzey + kenar şeridi); trimler STEP_MODU'nda ofsetsiz yaklaşık kabukla kırpılır."""
    import gc
    A10.A10.STEP_MODU = True
    try: _, k = _ayir()
    finally: A10.A10.STEP_MODU = False
    k = _donustur(k, yuzey_hepsi=True)          # kabuk grubu: ofset yüzlü bütün parçalar dış yüzey + kenar (trim B-spline dönüşümü bellek taşırıyordu)
    gr = {}
    for p in k:
        ad = A10.L(p); g = next((g for g, on in KGRUP if ad.startswith(on)), "02c_trim_lamba_aksesuar"); gr.setdefault(g, []).append(p)
    OUT.mkdir(parents=True, exist_ok=True); yaz = []
    for g, L in sorted(gr.items()):
        f = OUT / f"Vaccino_v12_{g}.step"
        if f.exists() and f.stat().st_size > 1000: yaz.append(f"{g}: önceden yazılmış"); continue
        bd.export_step(bd.Compound(children=L, label=f"Vaccino_v12_{g}"), str(f)); yaz.append(f"{g}: {len(L)}"); gc.collect()
    print("KABUK_STEP", yaz)
    return bd.Box(1, 1, 1)

if __name__ == "__main__":
    # Bellek: her aşama ayrı süreçte → `cad run src/step_v11.py mekanik`, `... kabuk`, `... zip`
    OUT.mkdir(parents=True, exist_ok=True)
    f2 = "Vaccino_v12_02_kabuk_ve_camlar.step"
    if "mekanik" in sys.argv:
        print("mekanik", vaccino_v12_step_mekanik().id)
    if "kabuk" in sys.argv:
        print("kabuk", vaccino_v12_step_kabuk().id)
    if "zip" in sys.argv:
        eski = OUT / "Vaccino_v12_STEP.zip"                                # 12 Ara: yalnız bir aşama yeniden üretildiyse
        if eski.exists():                                                   # diğer aşamanın dosyaları eski zip'ten taşınır
            with zipfile.ZipFile(eski) as z:                                # (önce zip, yeni üretilmeyen 01 dosyalarını düşürüyordu)
                for n in z.namelist():
                    if not (OUT / n).exists(): z.extract(n, OUT)
        dosyalar = sorted(f.name for f in OUT.glob("Vaccino_v12_0*.step"))
        with zipfile.ZipFile(OUT / "Vaccino_v12_STEP.zip", "w", zipfile.ZIP_DEFLATED, compresslevel=9) as z:
            for f in dosyalar: z.write(OUT / f, f)
        for f in dosyalar: (OUT / f).unlink()
        print("STEP_ZIP", dosyalar, (OUT / "Vaccino_v12_STEP.zip").stat().st_size // 1_000_000, "MB")
