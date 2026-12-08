"""Bağlantı kulakları el hesabı (v10 üretim öncesi; Dış Göz 2 Ara madde 5 ve 7). → out/baglanti_hesap_v10.json
Kulak: 5 mm 6061-T6, kaynak ısı bölgesi akma 103 MPa [Kaynak: belgeler/Sase_Uretim_Malzeme_ve_Kaynak.md / RAPOR_sase_analiz.md],
kemer kulağı genişlik 30 / kenar 15 [VARSAYIM], salıncak kulağı genişlik 26 / kenar 13, çift plaka (src/suspansiyon_cad.py R_KULAK), delik Ø10,5, cıvata M10 8.8.
Yükler:
- Kemer (Madde 29d): her yönde ≥200 N [Beyan: şartname]. Ayrıca mühendislik kontrolü olarak 10 kN (motor sporları kemer yükü mertebesi) [VARSAYIM].
- Salıncak kulağı: 3 g düşey çukur + 0,8 g frenleme aynı anda, köşe yükü statik × kat; kol kuvveti = teker kuvveti × kaldıraç oranı
  (salıncak boyu / iç kulak aralığı) [VARSAYIM: oran 2,0, kötümser]. Statik köşe yükü: 202,8 kg × 9,81 / 4 ≈ 497 N [out/kutle_tablosu.json, v3.2].
Not: v10 kabuğu kütleyi artırır (kabuk 33–46 kg, tabloda 20); burada köşe yükü 1,15 ile büyütüldü."""
import json, math
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
SY_HAZ, T, W, D, E = 103.0, 5.0, 30.0, 10.5, 15.0          # MPa, mm
CIV_KESME = 0.6 * 800 * 58.0                                # M10 8.8, gerilme alanı 58 mm² → N (tek kesme)
def kulak(F, W=W, E=E, n=1):
    """n: yükü paylaşan kulak plakası sayısı (salıncak çatalı: 2 plaka, cıvata çift kesme)."""
    net = n * (W - D) * T * SY_HAZ                          # net kesit çekme
    yirt = n * 2 * (E - D / 2) * T * 0.6 * SY_HAZ            # yırtılma (iki kesme düzlemi)
    ezil = n * D * T * 1.5 * SY_HAZ                          # delik ezilmesi (yaklaşık)
    kapasite = min(net, yirt, ezil, n * CIV_KESME)
    return dict(yuk_N=round(F), net_kesit_N=round(net), yirtilma_N=round(yirt), ezilme_N=round(ezil), civata_N=round(CIV_KESME),
                kapasite_N=round(kapasite), SF=round(kapasite / F, 2))
kose = 202.8 * 9.81 / 4 * 1.15
F_teker = math.hypot(3.0 * kose, 0.8 * kose * 1.0)
R = dict(not_=__doc__.strip().splitlines()[0],
         kemer_kural_200N=kulak(200.0), kemer_10kN=kulak(10000.0),
         salincak_kulagi_3g_08g=kulak(F_teker * 2.0, W=26.0, E=13.0, n=2),   # suspansiyon_cad: R_KULAK 13 → genişlik 26, çift kulak
         varsayimlar="Kulak ölçüleri ve kaldıraç oranı varsayımdır; kaynak dikişi yorulması (6061 HAZ) bu hesapta yok — sürekli yük döngüsü için ayrıca değerlendirilmeli.")
for k in ("kemer_kural_200N", "kemer_10kN", "salincak_kulagi_3g_08g"): R[k]["gecti"] = R[k]["SF"] >= 2.0
(ROOT / "out/baglanti_hesap_v10.json").write_text(json.dumps(R, ensure_ascii=False, indent=1))
print(json.dumps({k: (v["SF"] if isinstance(v, dict) else None) for k, v in R.items()}, ensure_ascii=False))
