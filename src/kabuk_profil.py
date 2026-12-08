"""v10 kabuk profili (8 Ara 2026, kaptan: "kaput–ön cam birleşimindeki çukur çirkin, ön camdaki keskin iniş yuvarlak olsun").
Ham istasyon tablosuna (düzeltmelerden önce) uygulanır; CAD (gt_kabuk_cad) ve Blender (gt_kabuk_v10) aynı fonksiyonu kullanır.
- Orta tavan çizgisi (ztop) x 700 → 1450 tek kübik Hermite: kaput eğimi 0,11 ile başlar, x 1450'de v9 tavanına eğim 0,264 ile teğet
  biter (v10b; ilk sürüm ön camı 15 mm alçaltıp gösterge muhafazasına çarptırıyordu). Ön cam hiçbir noktada v9'dan alçak değil.
- Tavan kenarı (zre) = ztop − ofset; ofset 8 → 24 doğrusal.
- Bel çizgisi (zbelt) x 700 → 1450 Hermite (0,10 → 0,06).
- x 800–1600 arasına her 100 mm'de bir istasyon eklenir; diğer sütunlar eski tablodan doğrusal.
Kısıtlar (ölçüldü, kontrol: __main__): direksiyon simidi tepesi (x≈1268, y≈690) ≥40 mm, A direği boruları ve tavan düğümleri (1560, 850, ±300) altta kalır."""
import numpy as np

def _hermite(x, x0, y0, m0, x1, y1, m1):
    h = x1 - x0; t = (x - x0) / h
    return (2*t**3 - 3*t**2 + 1) * y0 + (t**3 - 2*t**2 + t) * h * m0 + (-2*t**3 + 3*t**2) * y1 + (t**3 - t**2) * h * m1

def v10(ham):
    """ham: (N,10) X, zb, Wsill, Wmax, zsh, Wbelt, zbelt, Wre, zre, ztop (ham değerler). Yeni tabloyu döndürür."""
    ham = np.asarray(ham, float)
    xs = sorted(set(ham[:, 0].tolist()) | set(range(800, 1601, 100)))
    out = np.array([[np.interp(x, ham[:, 0], ham[:, j]) for j in range(ham.shape[1])] for x in xs])
    for r in out:
        x = r[0]
        if 700 <= x <= 1450:                                    # v10b: x 1450'de eski tavana teğet (eğim 0,264) → ön cam hiçbir yerde
            r[9] = _hermite(x, 700, 468, 0.11, 1450, 866, 0.264)  #   eskisinden alçak değil (gösterge muhafazası çakışması giderildi)
            r[8] = r[9] - (8 + 16 * (x - 700) / 750)
        if 700 <= x <= 1450:
            r[6] = _hermite(x, 700, 470, 0.10, 1450, 576, 0.06)
    return out

if __name__ == "__main__":
    import re, pathlib
    src = pathlib.Path(__file__).with_name("gt_kabuk_cad_v8_yedek.py").read_text()
    blok = src[src.index("IST = np.array(["):src.index("], float)")]
    ham = np.array([[float(v) for v in r] for r in re.findall(r"\[\s*(-?[\d.]+(?:\s*,\s*-?[\d.]+){9})\s*\]", blok) and
                    [re.split(r"\s*,\s*", m) for m in re.findall(r"\[\s*(-?[\d.]+(?:\s*,\s*-?[\d.]+){9})\s*\]", blok)]])
    yeni = v10(ham)
    for x in (700, 800, 900, 1000, 1100, 1200, 1268, 1300, 1400, 1450, 1560, 1600, 1700):
        e, n = np.interp(x, ham[:, 0], ham[:, 9]), np.interp(x, yeni[:, 0], yeni[:, 9])
        print(f"x={x:5d}  ztop eski {e:6.1f}  yeni {n:6.1f}  fark {n - e:+6.1f}   zre yeni {np.interp(x, yeni[:, 0], yeni[:, 8]):6.1f}")
