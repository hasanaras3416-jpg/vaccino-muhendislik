"""Fren hesabı v11 (14 Ara 2026): kaptan onaylı ürünlerle — Wilwood PS-1 kaliper ×4, 7" (Ø177,8×4,76) disk ×4 (16 Ara; önce Ø160×4,8),
Wilwood compact tandem 260-14957 (7/8") ×2 (MC1 pedal, MC2 motorlu). Çalıştır: python3 elektrik/hesap_fren_v11.py → out/fren_v11.json
Etiketler: [Ürün] katalog (Wilwood FL40 PS-1, FL467 compact tandem), [Ölçüm] proje verisi, [VARSAYIM] doğrulanacak, [Hesap].
Not: tandem MC iki devreye aynı basıncı verir (balans çubuğu yok) → ön/arka dağılımı yalnız kaliper piston alanından gelir."""
import json, math
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
K = json.loads((ROOT / "out" / "kutle_v11.json").read_text())
S = next(s for s in K["senaryolar"] if s["senaryo"].startswith("sandvi"))     # A3: sandviç kabuk esas
g = 9.81
m = S["toplam_kg"]                      # [Ölçüm] sürücülü
h = S["AM_zeminden_mm"] / 1000.0        # [Ölçüm]
L = 2.0                                 # [Ölçüm] dingil
on_stat = S["on_yuzde"] / 100.0         # [Ölçüm]
R_teker = 0.274                         # [Ölçüm] yüklü teker yarıçapı (95/80 R16)

INC = 25.4
# ---- ürünler [Ürün: Wilwood FL40, FL467]
PS1 = {"1.00": dict(kod="120-5453 (RH) / 120-5456 (LH)", d_mm=1.00 * INC, giris='1/8-27 NPT', baglanti="Ø8,1 delik (cıvata + somun)"),
       "1.12": dict(kod="120-8373 (RH) / 120-8374 (LH)", d_mm=1.12 * INC, giris="M10×1,25", baglanti="M8×1,25 dişli kulak")}
BALATA = dict(kod="150-4091 (high friction metallic)", boy_mm=2.66 * INC, yukseklik_mm=1.00 * INC, kalinlik_mm=0.30 * INC)
DISK_R = 88.9                            # 16 Ara: 7" × 3/16" disk Ø177,8 [Ürün: gopowersports LWBD7HD, kaptan onaylı] (önce Ø160)
r_etkin = (DISK_R - BALATA["yukseklik_mm"] / 2) / 1000.0     # balata üstü disk dış çapıyla aynı hizada (FL40) → orta yükseklik
MC = dict(kod="260-14957 (-BK siyah / -P krom)", cap_mm=7 / 8 * INC, strok_mm=1.10 * INC, boy_flanstan_mm=6.55 * INC,
          yukseklik_eksenden_mm=3.03 * INC, flans_civata_araligi_mm=(3.22 * INC, 3.40 * INC), kutle_kg_aile=3 * 0.4536)
A_mc = math.pi / 4 * MC["cap_mm"] ** 2   # mm²
mu = 0.40                                # [VARSAYIM] balata 150-4091, soğuk; katalogda μ yok
a_hedef = 0.8                            # [VARSAYIM] tasarım yavaşlaması (g)
F_ayak_hedef = 300.0                     # [VARSAYIM] 0,8 g için ayak kuvveti hedefi (N)

def dagilim(a):                          # ideal (her iki aks aynı anda kilit) ön pay
    return on_stat + a * h / L

def kaliper_tork(p_MPa, d_mm):           # karşılıklı 2 piston: normal kuvvet = p·A (her yüz), sürtünme 2 yüz
    A = math.pi / 4 * d_mm ** 2
    return 2 * mu * p_MPa * A * r_etkin    # N·m

def secenek(on, arka):
    dO, dA = PS1[on]["d_mm"], PS1[arka]["d_mm"]
    k_on, k_arka = kaliper_tork(1, dO), kaliper_tork(1, dA)      # N·m / MPa (teker başı)
    pay_on = k_on / (k_on + k_arka)                                # kurulu fren dağılımı
    T_top = m * g * a_hedef * R_teker
    p = T_top / (2 * (k_on + k_arka))                              # MPa
    # arka kilit sınırı: arka teker başına yük × μ_lastik ile karşılaştır
    def kilit_g(mu_l=0.9):                                         # [VARSAYIM] μ_lastik 0,9 (kuru asfalt, eko lastik ≈0,8–1)
        # kurulu dağılımla ilk kilitlenen aksın yavaşlaması
        for a in [i / 1000 for i in range(1, 1500)]:
            Fz_on = m * g * dagilim(a); Fz_arka = m * g - Fz_on
            if m * g * a * pay_on > mu_l * Fz_on or m * g * a * (1 - pay_on) > mu_l * Fz_arka:
                return a, ("ön" if m * g * a * pay_on > mu_l * Fz_on else "arka")
        return None, None
    a_k, aks = kilit_g()
    F_itme = p * A_mc
    return dict(on_piston=on, arka_piston=arka, kurulu_on_pay=round(pay_on, 3), ideal_on_pay_08g=round(dagilim(a_hedef), 3),
                hat_basinci_bar_08g=round(p * 10, 1), mc_itme_N_08g=round(F_itme), ilk_kilit_g=a_k, ilk_kilitlenen_aks=aks,
                on_teker_tork_Nm_08g=round(k_on * p, 1), arka_teker_tork_Nm_08g=round(k_arka * p, 1))

SEC = [secenek("1.12", "1.12"), secenek("1.12", "1.00"), secenek("1.00", "1.00")]

# ---- 14 Ara (kaptan: "Valfi ekle"): arka devrede ayarlı oransal valf, Wilwood 260-8419 [Ürün: Wilwood DS-488B; ürün sayfası]
# Katalog: en çok %57 basınç düşürme, ayar 150–1200 psi. Model [VARSAYIM, eğri katalogda yok]: diz noktası p_k ayarlı (10,3–82,7 bar),
# dizin üstünde arka basınç eğimi 1 − r, r = 0,57 (en çok düşürme). p_arka = p (p ≤ p_k), p_k + (1 − r)(p − p_k) (p > p_k).
VALF = dict(kod="260-8419", ad="Wilwood ayarlı oransal valf (topuzlu)", azami_dusurme=0.57, ayar_psi=(150, 1200), port="1/8-27 NPT (3/8-24 IF adaptör ×2 dahil)",
            baglanti='2 × Ø0,250" yan delik, aralık 1,00"', kutle_kg=5.2 * 0.02835, kaynak="Wilwood DS-488B rev 06-25-12; wilwood.com 260-8419")
PSI = 0.0689476                          # bar
def valf_analiz(d_mm, p_k_bar, r=VALF["azami_dusurme"], mu_l=0.9):
    k = kaliper_tork(1, d_mm)            # N·m/MPa teker başı (dört köşe aynı çap)
    pa = lambda p: p if p <= p_k_bar else p_k_bar + (1 - r) * (p - p_k_bar)
    ilk = None; a08 = None
    for i in range(1, 20000):
        p = i * 0.01                     # bar (ön devre = MC basıncı)
        Ton, Tar = 2 * k * p / 10, 2 * k * pa(p) / 10      # aks torku (N·m), bar→MPa
        a = (Ton + Tar) / (m * g * R_teker)
        Fz_on = m * g * dagilim(a); Fz_ar = m * g - Fz_on
        if a08 is None and a >= a_hedef:
            a08 = dict(hat_on_bar=round(p, 1), hat_arka_bar=round(pa(p), 1), on_pay=round(Ton / (Ton + Tar), 3), mc_itme_N=round(p / 10 * A_mc))
        if ilk is None and (Ton / R_teker > mu_l * Fz_on or Tar / R_teker > mu_l * Fz_ar):
            ilk = dict(g=round(a, 3), aks="ön" if Ton / R_teker > mu_l * Fz_on else "arka")
        if ilk and a08: break
    return dict(diz_bar=round(p_k_bar, 1), diz_psi=round(p_k_bar / PSI), ilk_kilit_g=ilk["g"], ilk_kilitlenen_aks=ilk["aks"], **{"0.8g": a08})
d_sec = PS1["1.12"]["d_mm"]
TARAMA = [valf_analiz(d_sec, pk) for pk in [x * 150 * PSI for x in range(1, 9)]]      # 150…1200 psi
ok = [t for t in TARAMA if t["ilk_kilitlenen_aks"] == "ön"]
VALF_AYAR = max(ok or TARAMA, key=lambda t: (t["ilk_kilitlenen_aks"] == "ön", t["ilk_kilit_g"] if t["ilk_kilitlenen_aks"] == "ön" else -t["diz_bar"]))
# hedef: ön önce kilitlensin (kararlı) ve kilitlenme ≥0,8 g. En uygun diz: ön önce kilitlenen ayarlar içinde en yüksek kilit g'si.
DIZ_INCE = [valf_analiz(d_sec, pk) for pk in [b_ / 10 for b_ in range(103, 400, 5)]]
ok2 = [t for t in DIZ_INCE if t["ilk_kilitlenen_aks"] == "ön"]
VALF_EN_IYI = max(ok2, key=lambda t: t["ilk_kilit_g"]) if ok2 else None
# Başlangıç ayarı: 175 psi — μ lastik 0,7 / 0,9 / 1,0'ın üçünde de önce ön aks kilitlenir (230 psi'de μ 1,0 ile arka önce). Pistte ince ayar, sonra topuz telle kilitlenir.
VALF_PSI = 175
VALF_SECIM = valf_analiz(d_sec, VALF_PSI * PSI)
VALF_DUYARLILIK = {str(mu_): (lambda t: dict(g=t["ilk_kilit_g"], aks=t["ilk_kilitlenen_aks"]))(valf_analiz(d_sec, VALF_PSI * PSI, mu_l=mu_)) for mu_ in (0.7, 0.8, 0.9, 1.0)}
F08 = VALF_SECIM["0.8g"]["mc_itme_N"]     # 0,8 g için MC itmesi (valfli)
def mc_itme_valfli(a_g, p_k=VALF_PSI * PSI, r=VALF["azami_dusurme"]):    # verilen yavaşlama için MC itmesi (N), valfli
    k = kaliper_tork(1, d_sec)
    for i in range(1, 20000):
        p = i * 0.01; pa = p if p <= p_k else p_k + (1 - r) * (p - p_k)
        if 2 * k * (p + pa) / 10 >= m * g * a_g * R_teker: return p / 10 * A_mc
F03 = round(mc_itme_valfli(0.3))
ana = SEC[0]                              # 14 Ara kaptan kararı: dördü aynı çap → 1,12" (gerekçe: KARAR_GEREKCE)
KARAR_GEREKCE = ("Kaptan dört kaliperde aynı pistonu seçti. 1,12\" seçildi: aynı hat basıncında %25 daha fazla tork → "
                 "ana silindir itmesi, ayak kuvveti ve MC2 aktüatör yükü 1,00\"a göre ≈%20 düşük; giriş M10×1,25 ve M8×1,25 dişli kulak "
                 "(metrik, NPT adaptörü ve somun yok). İlk kilitlenme iki çapta da aynı (arka, 0,74 g): dağılım çaptan değil eşitlikten gelir. "
                 "Bedeli: piston hacmi büyük → MC stroku ve pedal yolu biraz artar.")
# ---- pedal oranı: 0,8 g'de ayak kuvveti hedefi ve MC stroku
oran_gerekli = F08 / F_ayak_hedef
oran_min = math.ceil(oran_gerekli * 2) / 2    # 0,5 adımla yukarı
oran = 5.5                                # CAD (src/fren.py PEDAL_ORANI) 5,5 korunur. Valfli 0,8 g acil durum ayak kuvveti ≈335 N (300 N hedefi [VARSAYIM] için 6,5:1 gerekirdi; MC1 kardana yaklaşır)
# hacim: her devrede 2 kaliper × 2 piston × (balata boşluğu + esneme) [VARSAYIM 0,5 mm/piston]
def hacim_cm3(d_mm, n=4, ds=0.5): return n * math.pi / 4 * d_mm ** 2 * ds / 1000
V_on, V_arka = hacim_cm3(PS1[ana["on_piston"]]["d_mm"]), hacim_cm3(PS1[ana["arka_piston"]]["d_mm"])
hortum_genlesme_cm3 = 0.4                 # [VARSAYIM] devre başı (esnek hortum + boru, 50 bar)
s_mc = (max(V_on, V_arka) + hortum_genlesme_cm3) / (A_mc / 100) * 10      # mm (tandem: iki piston seri, birincil strok ≈ toplam)
s_mc_toplam = (V_on + V_arka + 2 * hortum_genlesme_cm3) / (A_mc / 100) * 10
pedal_yolu = s_mc_toplam * oran
egim20 = m * g * math.sin(math.atan(0.20)); T_park = egim20 * R_teker
p_park = T_park / (2 * (kaliper_tork(1, PS1[ana["on_piston"]]["d_mm"]) + kaliper_tork(1, PS1[ana["arka_piston"]]["d_mm"])))
out = dict(
    aciklama="Fren hesabı v11: Wilwood PS-1 ×4 (dördü 1,12\" 120-8373/8374), 7\" Ø177,8×4,76 disk (16 Ara), Wilwood 260-14957 7/8\" tandem ×2 (14 Ara, kaptan onayı; sipariş yok, fiyat/stok doğrulanmadı)",
    girdi=dict(kutle_kg=m, AM_zeminden_m=h, dingil_m=L, on_statik_pay=on_stat, teker_R_m=R_teker, mu_balata=mu, a_hedef_g=a_hedef,
               r_etkin_mm=round(r_etkin * 1000, 1), mc_cap_mm=round(MC["cap_mm"], 2), mc_alan_mm2=round(A_mc, 1), mc_strok_mm=round(MC["strok_mm"], 1)),
    urunler=dict(kaliper=PS1, balata=BALATA, ana_silindir=MC, disk="7\" × 3/16\" çelik (Ø177,8 × 4,76), 4 × 5/16\" delik, PCD 3\", merkez 2\" [Ürün: gopowersports LWBD7HD, 16 Ara kaptan onayı]; PS-1 0,19\" diske uygun; ticari disk (51c)"),
    oransal_valf=dict(urun=VALF, model_not="Diz noktası ayarlı, diz üstü eğim 1 − 0,57 [VARSAYIM: katalogda eğri yok]; park (%20) basıncı dizin altında → valf park frenini etkilemez",
                      valfsiz=dict(ilk_kilit_g=SEC[0]["ilk_kilit_g"], aks=SEC[0]["ilk_kilitlenen_aks"]), tarama_150psi_adim=TARAMA, ince_tarama_en_iyi=VALF_EN_IYI, baslangic_ayari=dict(VALF_SECIM, mu_duyarlilik=VALF_DUYARLILIK)),
    secenekler=SEC, secim=dict(ana, karar="14 Ara kaptan: dördü aynı çap", gerekce=KARAR_GEREKCE),
    pedal=dict(eski_oran=4.0, gerekli_oran_300N=round(oran_gerekli, 2), en_az_oran=oran_min, yeni_oran=oran, ayak_kuvveti_N_08g=round(F08 / oran),
               ayak_kuvveti_N_03g=round(F03 / oran), mc_strok_ihtiyaci_mm=round(s_mc_toplam, 1),
               pedal_yolu_mm=round(pedal_yolu), mc_strok_payi=f"{round(s_mc_toplam,1)} / {round(MC['strok_mm'],1)} mm",
               not_="Pedal yolu, balata boşluğu ve hortum genleşmesi varsayımına bağlı; prototipte ölçülecek."),
    park=dict(egim20_tork_Nm=round(T_park, 1), hat_basinci_bar=round(p_park * 10, 1), ayak_kuvveti_N=round(p_park * A_mc / oran)),
    motorlu_MC2=dict(itme_N_08g=F08, itme_N_03g=F03,
                     not_="Aktüatör (MC2) organizatör cevabını bekliyor; 7/8\", dört 1,12\" kaliper ve 175 psi oransal valfle 0,8 g itmesi bu kadar [Hesap]."),
)
(ROOT / "out").mkdir(exist_ok=True)
json.dump(out, open(ROOT / "out" / "fren_v11.json", "w"), ensure_ascii=False, indent=1)
print(json.dumps({k: out[k] for k in ("secenekler", "pedal", "park", "motorlu_MC2")}, ensure_ascii=False, indent=1))
