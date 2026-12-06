"""Vaccino kapı (v3.2): D6 eşiği kaldırıldı, kapı tabandan çatıya açılır.
Menteşe ekseni: x=1150 dikmesi (düşey, y 0–557, z=±600) — mevcut düz boru, yeni kolon gerekmez; 2 menteşe kulağı.
Kilit: x=2150 dikmesinde karşılık plakası. Kapı: 2 düzlemli kabuk (alt düşey + üst eğik cam bölümü), 3 mm kompozit temsili.
Koordinat: şase (X boyuna, Y düşey, Z yanal). Sol kapı z>0; sağ = ayna."""
import numpy as np
import build123d as bd
from cad import model

R = 15.0                       # boru dış yarıçapı
ZS = 600.0                     # yan düzlem
X0, X1 = 1150.0, 2150.0        # ön/arka dikme
YB = 557.0                     # bel hattı (A-direği kırılması)
UST = [(1255.0, 945.0, 315.0), (2150.0, 950.0, 320.0)]   # çatı yan rayı
YM = (80.0, 480.0)             # menteşe yükseklikleri
YK = 300.0                     # kilit yüksekliği
EKSEN = (X0 - 22.0, ZS + 28.0) # menteşe pimi ekseni (x, z): dikmenin ön-dışında

def plaka(pts3, t, normal):
    w = bd.Wire.make_polygon([bd.Vector(*p) for p in pts3], close=True)
    f = bd.Face(w); return bd.extrude(f, t, dir=bd.Vector(*normal)).solid()

def mentese_kulagi(y, s=1):
    """Dikmeye kaynaklı 5 mm Al kulak (6061), Ø8 pim deliği; kapı tarafı yarım çatal kapıda."""
    z0 = s * ZS
    k = bd.Box(40, 5, 36).moved(bd.Location((X0 - 14, y, z0 + s * 14))).solid()
    goz = bd.Solid.make_cylinder(9, 5, bd.Plane(origin=(EKSEN[0], y - 2.5, s * EKSEN[1]), z_dir=(0, 1, 0)))
    pim = bd.Solid.make_cylinder(4, 5, bd.Plane(origin=(EKSEN[0], y - 2.5, s * EKSEN[1]), z_dir=(0, 1, 0)))
    p = (k + goz) - pim
    for yy in (y - 10, y + 5):    # pim (temsil) kulak + kapı yarım çatalı arası
        pass
    return p

def kilit_karsiligi(s=1):
    p = bd.Box(30, 60, 5).moved(bd.Location((X1 - 8, YK, s * (ZS + 17)))).solid()
    return p

def kapi_paneli(s=1):
    """Alt bölüm: x 1145–2165, y −10…557, z=600+R+5 düzleminde. Üst bölüm: bel → çatı rayı, eğik (cam/polikarbon)."""
    zo = ZS + R + 5
    alt = plaka([(X0 - 10, -10, s * zo), (X1 + 15, -10, s * zo), (X1 + 15, YB, s * zo), (X0 - 10, YB, s * zo)], 2, (0, 0, s))   # 2 mm cam elyaf
    for y in YM:      # menteşe kulağı oyukları (kapı tarafı menteşe yaprağı burada perçinlenir)
        alt = alt - bd.Box(36, 9, 20).moved(bd.Location((X0 - 4, y, s * (zo + 1.5)))).solid()
    # üst: bel hattından çatı rayına, rayların 20 mm dışında
    a = np.array([X0 - 10, YB, zo]); b = np.array([X1 + 15, YB, zo])
    c = np.array([UST[1][0] + 15, UST[1][1] + 10, UST[1][2] + 22]); d = np.array([UST[0][0] - 5, UST[0][1] + 10, UST[0][2] + 22])
    P = [a, b, c, d]
    for q in P: q[2] *= s
    ust = None
    for tri in ((P[0], P[1], P[2]), (P[0], P[2], P[3])):      # eğik bölüm düzlemsel değil → iki üçgen
        n = np.cross(tri[1] - tri[0], tri[2] - tri[0]); n = n / np.linalg.norm(n); n = n if n[2] * s > 0 else -n
        pl = plaka([tuple(q) for q in tri], 3, tuple(n)); ust = pl if ust is None else ust + pl
    # cam açıklığı (polikarbon ayrı parça): üst bölümde çerçeve 40 mm
    return alt, ust

def parcalar(s=1, acik_derece=0.0):
    tag = "sol" if s > 0 else "sag"
    out = []
    for y in YM:
        k = mentese_kulagi(y, s); k.label = f"mentese_kulagi_{tag}_y{int(y)}"; k.color = "#a3a3a3"; out.append(k)
    k = kilit_karsiligi(s); k.label = f"kilit_karsiligi_{tag}"; k.color = "#a3a3a3"; out.append(k)
    alt, ust = kapi_paneli(s)
    if acik_derece:
        ax = bd.Axis((EKSEN[0], 0, s * EKSEN[1]), (0, s * 1, 0))
        alt = alt.rotate(ax, -acik_derece); ust = ust.rotate(ax, -acik_derece)
    alt.label = f"kapi_alt_{tag}"; alt.color = bd.Color(0.93, 0.93, 0.95, 0.55)
    ust.label = f"kapi_cam_{tag}"; ust.color = bd.Color(0.55, 0.75, 0.95, 0.35)
    return out + [alt, ust]

@model
def kapilar():
    return bd.Compound(children=parcalar(1) + parcalar(-1), label="kapilar")
