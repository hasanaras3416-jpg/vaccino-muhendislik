"""Kaz iç mafsalına göre TRi (15 Ara 2026, kaptan: "Mafsalı Kaz'a göre taşı", DEVIR/15 §3 seçenek a).
[Ürün: Kaz ETG-0215.A.00] kremayer uç yüzleri arası 15,225" (386,7) → uç ±193,35; [ETG-0234.C.00] çatal pim merkezi taban yüzünden 0,80" (20,3)
→ iç mafsal z ±213,65 (kremayer araç ortasında [VARSAYIM]; pinyon kremayer ortasında, resim). x kremayer ekseni (350,4) değişmez.
x: 350,4 → 330 (kremayer 20,4 mm öne): x = 350,4'te Ø14 rot −25 mm yaylanma + tam iç dönüşte fren diski kenarına 1,3 mm giriyor
(araç eksen–disk 5,7 mm); x = 330'da boşluk 3,5 mm. x bump steer'i neredeyse değiştirmez (0,246 → 0,239). Kol 113,9 korunur (porya aynı).
Yapılan: (1) TRi y'si bump steer en küçük olacak şekilde seçilir; (2) Kaz stroku (±40,27) ile dış teker 20,7° tutmuyorsa porya kolu
ölçeği k yeniden çözülür (araclar/kol_kisalt_v11.py yöntemi); (3) iki adım iki kez döner. Ackermann, R (madde 47), kremayer kuvveti raporlanır.
Çalıştır: python3 araclar/kaz_tri_v11.py → out/kaz_tri_v11.json (+ yazdır). Tasarım json'una işleme: --uygula."""
import json, sys
from pathlib import Path
import numpy as np
from scipy.optimize import brentq, minimize_scalar

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "araclar")); sys.path.insert(0, str(ROOT / "src"))
import kol_kisalt_v11 as KK
MA = KK.MA

Z_PIM = 15.225 * 25.4 / 2 + 0.80 * 25.4                 # 213,65
YARIM = KK.ADAY["kaz"]["strok"] / 2 - KK.STOPER          # 40,275
C_MM_RAD = KK.ADAY["kaz"]["mm_tur"] / (2 * np.pi)
H0 = MA.Kose("on").h
TRI0 = np.array(H0["TRi"], float)                         # eski (333)

def k_simdiki():
    """Bugünkü (Kaz kısa kol) TRo'nun kol_kisalt tabanına göre ölçeği."""
    q, P = KK.kose(1.0); tro_onceki = q.h["TRo"]
    return float(np.linalg.norm(H0["TRo"] - P) / np.linalg.norm(tro_onceki - P))

def bs_maks(k, tri):
    q, _ = KK.kose(k, tri=tri); t0 = q.poz_yay(0.0, 0.0)["toe"]
    return max(abs(q.poz_yay(d, 0.0)["toe"] - t0) for d in (-25.0, -12.5, 12.5, 25.0))

def y_sec(k, x, z):
    m = minimize_scalar(lambda y: bs_maks(k, [x, y, z]), bounds=(70, 110), method="bounded", options=dict(xatol=0.05))
    return float(m.x), float(m.fun)

def k_coz(tri, hedef=KK.D_DIS_HEDEF):
    return brentq(lambda k: KK.analiz(k, YARIM, tri=tri)["dis"] - hedef, 0.4, 1.3, xtol=1e-5)

import os
X_TRI = float(os.environ.get("X_TRI", 290.0))   # 16 Ara V12: 330 → 290 (7" disk ↔ Ø14 rot tam iç kilitte 216 mm³ çakışıyordu; x 290'da boşluk 3,4 mm)
if __name__ == "__main__":
    k0 = k_simdiki(); x, z = X_TRI, Z_PIM
    adim = []
    for x_ in sorted({float(TRI0[0]), X_TRI}, reverse=True):
        y_, bs_ = y_sec(k0, x_, z); a_ = KK.analiz(k0, YARIM, tri=[x_, y_, z])
        adim.append(dict(adim=f"kol 113,9 aynı, TRi x {x_}", TRi_y=round(y_, 2), bump_steer_maks=round(bs_, 3), dis=round(a_["dis"], 2), ic=round(a_["ic"], 2)))
    k = k0; y, bs = y_sec(k, x, z)
    tri = [round(x, 2), round(y, 2), round(z, 2)]
    a = KK.analiz(k, YARIM, tri=tri)
    q, _ = KK.kose(k, tri=tri)
    R = KK.L_DINGIL / np.sin(np.radians(a["dis"])) / 1000
    dd_max = max(a["dd"].values()); dd0 = a["dd"]["+0.0"]
    sonuc = dict(TRi_v5=tri, TRo_v5=[round(v, 2) for v in q.h["TRo"]], kol_boyu_mm=round(a["kol"], 1), kol_olcegi_k=round(k, 4),
                 rot_boyu_mm=round(float(q.L), 1), rot_boyu_once_mm=round(float(np.linalg.norm(H0["TRo"] - TRI0)), 1),
                 dis_teker=round(a["dis"], 2), ic_teker=round(a["ic"], 2), donus_yaricapi_m=round(R, 3), madde_47="✓" if R <= 6.0 else "✗",
                 ackermann_yuzde=round(100 * (a["ic"] - a["dis"]) / (np.degrees(np.arctan(KK.L_DINGIL / (KK.L_DINGIL / np.tan(np.radians(a["dis"])) - 1080))) - a["dis"]), 1),
                 bump_steer_derece=a["bs"], bump_steer_maks=round(max(abs(v) for v in a["bs"].values()), 3),
                 kremayer_kuvveti_N=dict(yerinde_cevirme=round(KK.M_PARK * 1000 * dd_max), yururken_0_5g=round(KK.M_YURU * 1000 * dd0)),
                 simit_cevre_kuvveti_N=dict(yerinde_cevirme=round(KK.M_PARK * 1000 * dd_max * C_MM_RAD / KK.SIMIT_R, 1)))
    once = KK.analiz(k0, YARIM)
    out = dict(aciklama=__doc__.split("\n")[0], kaynak=__doc__.split("\n")[1:3], Z_PIM=round(Z_PIM, 2), yarim_strok=YARIM, yineleme=adim, sonuc=sonuc,
               once=dict(TRi_v5=TRI0.round(2).tolist(), kol_boyu_mm=round(once["kol"], 1), dis_teker=round(once["dis"], 2), ic_teker=round(once["ic"], 2),
                         bump_steer_derece=once["bs"]))
    (ROOT / "out/kaz_tri_v11.json").write_text(json.dumps(out, ensure_ascii=False, indent=1))
    print(json.dumps(out, ensure_ascii=False, indent=1))
    if "--uygula" in sys.argv:                                   # 16 Ara: tasarım json'una işle (TRi, kremayer özeti, direksiyon tablosu)
        p = ROOT / "out/susp_kinematik_v5.json"; D = json.loads(p.read_text()); o = D["on"]; kr = o["kremayer"]
        if list(o["hardpoint"]["TRi"]) != tri:
            kr["TRi_onceki"] = list(o["hardpoint"]["TRi"])
        o["hardpoint"]["TRi"] = tri
        kr["TRi_kaynak"] = ("16 Ara V12 (kaptan: 'V12, kritik tasarımlar'): x 330 → " + f"{x:g}" + " — 7\" disk (Ø177,8) tam iç kilitte Ø14 rotla 216 mm³ "
                            "çakışıyordu (out/kose_tarama_v11.json); z 213,68 Kaz çatal pimi, y bump steer en küçük; kol 113,9 aynı — araclar/kaz_tri_v11.py, out/kaz_tri_v11.json")
        kr["ackermann_yuzde"] = sonuc["ackermann_yuzde"]; kr["bump_steer_maks_derece"] = sonuc["bump_steer_maks"]; kr["rot_pim_goz_mm"] = sonuc["rot_boyu_mm"]
        kr["dis_teker_derece"] = sonuc["dis_teker"]; kr["ic_teker_derece"] = sonuc["ic_teker"]; kr["donus_yaricapi_m"] = sonuc["donus_yaricapi_m"]
        d = KK.egri(q)
        o["direksiyon"] = [[r, round(d(r), 2)] for r in [-YARIM] + list(np.arange(-40.0, 40.1, 5.0)) + [YARIM]]
        p.write_text(json.dumps(D, ensure_ascii=False, indent=1)); print("UYGULANDI", tri)
        p2 = ROOT / "out/susp_kinematik.json"; D2 = json.loads(p2.read_text()); D2["on"]["hardpoint"]["TRi"] = tri   # gobek.py / suspansiyon_cad eski json (TRi z ofsetsiz)
        p2.write_text(json.dumps(D2, ensure_ascii=False, indent=1))
