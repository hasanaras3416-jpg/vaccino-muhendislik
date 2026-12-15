"""Vaccino mafsal açısı kontrolü (v11, 12 Ara 2026) — zincirin kalıcı adımı.

Neden: v10'daki "direksiyon aralığında çakışma yok" kontrolü mafsalların İÇİNİ ölçmüyordu; ön rotillerde tam dönüşte
23,5° eğim gerekirken GE 10 E 12° veriyordu (08 madde 5). Bu betik her küresel yatak ve rot başı için, yaylanma ±25 mm ×
direksiyon tam sol…tam sağ ızgarasında, yatağın dış bileziği ile cıvatası arasındaki eğimi (iki eksen arası açı) hesaplar.

Yöntem [Hesap]: src/suspansiyon.py Kose kinematiği (salıncaklar pivot eksenleri etrafında, porya LBJ–UBJ–rot kısıtıyla).
Rot noktası CAD'deki gerçek göz merkezi: TRo − 13 mm y (rot başı gözü porya kolunun altında).
- Küresel yatak: dış bilezik A gövdesinde (eksen a), cıvata B gövdesinde (eksen b) → eğim = açı(R_A a, R_B b), kendi ekseni
  etrafındaki dönüş serbesttir.
- İki uçlu bağlantı (coilover, rot): göz eksenleri çubuğa diktir; çubuk kendi ekseni etrafında serbest döner (ψ) →
  iki uçtaki eğimlerin büyüğü ψ üzerinde en küçüklenir (gerçek çubuk bu konuma oturur).
- Ön iç rot mafsalı (kremayer ucu) eksenel bilyeli mafsal [VARSAYIM ürün]: rot ekseninin kremayer ekseninden sapması verilir.
Sınırlar: GE 10 E 12° [Ürün: RS 213-1905], SIKAC 10 M 13° [VARSAYIM: SKF aynı boy kardeş ürünler SALKAC/SAKAC 10 M 13°;
SKF veri sayfasıyla doğrulanmalı]. Coilover gözü: ürün seçilmedi → gereken açı ürün şartı olarak yazılır.
Sağ köşe sol köşenin aynası; kremayer simetrik olduğundan sol köşenin ±strok taraması sağ köşeyi de kapsar (13 Ara: Kaz ±40,27 mm).

Çalıştır: python3 araclar/mafsal_aci.py [out/mafsal_aci_v11.json]   (çıkış kodu 1 = sınır aşıldı)"""
import json, sys
from pathlib import Path
import numpy as np
from scipy.optimize import brentq

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "src"))
from suspansiyon import rot, rot_mat, align, kok

D = json.loads((ROOT / "out/susp_kinematik_v5.json").read_text())
import hp_yama; hp_yama.uygula(D)                                 # 13 Ara: analiz varyantı (VACCINO_HP_YAMA)
X, Y, Z = np.eye(3)
SINIR = {"GE 10 E": 12.0, "SIKAC 10 M": 13.0}
DONUS_IC, DONUS_DIS = 22.6, 20.7          # 13 Ara, Kaz kremayeri + kısa kol: tam dönüş iç/dış [Hesap, DEVIR/16] (önce 23,6 / 20,7)
KREMAYER_YARIM = 40.27                     # Kaz 82,55 mm strok, her uçta 1 mm stoper payı [VARSAYIM] → tarama ±40,27 mm
_Y = hp_yama.yama() or {}; DONUS_IC, DONUS_DIS = _Y.get("donus_ic", DONUS_IC), _Y.get("donus_dis", DONUS_DIS)
KREMAYER_YARIM = _Y.get("kremayer_yarim", KREMAYER_YARIM)
YAY = np.arange(-25.0, 25.01, 2.5)
BS_HEDEF = 0.15                            # ±25 mm yaylanmada toe değişimi hedefi [VARSAYIM tasarım hedefi; v5 tasarım ≈0]
GOZ_DY = 0.0                               # B1 (12 Ara, kaptan onayı): rot başı gözü TRo'da (çift kesme); önceden TRo − 13 y
GOZ_DY_ESKI = 13.0

def aci(a, b):
    """İki eksen (doğru) arası açı, derece."""
    c = abs(float(np.dot(a, b)) / np.linalg.norm(a) / np.linalg.norm(b))
    return float(np.degrees(np.arccos(min(1.0, c))))

def birim(v): return v / np.linalg.norm(v)
def dik_en_yakin(b, u):
    """u'ya dik düzlemde b'ye en yakın birim eksen."""
    return birim(b - u * np.dot(b, u))

class Kose:
    def __init__(self, ad, rot_goz=True):
        self.ad = ad
        self.h = {k: np.array(v, float) for k, v in D[ad]["hardpoint"].items()}
        h = self.h
        self.re = h["TRo"] - [0, (GOZ_DY if rot_goz is True else float(rot_goz or 0.0)), 0]
        self.d_kp = np.linalg.norm(h["UBJ"] - h["LBJ"]); self.L = np.linalg.norm(self.re - h["TRi"])
        self.K = birim(h["UBJ"] - h["LBJ"])

    def poz(self, alfa, rack):
        h = self.h
        LBJ = rot(h["LBJ"], h["LF"], h["LR"], alfa)
        beta = kok(lambda b: np.linalg.norm(rot(h["UBJ"], h["UF"], h["UR"], b) - LBJ) - self.d_kp, 0.6)
        UBJ = rot(h["UBJ"], h["UF"], h["UR"], beta)
        R1 = align(h["UBJ"] - h["LBJ"], UBJ - LBJ); TRi = h["TRi"] + [0, 0, rack]
        def gov(g):
            R = rot_mat(UBJ - LBJ, g) @ R1
            return R, (lambda p: LBJ + R @ (p - h["LBJ"]))
        g = kok(lambda g: np.linalg.norm(gov(g)[1](self.re) - TRi) - self.L, 0.9)
        R, T = gov(g); ax = R @ Z
        return dict(alfa=alfa, beta=beta, R=R, T=T, TRi=TRi, re=T(self.re), WC=T(h["WC"]),
                    Ra=rot_mat(h["LR"] - h["LF"], alfa), Rb=rot_mat(h["UR"] - h["UF"], beta),
                    SH_L=rot(h["SH_L"], h["LF"], h["LR"], alfa), toe=float(np.degrees(np.arctan2(ax[0], ax[2]))))

    def poz_yay(self, dy, rack):
        y0 = self.h["WC"][1]
        a = brentq(lambda a: self.poz(a, rack)["WC"][1] - (y0 + dy), -0.25, 0.25)
        return self.poz(a, rack)

def iki_uclu(u0, u, e1_0, e2_0, b1, b2):
    """İki uçlu çubuk: statikte göz eksenleri e1_0, e2_0 (u0'a dik). Konumda çubuk ekseni u, cıvatalar b1, b2.
    Çubuk ψ ile kendi ekseni etrafında serbest → max(eğim1, eğim2)'yi en küçükleyen ψ. Döner (eğim1, eğim2, ψ°)."""
    A = align(u0, u); en = None
    for psi in np.radians(np.arange(-40, 40.01, 0.25)):
        M = rot_mat(u, psi) @ A
        t = (aci(M @ e1_0, b1), aci(M @ e2_0, b2))
        if en is None or max(t) < max(en[:2]): en = (*t, float(np.degrees(psi)))
    return en

def tara(ad):
    k = Kose(ad); h = k.h
    if ad == "on":                                  # kremayer: gerçek strok aralığı
        f = lambda r, hedef: k.poz(0.0, r)["toe"] - hedef
        r0 = k.poz(0.0, 0.0)["toe"]
        RACK = np.linspace(-KREMAYER_YARIM, KREMAYER_YARIM, 25)   # 13 Ara: kremayerin gerçek stroku (sağ köşe aynası aynı aralık)
    else:
        RACK = np.array([0.0])
    s0 = k.poz_yay(0.0, 0.0)
    u0_co = birim(h["SH_U"] - s0["SH_L"]); u0_r = birim(s0["re"] - h["TRi"])
    # statik göz eksenleri (göz çubuğa dik, cıvataya en yakın)
    e_co = dik_en_yakin(X, u0_co); e_co_alt = e_co                    # coilover gözleri paralel
    b_co_dik = e_co                                                   # alternatif: cıvatalar statik coilover eksenine dik
    e_r_dis = dik_en_yakin(Y, u0_r); e_r_ic = dik_en_yakin(X, u0_r)
    J = {}
    def yaz(ad_, deger, yay, rack, toe):
        if ad_ not in J or deger > J[ad_]["maks_derece"]:
            J[ad_] = dict(maks_derece=round(deger, 2), yaylanma_mm=float(yay), kremayer_mm=round(float(rack), 1), dönüş_derece=round(toe, 1))
    toe0 = s0["toe"]
    for dy in YAY:
        for r in RACK:
            p = k.poz_yay(dy, r); R, Ra, Rb = p["R"], p["Ra"], p["Rb"]; toe = p["toe"] - toe0
            yaz("ic_pivot_alt (GE 10 E, cıvata x)", aci(Ra @ X, X), dy, r, toe)
            yaz("ic_pivot_ust (GE 10 E, cıvata x)", aci(Rb @ X, X), dy, r, toe)
            if ad == "on":
                yaz("dis_rotil_alt v11 (GE 10 E, cıvata kingpin)", aci(Ra @ k.K, R @ k.K), dy, r, toe)
                yaz("dis_rotil_ust v11 (GE 10 E, cıvata kingpin)", aci(Rb @ k.K, R @ k.K), dy, r, toe)
                yaz("[v10 karşılaştırma] dis_rotil_alt (cıvata x)", aci(R @ X, Ra @ X), dy, r, toe)
                yaz("[v10 karşılaştırma] dis_rotil_ust (cıvata x)", aci(R @ X, Rb @ X), dy, r, toe)
            else:
                yaz("dis_rotil_alt (GE 10 E, cıvata x)", aci(R @ X, Ra @ X), dy, r, toe)
                yaz("dis_rotil_ust (GE 10 E, cıvata x)", aci(R @ X, Rb @ X), dy, r, toe)
            u = birim(h["SH_U"] - p["SH_L"])
            t1, t2, _ = iki_uclu(u0_co, u, e_co, e_co_alt, X, Ra @ X)
            yaz("[eski] coilover_ust_goz (cıvata x)", t1, dy, r, toe); yaz("[eski] coilover_alt_goz (cıvata x)", t2, dy, r, toe)
            t1, t2, _ = iki_uclu(u0_co, u, e_co, e_co_alt, b_co_dik, Ra @ b_co_dik)
            yaz("coilover_ust_goz (cıvata coilover'a dik, B2)", t1, dy, r, toe)
            yaz("coilover_alt_goz (cıvata coilover'a dik, B2)", t2, dy, r, toe)
            d = birim(p["re"] - p["TRi"])
            if ad == "on":
                yaz("rot_dis (SIKAC 10 M, cıvata porya y)", aci(R @ Y, dik_en_yakin(R @ Y, d)), dy, r, toe)
                yaz("rot_ic (kremayer eksenel mafsal, sapma)", aci(d, Z), dy, r, toe)
            else:
                t1, t2, _ = iki_uclu(u0_r, d, e_r_dis, e_r_ic, R @ Y, X)
                yaz("toe_kolu_dis (SIKAC 10 M, cıvata porya y)", t1, dy, r, toe)
                yaz("toe_kolu_ic (SIKAC 10 M, cıvata x)", t2, dy, r, toe)
    # bump steer: CAD rot gözü (B1 sonrası TRo) ve eski göz (TRo − 13 y) karşılaştırması
    bs = {}
    for etiket_, goz in (("goz (CAD)", True), ("[eski] goz_TRo-13y", GOZ_DY_ESKI)):
        kk = Kose(ad, goz); t0 = kk.poz_yay(0.0, 0.0)["toe"]
        bs[etiket_] = {f"{dy:+.0f}": round(kk.poz_yay(dy, 0.0)["toe"] - t0, 3) for dy in (-25, -12.5, 12.5, 25)}
    return J, bs, (float(RACK.min()), float(RACK.max()))

def sinif(ad_):
    if ad_.startswith(("[v10", "[eski]")): return None, "karşılaştırma (eski, kullanılmıyor)"
    if "GE 10 E" in ad_: return SINIR["GE 10 E"], "GE 10 E 12° [Ürün]"
    if "SIKAC" in ad_: return SINIR["SIKAC 10 M"], "SIKAC 10 M 13° [VARSAYIM, doğrulanacak]"
    if "coilover" in ad_: return None, "ürün şartı (coilover seçilmedi)"
    return None, "ürün şartı (kremayer seçilmedi)"

if __name__ == "__main__":
    cikis = Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / "out/mafsal_aci_v11.json"
    sonuc = dict(aciklama=__doc__.split("\n\n")[0], yaylanma_mm=[-25, 25], adim_mm=2.5, kose={})
    hata = False
    for ad in ("on", "arka"):
        J, bs, rr = tara(ad)
        satir = {}
        for n, v in J.items():
            lim, kaynak = sinif(n)
            v["sinir_derece"], v["sinir_kaynak"] = lim, kaynak
            v["sonuc"] = "—" if kaynak.startswith("karş") else ("ÜRÜN ŞARTI ≥ %.1f°" % v["maks_derece"] if lim is None else ("✓" if v["maks_derece"] <= lim else "✗ AŞIYOR"))
            if lim is not None and v["maks_derece"] > lim: hata = True
            satir[n] = v
        bmax = max(abs(v) for v in bs["goz (CAD)"].values())
        bs_s = "✓" if bmax <= BS_HEDEF else ("kabul (15 Ara kaptan kararı: Kaz iç mafsalı, hedef 0,15 aşılıyor, ≤0,25)" if ad == "on" and bmax <= 0.25 else "✗ hedef aşıldı (kaptan kararı gerekir)")
        sonuc["kose"][ad] = dict(kremayer_tarama_mm=[round(rr[0], 1), round(rr[1], 1)], mafsallar=satir, bump_steer_derece=bs,
                                 bump_steer_hedef_derece=BS_HEDEF, bump_steer_sonuc=bs_s)
        print(f"== {ad} (kremayer {rr[0]:.1f}…{rr[1]:.1f} mm)")
        for n, v in satir.items():
            print(f"  {n:52s} {v['maks_derece']:6.2f}°  {v['sonuc']:22s} (yay {v['yaylanma_mm']:+.1f}, dönüş {v['dönüş_derece']:+.1f}°)")
        print("  bump steer:", bs, "→", bs_s)
    sonuc["gecti"] = not hata
    cikis.write_text(json.dumps(sonuc, ensure_ascii=False, indent=1))
    print("yazıldı:", cikis, "| sınır aşan:", hata)
    sys.exit(1 if hata else 0)
