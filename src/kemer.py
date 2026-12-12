"""5 noktalı yarış kemeri (Rev C, 2 Ara 2026) — Madde 29: 5 noktalı, ana yapıya bağlı, omuz bağlantısı omuz üstünün altında.
Sürücüsüz montajda kayışlar koltuğa serili ve tokada birleşik (döner kilitli toka, Ø76) çizilir.
  Omuz ×2: 2" (46 mm görünür), D8 borusuna (x2150 y550, z=±90) sarmalı bağlantı → sırt yarıklarından geçip oturağa.
  Bel ×2: 2" (44 mm, yarık 45), taban X borularına (B025/B026, z=±215) kaynaklı 5 mm kulak + çelik bağlantı plakası + M10.
  Bacak arası ×1: 2" (44), D11 koltuk rayına (x1450, z=0) kaynaklı kulak.
Katalog: FIA 8853-2016 uyumlu 5 noktalı kemer (ör. 2"/2" hafif seri), ≈1,2 kg. Koordinat: şase, mm."""
import sys
from pathlib import Path
import numpy as np
import build123d as bd
from cad import model
sys.path.insert(0, str(Path(__file__).parent))
import koltuk as KL

T = 2.0
PAY = 0.0          # oyuk kesicileri için kayış büyütme payı (mm)
R_, N_ = KL.profil(200)

def yuzey(x, ust=0.0):
    """Koltuk iç (sürücü tarafı) köpük yüzeyi üzerinde nokta ve yüzey normali (gövdeye doğru), x'e göre (oturak/sırt)."""
    i = int(np.argmin(np.abs(R_[:, 0] - x) + 1000 * (R_[:, 0] < x - 60)))
    p, n = R_[i], N_[i]; v0 = 4.0 if p[0] < 1590 else 8.0
    return p + n * (v0 - T / 2 - 1.8 - ust), -n

def sirt(y):
    i = int(np.argmin(np.abs(R_[:, 1] - y) + 1000 * (R_[:, 0] < 1590)))
    p, n = R_[i], N_[i]; v0 = 8.0
    return p + n * (v0 - T / 2 - 1.8), -n, p, n

def kayis(noktalar, genislik, ad):
    """noktalar: [(p3, genişlik yönü)] → ruled loft (sürekli kayış)."""
    tel = []; ayik = []
    for p, w in noktalar:
        if not ayik or np.linalg.norm(np.asarray(p, float) - np.asarray(ayik[-1][0], float)) > 4.0: ayik.append((p, w))
    noktalar = ayik
    s = None
    for i in range(len(noktalar) - 1):
        p, w = np.asarray(noktalar[i][0], float), np.asarray(noktalar[i][1], float)
        q = np.asarray(noktalar[i + 1][0], float); tg = q - p; L = float(np.linalg.norm(tg)); tg /= L
        w = w - (w @ tg) * tg; w /= np.linalg.norm(w)
        pl = bd.Plane(origin=tuple(p), x_dir=tuple(tg), z_dir=tuple(np.cross(tg, w)))
        seg = bd.Box(L, genislik + 2 * PAY, T + 2 * PAY, align=(bd.Align.MIN, bd.Align.CENTER, bd.Align.CENTER)).moved(pl.location).solid()
        if i > 0:                                                          # kıvrım: kalınlık çapında silindir
            seg = seg + bd.Solid.make_cylinder(T / 2 + PAY, genislik + 2 * PAY, bd.Plane(origin=tuple(p - w * (genislik / 2 + PAY)), z_dir=tuple(w)))
        s = seg if s is None else s + seg
    s.label = ad; s.color = "#1e3a8a"; return s

TOKA_X = 1500.0
def toka_konumu():
    p, n = yuzey(TOKA_X, ust=1.0)                                   # toka kayış uçlarının üstüne oturur
    return np.r_[p, 0.0], np.r_[n, 0.0]

def omuz(sz):
    z0 = sz * 90.0; out = []
    tube = np.array([2150.0, 550.0])
    pf, nf, pr, nr = sirt(470.0)
    arka = pr + nr * (8 + 17 + 3 + 4)                                         # koltuk kabuğunun arkası
    # D8 sarması: borunun önünden üstüne
    for ang in np.radians([-30, 20, 70, 120, 170, 215]):            # boruya sarılma: arkadan üstten öne
        q = tube + 18.0 * np.array([np.cos(ang), np.sin(ang)]); out.append((np.r_[q, z0], [0, 0, 1]))
    out.append((np.r_[arka, z0], [0, 0, 1]))
    for y in range(470, 140, -15):
        p, n, _, _ = sirt(y); out.append((np.r_[p, z0], [0, 0, 1]))
    tp, _ = toka_konumu()
    for x, zz in ((1590, z0 * 0.9), (1570, z0 * 0.85), (1550, z0 * 0.7), (TOKA_X + 30, sz * 40.0)):
        p, _ = yuzey(x); out.append((np.r_[p, zz], [0, 0, 1]))
    return kayis(out, 46.0, f"kemer_omuz_{'sol' if sz > 0 else 'sag'}")

def bel(sz):
    yar = KL.olcu(R_[int(np.argmin(np.abs(R_[:, 0] - 1545) + 1000 * (R_[:, 0] > 1590)))])
    w = yar[0] + 5.0
    anc = np.array([1150 + (600 - 215) / 1200 * 1000.0, BEL_DELIK_Y, sz * 215.5])     # A2 kulağının deliği; kayış ucu düz, plakanın iç yüzüne yaslı (kalınlık z'de)
    ys = 69.0; xs = 1534.0
    pts = [(anc, [0, 1, 0]), (np.array([xs, ys - 25, sz * (w + 24)]), [0, 1, 0]), (np.array([xs, ys, sz * (w + 16)]), [0, 1, 0]),
           (np.array([xs, ys, sz * (w - 4)]), [0, 1, 0])]
    p, n = yuzey(1520); pts.append((np.r_[p, sz * (w - 25)], [1, 0, 0]))
    p, n = yuzey(TOKA_X + 15); pts.append((np.r_[p, sz * 120.0], [1, 0, 0])); p, n = yuzey(TOKA_X + 5); pts.append((np.r_[p, sz * 45.0], [1, 0, 0]))
    s = kayis(pts, 44.0, f"kemer_bel_{'sol' if sz > 0 else 'sag'}")
    import sase_konfig
    for d in sase_konfig.boru_dolulari(1300, 1700):
        s = s - d
    s.label = f"kemer_bel_{'sol' if sz > 0 else 'sag'}"; s.color = "#1e3a8a"; return s

def bacak():
    anc = np.array([1426.0, BACAK_DELIK_Y, 0.0])                         # A2 kulağının deliği (önünde)
    p0, n0 = yuzey(1428)
    pts = [(anc, [0, 0, 1]), (np.r_[p0 - n0 * 28, 0.0], [0, 0, 1]), (np.r_[p0 - n0 * 4, 0.0], [0, 0, 1]), (np.r_[p0, 0.0], [0, 0, 1])]
    for x in (1450, 1475): p, _ = yuzey(x); pts.append((np.r_[p, 0.0], [0, 0, 1]))
    return kayis(pts, 44.0, "kemer_bacak_arasi")

def toka():
    c, n = toka_konumu()
    s = bd.Solid.make_cylinder(38.0 + PAY, 12.0 + PAY, bd.Plane(origin=tuple(c - n * PAY), z_dir=tuple(n))) + \
        bd.Solid.make_cylinder(16.0, 6.0, bd.Plane(origin=tuple(c + n * 12), z_dir=tuple(n)))
    s.label = "kemer_toka_doner_kilit"; s.color = "#9ca3af"; return s

KULAK = dict(t=6.0, R=20.0, delik=11.0, takviye=3.0, takviye_boy=60.0)   # A2 (12 Ara, kaptan onayı): 6 mm 6061-T6 + 3 mm takviye
BEL_DELIK_Y, BACAK_DELIK_Y = 42.0, 32.0                                    # delik merkezleri (somun/baş boruya değmez)

def _takviye(p, u, yon_kes):
    """Boruyu saran 3 mm takviye levhası (boru Ø30): p boru ekseninde, u eksen; yon_kes: levhanın kaldığı yarım uzay kutusu."""
    s = cyl_(p - u * KULAK["takviye_boy"] / 2, p + u * KULAK["takviye_boy"] / 2, 15.0 + KULAK["takviye"], 15.0)
    return s.intersect(yon_kes)

def cyl_(a, b, r, ri=0.0):
    a, b = np.asarray(a, float), np.asarray(b, float); d = b - a; L = float(np.linalg.norm(d))
    s = bd.Solid.make_cylinder(r, L, bd.Plane(origin=tuple(a), z_dir=tuple(d / L)))
    return s - bd.Solid.make_cylinder(ri, L, bd.Plane(origin=tuple(a), z_dir=tuple(d / L))) if ri else s

def kulaklar():
    """A2: kulak 6 mm 6061-T6, üstü R20 (delikten kenara 20), delik Ø11 (7/16"-20 UNF kemer cıvatası); boruya 3 mm takviye levhası
    (yarım kabuk, 60 mm) ile TIG. Kulak düzlemi kayış çekme doğrultusunu içerir (düzlem dışı eğilme yok). Hesap: out/kemer_kulagi_v11.json."""
    out, t, R = [], KULAK["t"], KULAK["R"]
    for sz in (1, -1):
        x = 1150 + (600 - 215) / 1200 * 1000.0                          # B138 (77–48) çaprazı üstü, z = ±215
        z0, z1 = sz * 217.5, sz * (217.5 + t)
        zl, zh = min(z0, z1), max(z0, z1)
        k = bd.Box(2 * R, BEL_DELIK_Y - 8.0, zh - zl, align=(bd.Align.CENTER, bd.Align.MIN, bd.Align.MIN)).moved(bd.Location((x, 8.0, zl))).solid()
        k = k + cyl_([x, BEL_DELIK_Y, zl], [x, BEL_DELIK_Y, zh], R)
        u = np.array([200.0, 0, -240.0 * sz]); u /= np.linalg.norm(u)
        k = k + _takviye(np.array([x, 0.0, sz * 215.0]), u, bd.Box(200, 40, 200, align=(bd.Align.CENTER, bd.Align.MIN, bd.Align.CENTER)).moved(bd.Location((x, -3.0, sz * 215.0))).solid())
        k = k - cyl_([x, BEL_DELIK_Y, zl - 1], [x, BEL_DELIK_Y, zh + 1], KULAK["delik"] / 2)
        k.label = f"kemer_kulagi_bel_{'sol' if sz > 0 else 'sag'}"; k.color = "#94a3b8"; out.append(k)
    x0, x1 = 1450.0 - 15.0 - t, 1450.0 - 15.0                           # B139 (x 1450, z boyunca) önü
    k = bd.Box(t, BACAK_DELIK_Y + 6.0, 2 * R, align=(bd.Align.MIN, bd.Align.MIN, bd.Align.CENTER)).moved(bd.Location((x0, -6.0, 0.0))).solid()
    k = k + cyl_([x0, BACAK_DELIK_Y, 0], [x1, BACAK_DELIK_Y, 0], R)
    k = k + _takviye(np.array([1450.0, 0.0, 0.0]), np.array([0, 0, 1.0]),
                     bd.Box(40, 60, 80, align=(bd.Align.MAX, bd.Align.MIN, bd.Align.CENTER)).moved(bd.Location((1452.0, -8.0, 0.0))).solid())
    k = k - cyl_([x0 - 1, BACAK_DELIK_Y, 0], [x1 + 1, BACAK_DELIK_Y, 0], KULAK["delik"] / 2)
    k.label = "kemer_kulagi_bacak"; k.color = "#94a3b8"; out.append(k)
    return out

def parcalar():
    om = [omuz(1), omuz(-1)]
    be = []
    for b, o in zip((bel(1), bel(-1)), om):                          # bel kayışı omuz kayışının altından
        lab = b.label; b = b - o; b.label = lab; b.color = "#1e3a8a"; be.append(b)
    ba = bacak(); tk = toka() - ba; tk.label = "kemer_toka_doner_kilit"; tk.color = "#9ca3af"   # bacak arası kayışı tokanın altına girer
    return om + be + [ba, tk] + kulaklar()

OYULAN = ("koltuk_kopuk", "koltuk_kabuk", "bolme_saci")
def oyuklar(parts):
    """Kayışların geçtiği köpük oyukları ve bölme sacı kemer yarıkları (sacda 50×6 yarık; köpükte kayış izi)."""
    global PAY
    PAY = 0.4
    try:
        kes = [toka(), bacak(), omuz(1), omuz(-1), bel(1), bel(-1)]
    finally:
        PAY = 0.0
    out = []
    for p in parts:
        if (p.label or "").startswith(OYULAN):
            q = p; bb = p.bounding_box()
            for k in kes:
                kb = k.bounding_box()
                if not (kb.max.X < bb.min.X or kb.min.X > bb.max.X or kb.max.Y < bb.min.Y or kb.min.Y > bb.max.Y or kb.max.Z < bb.min.Z or kb.min.Z > bb.max.Z):
                    try:
                        r = q - k
                        sol = r.solids() if hasattr(r, "solids") else [r]
                        q = max(sol, key=lambda x: x.volume) if len(sol) > 1 else (sol[0] if sol else r)
                    except Exception:
                        pass
            q.label, q.color = p.label, p.color; out.append(q)
        else:
            out.append(p)
    return out

@model
def kemer_koltuk():
    return bd.Compound(children=KL.parcalar() + parcalar(), label="kemer_koltuk").rotate(bd.Axis.X, 90)

if __name__ == "__main__":
    print("ID", kemer_koltuk().id)
