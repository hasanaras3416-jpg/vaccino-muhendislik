"""A1 (12 Ara 2026, kaptan onayı): madde 46h bagajı.
- B066 borusu (düğüm 33–35, x 2680, y 722, z ±225; arka üst çapraz, devrilme barı DEĞİL) cıvatalı flanşla sökülebilir:
  iki uçta şaseye kaynaklı 15 mm manşon + Ø64×6 sabit flanş (6061-T6), sökülür parça Ø30×2 boru + iki Ø64×6 flanş,
  her uçta 2×M8 10.9 (flanş merkezinden 24 mm, çapraz konum: düğümdeki diğer borulardan uzak).
  Sabit parçalar |z| ≥ 204'te, yani bagaj yolunun (z ±200) dışında.
- Bagaj kabı 1 mm 5754 Al: taban x 2265–2765 × z ±105 (y 318), dört duvar y 695'e kadar (sökülebilir borunun altı);
  ayaklar B074 (x 2300) ve B088 (x 2565) borularına. Hacim 500 (uzunluk, x) × 400 (yükseklik, y) × 200 (genişlik, z),
  madde 46h metnindeki sırayla; yukarı yol arka cam (bagaj paneli) açıklığından. Yer araclar/bagaj_46h_ara.py ile bulundu (boru takılıyken içeride yer yok, sökülünce var).
FEM: src/fem_46h.py (takılı / sökülü). Kütle [Hesap]: bkz. KUTLE."""
import numpy as np
import build123d as bd
import suspansiyon_cad as SC

X0, Y0, ZN = 2680.0, 722.0, 225.0
MANSON, FL_T, FL_R, DELIK_R = 15.0, 6.0, 32.0, 24.0
BAG = dict(x0=2265.0, x1=2765.0, y0=320.0, y1=720.0, z=100.0, t=1.0, duvar_ust=695.0)   # madde 46h: uzunluk 500 (x) × yükseklik 400 (y) × genişlik 200 (z)

def _cyl(a, b, r, ri=0.0): return SC.cyl(a, b, r, ri)

def _delikler(z0, z1):
    out = None
    for d in ((1, 1), (-1, -1)):
        c = np.array([X0 + d[0] * DELIK_R / np.sqrt(2), Y0 + d[1] * DELIK_R / np.sqrt(2), 0.0])
        h = _cyl(c + [0, 0, z0], c + [0, 0, z1], 4.25); out = h if out is None else out + h
    return out

def _dugum_borulari(n):
    """Düğüm n'ye bağlı (33–35 hariç) boruların dolu gövdeleri (out/v4_graph.json)."""
    import json
    from pathlib import Path
    G = json.loads((Path(__file__).resolve().parent.parent / "out/v4_graph.json").read_text()); X = np.array(G["nodes"], float)
    return [_cyl(X[a], X[b], 15.0) for a, b in G["members"] if n in (a, b) and {a, b} != {33, 35}]

def parcalar():
    out = []
    def ekle(s, ad, renk): s.label = ad; s.color = renk; out.append(s)
    z_ic = ZN - MANSON - 2 * FL_T                                       # 198: sökülür borunun ucu
    for sg, yan in ((1, "sol"), (-1, "sag")):
        za, zb, zc = sg * ZN, sg * (ZN - MANSON), sg * (ZN - MANSON - FL_T)
        sabit = _cyl([X0, Y0, za], [X0, Y0, zb], 15.0, 13.0) + _cyl([X0, Y0, zb], [X0, Y0, zc], FL_R)
        sabit = sabit - _delikler(min(zb, zc) - 1, max(zb, zc) + 1)
        for b_ in _dugum_borulari(33 if sg < 0 else 35): sabit = sabit - b_        # kaynaklı parça düğümdeki borulara göre kesilir
        ekle(sabit, f"sase_46h_manson_flans_{yan}", "#9aa1aa")
        for d in ((1, 1), (-1, -1)):
            c = np.array([X0 + d[0] * DELIK_R / np.sqrt(2), Y0 + d[1] * DELIK_R / np.sqrt(2), zc])
            ekle(SC.civata_takimi(c, [0, 0, -sg], FL_T, FL_T, d=8.0), f"civata_M8_46h_{yan}_{'a' if d[0] > 0 else 'b'}", "#52525b")
    sok = _cyl([X0, Y0, -z_ic], [X0, Y0, z_ic], 15.0, 13.0)
    for sg in (1, -1):
        z1, z2 = sg * z_ic, sg * (z_ic + FL_T)
        sok = sok + _cyl([X0, Y0, z1], [X0, Y0, z2], FL_R) - _delikler(min(z1, z2) - 1, max(z1, z2) + 1)
    ekle(sok, "sase_46h_sokulebilir_boru", "#c0c7d0")
    # bagaj kabı: taban + 4 duvar (1 mm)
    b = BAG; t = b["t"]; zt = b["z"] + 5.0; yt = b["y0"] - 2.0; yu = b["duvar_ust"]
    kab = bd.Box(b["x1"] - b["x0"], t, 2 * zt, align=(bd.Align.MIN, bd.Align.MIN, bd.Align.CENTER)).moved(bd.Location((b["x0"], yt, 0))).solid()
    for sz in (1, -1):
        kab += bd.Box(b["x1"] - b["x0"], yu - yt, t, align=(bd.Align.MIN, bd.Align.MIN, bd.Align.MIN if sz > 0 else bd.Align.MAX)).moved(bd.Location((b["x0"], yt, sz * (zt - t) if sz > 0 else -(zt - t)))).solid()
    for x_, al in ((b["x0"] - t, bd.Align.MIN), (b["x1"], bd.Align.MIN)):
        kab += bd.Box(t, yu - yt, 2 * zt, align=(al, bd.Align.MIN, bd.Align.CENTER)).moved(bd.Location((x_, yt, 0))).solid()
    ekle(kab, "bagaj_kabi_46h", "#cbd5e1")
    # ayaklar: 20×20×2 Al köşebent temsili (kare kesit), B074 (x 2300, üst y 315) ve B088 (x 2565, üst y 261) üstünden tabana
    for (x_, y_alt), zs in (((2300.0, 315.0), (70.0, -70.0)), ((2565.0, 261.0), (70.0, -70.0))):
        for z_ in zs:
            ayak = bd.Box(20, yt - y_alt, 20, align=(bd.Align.CENTER, bd.Align.MIN, bd.Align.CENTER)).moved(bd.Location((x_, y_alt, z_))).solid()
            ayak -= bd.Box(16, yt - y_alt + 2, 16, align=(bd.Align.CENTER, bd.Align.MIN, bd.Align.CENTER)).moved(bd.Location((x_ + 2, y_alt - 1, z_ + 2))).solid()
            ekle(ayak, f"bagaj_kabi_ayagi_{int(x_)}_{'sol' if z_ > 0 else 'sag'}", "#94a3b8")
    return out

KUTLE = "[Hesap] sökülebilir boru+flanşlar ≈0,27 kg (eski boru 0,21) · sabit manşon+flanş 2×0,06 · M8×4 0,07 · bagaj kabı 1 mm Al ≈1,7 kg (639 cm³) · ayaklar ≈0,2 kg"
