"""Porya direksiyon kolu kısaltma (13 Ara 2026, kaptan kararı: hazır kremayer + kısa kol, DEVIR/15 §3 ikinci yol).

İki aday için ayrı ayrı [Hesap]: Kaz Technologies (toplam strok 82,6 mm, 4,71"/tur) ve Pegasus (≈3" = 76,2 mm, 9 diş 2,54"/tur).
Seçim kaptanda; bu betik yalnız karşılaştırır.

Yöntem
- Kinematik: araclar/mafsal_aci.py Kose (kingpin LBJ–UBJ, salıncaklar pivot eksenleri etrafında, rot boyu sabit).
- Kol kısaltma: rot gözü TRo, kingpin ekseninin aynı yükseklikteki noktası P'ye doğru kol vektörü boyunca çekilir:
  TRo' = P + k (TRo − P). Kol açısı (Ackermann kaynağı) korunur, kremayer konumu (TRi) değişmez.
- Hedef: kullanılabilir yarım stroklarda dış teker 20,7° (bugünkü tasarım, R = 5,65 m). Kural sınırı: madde 47, dış teker
  R ≤ 6 m → dingil 2000 mm ile dış teker ≥ 19,47° (R = L / sin δ_dış; düşük hızda kayma yok [VARSAYIM, 02 ile aynı yöntem]).
- Kullanılabilir strok = katalog strok − 2 mm (her uçta 1 mm stoper payı) [VARSAYIM].
- Bump steer: ±25 mm yaylanmada toe değişimi (kremayer ortada). Kremayer yüksekliği (TRi y) aynı; gerekirse ayar önerisi verilir.
- Kremayer kuvveti: sanal iş, F_rot = M_kp · dδ/dx_kremayer. Simit torku T = ΣF · c (c = kremayer mm / pinyon rad).
  Simit çevre kuvveti = T / 160 mm (Ø320 simit, 02).
  M_kp iki durum [VARSAYIM]:
    (a) yerinde çevirme (dry park, en ağır): M = μ/3 · Fz^1,5 / √p, μ = 1,0, p = 5 bar;
    (b) yürürken 0,5 g yanal: M = Fy · (mekanik iz 17,2 + pnömatik iz 10 mm).
  Fz: ön aks 102,1 kg / 2 (sandviç, sürücülü, out/kutle_v11.json).
13 Ara (kaptan seçimi Kaz): v5 json'da TRo artık Kaz kolu; "bugünkü kol" tabanı json'daki kremayer.TRo_onceki'den okunur.
Çalıştır: python3 araclar/kol_kisalt_v11.py → out/kol_kisalt_v11.json + out/kol_yama_{kaz,pegasus}.json (VACCINO_HP_YAMA için)"""
import json, sys
from pathlib import Path
import numpy as np
from scipy.optimize import brentq, minimize_scalar

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "araclar")); sys.path.insert(0, str(ROOT / "src"))
import mafsal_aci as MA

L_DINGIL = 2000.0
D_DIS_HEDEF = 20.7                                   # bugünkü tasarım (R 5,65 m)
D_DIS_KURAL = float(np.degrees(np.arcsin(L_DINGIL / 6000.0)))   # 19,47°
STOPER = 1.0                                         # mm, her uç [VARSAYIM]
ADAY = {
    "kaz": dict(ad="Kaz Technologies FSAE rack", strok=82.55, mm_tur=4.71 * 25.4, kaynak="kaztechnologies.com/steering-rack"),
    "pegasus": dict(ad="Pegasus kart/formula rack, 9 diş pinyon", strok=76.2, mm_tur=2.54 * 25.4, kaynak="pegasusautoracing.com RecID=3091"),
}
KUTLE = json.loads((ROOT / "out/kutle_v11.json").read_text())["senaryolar"][0]
FZ = KUTLE["on_aks_kg"] / 2 * 9.81
MU, P_LASTIK = 1.0, 5e5
M_PARK = MU / 3 * FZ ** 1.5 / np.sqrt(P_LASTIK)                       # N·m
M_YURU = 0.5 * FZ * (17.2 + 10.0) / 1000                              # N·m
SIMIT_R = 160.0

def kose(k=1.0, tri=None):
    """k: kol ölçeği (1 = bugünkü). Döner: Kose nesnesi (TRo yamalı)."""
    q = MA.Kose("on"); h = q.h
    tro = np.array(MA.D["on"].get("kremayer", {}).get("TRo_onceki", h["TRo"]), float); t = (tro[1] - h["LBJ"][1]) / (h["UBJ"][1] - h["LBJ"][1]); P = h["LBJ"] + t * (h["UBJ"] - h["LBJ"])
    h["TRo"] = P + k * (tro - P)
    if tri is not None: h["TRi"] = np.array(tri, float)
    q.re = h["TRo"].copy(); q.L = np.linalg.norm(q.re - h["TRi"])
    return q, P

def egri(q):
    t0 = q.poz(0.0, 0.0)["toe"]
    return lambda r: q.poz(0.0, r)["toe"] - t0          # sol teker: + kremayer → iç (pozitif) açı

def analiz(k, yarim, tri=None):
    q, P = kose(k, tri); d = egri(q)
    dis, ic = -d(-yarim), d(yarim)
    bs = {f"{dy:+.1f}": round(q.poz_yay(dy, 0.0)["toe"] - q.poz_yay(0.0, 0.0)["toe"], 3) for dy in (-25.0, -12.5, 12.5, 25.0)}
    def egim(r, e=0.05): return np.radians(d(r + e) - d(r - e)) / (2 * e)   # rad / mm
    # iki teker: sol teker kremayer r'de, sağ teker aynası −r'de → toplam kremayer kuvveti = M (|δ'sol| + |δ'sağ|)
    kaz = {f"{r:+.1f}": round((egim(r) + egim(-r)), 6) for r in (0.0, yarim * 0.5, yarim)}
    return dict(q=q, P=P, dis=dis, ic=ic, bs=bs, dd=kaz, kol=float(np.linalg.norm(q.h["TRo"] - P)))

def coz(yarim, hedef):
    return brentq(lambda k: analiz(k, yarim)["dis"] - hedef, 0.4, 1.2, xtol=1e-4)

def rapor(k, yarim, c_mm_rad, etiket):
    a = analiz(k, yarim); q = a["q"]
    R = L_DINGIL / np.sin(np.radians(a["dis"])) / 1000
    dd_max = max(a["dd"].values()); dd0 = a["dd"]["+0.0"]
    F_park = M_PARK * 1000 * dd_max                       # N, iki teker toplam kremayer kuvveti (en kötü konumda)
    F_yuru = M_YURU * 1000 * dd0
    T_park, T_yuru = F_park * c_mm_rad / 1000, F_yuru * c_mm_rad / 1000
    return dict(etiket=etiket, kol_olcegi_k=round(k, 4), kol_boyu_mm=round(a["kol"], 1),
                TRo=[round(v, 2) for v in q.h["TRo"]], TRi=[round(v, 2) for v in q.h["TRi"]], rot_boyu_mm=round(q.L, 1),
                yarim_strok_mm=round(yarim, 2), dis_teker_derece=round(a["dis"], 2), ic_teker_derece=round(a["ic"], 2),
                donus_yaricapi_m=round(R, 3), madde_47="✓" if R <= 6.0 else "✗",
                ackermann_yuzde=round(100 * (a["ic"] - a["dis"]) / (np.degrees(np.arctan(L_DINGIL / (L_DINGIL / np.tan(np.radians(a["dis"])) - 1080))) - a["dis"]), 1),
                bump_steer_derece=a["bs"], bump_steer_maks=round(max(abs(v) for v in a["bs"].values()), 3),
                dteker_dkremayer_rad_mm=a["dd"],
                kremayer_kuvveti_N=dict(yerinde_cevirme=round(F_park, 0), yururken_0_5g=round(F_yuru, 0)),
                simit_torku_Nm=dict(yerinde_cevirme=round(T_park, 2), yururken_0_5g=round(T_yuru, 2)),
                simit_cevre_kuvveti_N=dict(yerinde_cevirme=round(T_park * 1000 / SIMIT_R, 1), yururken_0_5g=round(T_yuru * 1000 / SIMIT_R, 1)))

if __name__ == "__main__":
    out = dict(aciklama=__doc__.split("\n\n")[0], yontem=__doc__.split("Yöntem\n")[1].split("Çalıştır")[0].strip(),
               girdi=dict(Fz_N=round(FZ, 1), M_kingpin_yerinde_Nm=round(M_PARK, 2), M_kingpin_yururken_Nm=round(M_YURU, 2),
                          dis_teker_hedef=D_DIS_HEDEF, dis_teker_kural_siniri=round(D_DIS_KURAL, 2), stoper_mm=STOPER), adaylar={})
    # bugünkü kol: ±48 mm ile (02, DEVIR/01) — karşılaştırma tabanı
    y0 = brentq(lambda r: -egri(kose(1.0)[0])(-r) - D_DIS_HEDEF, 20, 80)
    out["bugunku_kol"] = dict(gerekli_yarim_strok_mm=round(y0, 2), gerekli_toplam_strok_mm=round(2 * y0, 1),
                              not_="DEVIR/15'teki ≥103 mm, iki yönü de iç teker açısıyla (23,6°) taramaktan geliyordu (mafsal_aci tarama aralığı); "
                                   "gerçek ihtiyaç dış teker 20,7° için ±%.1f mm." % y0)
    for key, A in ADAY.items():
        yarim = A["strok"] / 2 - STOPER; c = A["mm_tur"] / (2 * np.pi)
        k = coz(yarim, D_DIS_HEDEF); k_sinir = coz(yarim, D_DIS_KURAL)
        taban = rapor(1.0, yarim, c, "bugünkü kol, bu kremayerle")
        tas = rapor(k, yarim, c, "kısa kol (R 5,65 m)")
        sinir = rapor(k_sinir, yarim, c, "en uzun izinli kol (R = 6,00 m, pay yok)")
        # bump steer için kremayer yüksekliği ayarı (TRi y) — gerekirse
        def bs_y(dy_):
            q, _ = kose(k, tri=kose(1.0)[0].h["TRi"] + [0, dy_, 0])
            t0 = q.poz_yay(0.0, 0.0)["toe"]; return max(abs(q.poz_yay(d, 0.0)["toe"] - t0) for d in (-25.0, -12.5, 12.5, 25.0))
        m = minimize_scalar(bs_y, bounds=(-15, 15), method="bounded", options=dict(xatol=0.05))
        tri_ayar = (kose(1.0)[0].h["TRi"] + [0, m.x, 0]).tolist()
        q2, _ = kose(k, tri=tri_ayar); yy = analiz(k, yarim, tri=tri_ayar)
        out["adaylar"][key] = dict(urun=A["ad"], kaynak=A["kaynak"], katalog_strok_mm=A["strok"], pinyon_mm_tur=round(A["mm_tur"], 1),
                                   c_mm_rad=round(c, 2), simit_kilitten_kilide_derece=round(2 * yarim / A["mm_tur"] * 360, 0),
                                   direksiyon_orani_ortada=round(1 / (np.degrees(tas["dteker_dkremayer_rad_mm"]["+0.0"] / 2) * c * np.pi / 180) , 1),
                                   bugunku_kol=taban, kisa_kol=tas, kural_siniri_kol=sinir,
                                   kremayer_yukseklik_ayari=dict(TRi_dy_mm=round(float(m.x), 2), bump_steer_maks=round(float(m.fun), 3),
                                                                 dis_teker_derece=round(yy["dis"], 2), ic_teker_derece=round(yy["ic"], 2)))
        Path(ROOT / f"out/kol_yama_{key}.json").write_text(json.dumps(dict(
            ad=f"kısa kol, {A['ad']}", on=dict(TRo=tas["TRo"]),
            donus_ic=round(max(tas["ic_teker_derece"], D_DIS_HEDEF), 2), donus_dis=tas["dis_teker_derece"], kremayer_yarim=round(yarim, 2)), ensure_ascii=False, indent=1))
    Path(ROOT / "out/kol_kisalt_v11.json").write_text(json.dumps(out, ensure_ascii=False, indent=1))
    print(json.dumps(out, ensure_ascii=False, indent=1))
