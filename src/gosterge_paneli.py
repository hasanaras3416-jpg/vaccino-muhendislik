"""Göğüs paneli (gösterge paneli): 1× 7" Nextion (referans NX8048P070, 800×480; dış ölçü 181×108×11 mm VARSAYIM, tedarikte teyit).
Yerleşim mantığı:
  - Sürücü gözü (kask merkezi) → simit üst yarısı (göbek kolu ile jant iç kenarı arası) → ekran. Simit merkezinden bakış
    direksiyon kolonu/göbeğe çarptığı için ekran simidin ÜST açıklığından görülecek yüksekliğe konur.
  - Ekran yüzü göze dik (bakış doğrusuna normal), üstte 25 mm güneşlik.
  - Taşıyıcı: Ø20×1,5 Al kiriş, ön halka dikmelerine (x=1150, z=±600) iki parçalı cıvatalı kelepçe ile — ŞASEYE KAYNAK YOK,
    şase/kesim listesi değişmez. Muhafaza kirişe 3 mm Al braketle bağlanır.
  - Yan kanatlarda: sol: korna + ekran sayfa butonu (Ø22), sağ: sürüş modu anahtarı + acil durdurma tekrarlayıcısı yeri (Ø22, temsili).
Çıktı: parcalar() → etiketli katılar; gorus_kontrol() → ekranın sürücüden görünen oranı."""
import sys
from pathlib import Path
import numpy as np
sys.path.insert(0, str(Path(__file__).parent))
import ic_donanim as ID

GOZ = np.array([ID.KASK[0] - 60.0, ID.KASK[1] - 10.0, 0.0])        # göz, kask merkezinin ~60 mm önü
EKRAN_C = np.array([1150.0, 593.0, 0.0])
NX = dict(W=181.0, H=108.0, T=11.0, aktif=(154.2, 85.9))           # VARSAYIM: 7" Nextion dış ölçüsü
KUTU = dict(W=205.0, H=130.0, D=42.0, et=2.5)
KIRIS_Y, KIRIS_X, KIRIS_R, KIRIS_t = 515.0, 1150.0, 10.0, 1.5
DIKME_Z, DIKME_R = 600.0, 15.0

def eksenler():
    n = GOZ - EKRAN_C; n /= np.linalg.norm(n)                         # ekran normali (sürücüye)
    z = np.array([0, 0, 1.0]); y = np.cross(n, z); y /= np.linalg.norm(y)
    if y[1] < 0: y = -y
    return n, y, z                                                      # n: dışa, y: ekran yukarı, z: yanal

def parcalar():
    import build123d as bd
    n, up, lat = eksenler()
    def pl(o): return bd.Plane(origin=tuple(map(float, o)), x_dir=tuple(map(float, lat)), z_dir=tuple(map(float, n)))
    out = []
    # muhafaza: arkası kapalı kabuk, ön yüzde ekran penceresi
    kd = KUTU; c0 = EKRAN_C - n * (kd["D"] - 3.0)                       # muhafaza arka yüzü
    dis = pl(c0) * bd.Box(kd["W"], kd["H"], kd["D"], align=(bd.Align.CENTER, bd.Align.CENTER, bd.Align.MIN))
    ic = pl(c0 + n * kd["et"]) * bd.Box(kd["W"] - 2 * kd["et"], kd["H"] - 2 * kd["et"], kd["D"], align=(bd.Align.CENTER, bd.Align.CENTER, bd.Align.MIN))
    kutu = (dis - ic).solid()
    on = pl(EKRAN_C + n * 1.0) * bd.Box(kd["W"], kd["H"], 2.0, align=(bd.Align.CENTER, bd.Align.CENTER, bd.Align.MAX))
    pen = pl(EKRAN_C + n * 2.0) * bd.Box(NX["aktif"][0] + 6, NX["aktif"][1] + 6, 6.0, align=(bd.Align.CENTER, bd.Align.CENTER, bd.Align.MAX))
    kutu = (kutu + on.solid() - pen.solid())
    # güneşlik
    gl = pl(EKRAN_C + up * (kd["H"] / 2) + n * 1.0) * bd.Box(kd["W"], 2.5, 28.0, align=(bd.Align.CENTER, bd.Align.MAX, bd.Align.MIN))
    kutu = kutu + gl.solid()
    # yan kanatlar (buton yuvaları)
    for s in (1, -1):
        k = pl(EKRAN_C + lat * s * (kd["W"] / 2 + 32) - n * 8) * bd.Box(64, 90, 26, align=(bd.Align.CENTER, bd.Align.CENTER, bd.Align.MAX))
        kutu = kutu + k.solid()
    kutu = kutu.solid() if hasattr(kutu, "solid") else kutu
    kutu.label = "gosterge_paneli_muhafaza"; kutu.color = "#1f2937"; out.append(kutu)
    # Nextion modülü (ekran camı yüzü EKRAN_C - 1 mm)
    nx = pl(EKRAN_C - n * 1.0) * bd.Box(NX["W"], NX["H"], NX["T"], align=(bd.Align.CENTER, bd.Align.CENTER, bd.Align.MAX))
    nx = nx.solid(); nx.label = "nextion_7in_ekran"; nx.color = "#0b1220"; out.append(nx)
    # butonlar
    for s, ad in ((1, "sol"), (-1, "sag")):
        for j, dy in enumerate((22.0, -22.0)):
            o = EKRAN_C + lat * s * (kd["W"] / 2 + 32) + up * dy - n * 8
            b = bd.Solid.make_cylinder(11.0, 12.0, bd.Plane(origin=tuple(map(float, o)), z_dir=tuple(map(float, n))))
            b.label = f"panel_butonu_{ad}_{j + 1}"; b.color = "#b91c1c" if (s == -1 and j == 1) else "#e5e7eb"; out.append(b)
    # kiriş + dikme kelepçeleri
    zk = DIKME_Z - DIKME_R - 6.0                                       # kiriş ucu kelepçe bileziğine dayanır
    kir = bd.Solid.make_cylinder(KIRIS_R, 2 * zk, bd.Plane(origin=(KIRIS_X, KIRIS_Y, -zk), z_dir=(0, 0, 1))) \
        - bd.Solid.make_cylinder(KIRIS_R - KIRIS_t, 2 * zk, bd.Plane(origin=(KIRIS_X, KIRIS_Y, -zk), z_dir=(0, 0, 1)))
    kir.label = "gosterge_kirisi_D20x1_5"; kir.color = "#94a3b8"; out.append(kir)
    for s, ad in ((1, "sol"), (-1, "sag")):
        z = s * DIKME_Z
        bil = bd.Solid.make_cylinder(DIKME_R + 6, 34, bd.Plane(origin=(KIRIS_X, KIRIS_Y - 17, z), z_dir=(0, 1, 0))) \
            - bd.Solid.make_cylinder(DIKME_R, 34, bd.Plane(origin=(KIRIS_X, KIRIS_Y - 17, z), z_dir=(0, 1, 0)))
        soket = bd.Solid.make_cylinder(KIRIS_R + 5, 22, bd.Plane(origin=(KIRIS_X, KIRIS_Y, z - s * (DIKME_R + 22)), z_dir=(0, 0, s))) \
            - bd.Solid.make_cylinder(KIRIS_R, 22, bd.Plane(origin=(KIRIS_X, KIRIS_Y, z - s * (DIKME_R + 22)), z_dir=(0, 0, s))) \
            - bd.Solid.make_cylinder(DIKME_R, 40, bd.Plane(origin=(KIRIS_X, KIRIS_Y - 20, z), z_dir=(0, 1, 0)))
        k = (bil + soket); k.label = f"gosterge_kelepcesi_{ad}"; k.color = "#64748b"; out.append(k)
    # muhafaza → kiriş braketi (3 mm, iki adet)
    alt = EKRAN_C - up * (KUTU["H"] / 2) - n * (KUTU["D"] / 2)
    for s in (1, -1):
        a = np.array([alt[0], alt[1] + 4, s * 60.0]); b = np.array([KIRIS_X, KIRIS_Y, s * 60.0])
        d = b - a; L = np.linalg.norm(d)
        br = bd.Plane(origin=tuple(map(float, (a + b) / 2)), x_dir=tuple(map(float, d / L)), z_dir=(0, 0, 1)) * bd.Box(L + 14, 24, 3)
        br = br.solid() - bd.Solid.make_cylinder(KIRIS_R, 10, bd.Plane(origin=(KIRIS_X, KIRIS_Y, s * 60 - 5), z_dir=(0, 0, 1))) - kutu - nx   # muhafazaya oturan profil
        br.label = f"gosterge_braketi_{'sol' if s > 0 else 'sag'}"; br.color = "#94a3b8"; out.append(br)
    return out

def gorus_kontrol(nu=41, nv=25):
    """Ekran aktif alanından göze ışınlar; simit (jant iç R142, göbek kolu ±12,5 mm, çabuk sökme göbeği R34) engelini say."""
    n, up, lat = eksenler()
    S = np.r_[ID.SIMIT, 0.0]; U = np.r_[ID.U_KOL, 0.0]; R_ic, R_dis = ID.SIMIT_R - 18, ID.SIMIT_R
    yatay = np.array([0, 0, 1.0])
    gor = 0; top = 0
    for a in np.linspace(-NX["aktif"][0] / 2, NX["aktif"][0] / 2, nu):
        for b in np.linspace(-NX["aktif"][1] / 2, NX["aktif"][1] / 2, nv):
            p = EKRAN_C + lat * a + up * b; d = GOZ - p
            t = ((S - p) @ U) / (d @ U); q = p + t * d - S                    # simit düzlemindeki kesişim
            r = np.linalg.norm(q); kol = abs(q @ np.cross(U, yatay) / np.linalg.norm(np.cross(U, yatay)))
            engel = (R_ic <= r <= R_dis) or (r < R_ic and kol < 12.5) or r < 34
            top += 1; gor += (not engel)
    return round(gor / top * 100, 1)

if __name__ == "__main__":
    n, up, lat = eksenler()
    print("ekran normali", n.round(3), "eğim (düşeyden, üst öne)", round(float(np.degrees(np.arcsin(n[1]))), 1), "°")
    print("görünen aktif alan %", gorus_kontrol())
    for yc in (560, 575, 593, 610, 625):
        EKRAN_C[1] = yc; print(" y_ekran", yc, "→ görünen %", gorus_kontrol())
