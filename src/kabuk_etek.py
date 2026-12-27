"""V13 yan etek (geniş marşpiyel) biçimi — 1230 mm alt şaseyi V12 kabuğunun kapı altında örter (27 Ara 2026, eskiz; DEVIR/22).
Blender eskizi ve (onaydan sonra) CAD aynı fonksiyonları kullanır. Araç koordinatı mm; z yarı genişlik (sol)."""
import numpy as np
W = 637.0                    # eteğin dış yarı genişliği → toplam 1274 (sınır 1300)
X0, X1 = 1003.0, 2184.0      # ön clamshell bitişinden hemen sonra … arka teker davlumbazından hemen önce
ALT, R, KAL = -50.0, 50.0, 3.0   # alt yüz (V12 kabuğunun en alçak noktasıyla aynı), dış köşe yarıçapı (46i ≥ R50), et
Y_UST = 97.0                 # kapı alt kenarı y 100'ün altında biter
def cerceve_dis(x): return np.interp(x, [764.1, 1144.1, 2165.0], [265.0, 615.0, 615.0])
def gen(x):
    """x'teki dış yarı genişlik: önde çerçeveyi izler, arkada planda R50 ile döner."""
    x = np.asarray(x, float); on = cerceve_dis(x) + 40.0; k = 9.0
    w = -k * np.log(np.exp(-on / k) + np.exp(-W / k))                 # yumuşak en küçük
    a = np.clip(x - (X1 - R), 0, R); return w - (R - np.sqrt(np.maximum(R * R - a * a, 0)))
def kesit(w, z_govde=569.0, n=10):
    """(z, y) dış çizgi: taban → R köşe → dik yan → omuz → gövde yüzü (kapı altı)."""
    t = np.linspace(-np.pi / 2, 0, n); P = [(w - 150, ALT + 1), (w - 90, ALT)] + [(w - R + R * np.cos(a), ALT + R + R * np.sin(a)) for a in t]
    p0, p1, p2, p3 = map(np.array, ((w, 20.0), (w, 62.0), (max(z_govde, 0) + min(40, max(w - z_govde, 0)), 82.0), (min(z_govde, w), Y_UST)))
    for s in np.linspace(0, 1, n): P.append(tuple((1 - s)**3 * p0 + 3 * s * (1 - s)**2 * p1 + 3 * s * s * (1 - s) * p2 + s**3 * p3))
    return np.array(P)
