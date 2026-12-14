"""Fren hesabı v11 (14 Ara 2026): kaptan onaylı ürünlerle — Wilwood PS-1 kaliper ×4, Ø160×4,8 disk ×4,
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
DISK_R = 80.0                            # Ø160 [onaylı]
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
ana = SEC[0]                              # 14 Ara kaptan kararı: dördü aynı çap → 1,12" (gerekçe: KARAR_GEREKCE)
KARAR_GEREKCE = ("Kaptan dört kaliperde aynı pistonu seçti. 1,12\" seçildi: aynı hat basıncında %25 daha fazla tork → "
                 "ana silindir itmesi, ayak kuvveti ve MC2 aktüatör yükü 1,00\"a göre ≈%20 düşük; giriş M10×1,25 ve M8×1,25 dişli kulak "
                 "(metrik, NPT adaptörü ve somun yok). İlk kilitlenme iki çapta da aynı (arka, 0,74 g): dağılım çaptan değil eşitlikten gelir. "
                 "Bedeli: piston hacmi büyük → MC stroku ve pedal yolu biraz artar.")
# ---- pedal oranı: 0,8 g'de ayak kuvveti hedefi ve MC stroku
oran_gerekli = ana["mc_itme_N_08g"] / F_ayak_hedef
oran_min = math.ceil(oran_gerekli * 2) / 2    # 0,5 adımla yukarı
oran = max(oran_min, 5.5)                 # CAD (src/fren.py PEDAL_ORANI) 5,5 korunur: 1,12" ile ayak kuvveti hedefin altında kalır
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
    aciklama="Fren hesabı v11: Wilwood PS-1 ×4 (dördü 1,12\" 120-8373/8374), Ø160×4,8 disk, Wilwood 260-14957 7/8\" tandem ×2 (14 Ara, kaptan onayı; sipariş yok, fiyat/stok doğrulanmadı)",
    girdi=dict(kutle_kg=m, AM_zeminden_m=h, dingil_m=L, on_statik_pay=on_stat, teker_R_m=R_teker, mu_balata=mu, a_hedef_g=a_hedef,
               r_etkin_mm=round(r_etkin * 1000, 1), mc_cap_mm=round(MC["cap_mm"], 2), mc_alan_mm2=round(A_mc, 1), mc_strok_mm=round(MC["strok_mm"], 1)),
    urunler=dict(kaliper=PS1, balata=BALATA, ana_silindir=MC, disk="Ø160 × 4,8 mm (0,19\"), PS-1 uyumlu; ticari disk (51c), delik çemberi ürüne göre [VARSAYIM 4×M5 r30]"),
    secenekler=SEC, secim=dict(ana, karar="14 Ara kaptan: dördü aynı çap", gerekce=KARAR_GEREKCE),
    pedal=dict(eski_oran=4.0, gerekli_oran_300N=round(oran_gerekli, 2), en_az_oran=oran_min, yeni_oran=oran, ayak_kuvveti_N_08g=round(ana["mc_itme_N_08g"] / oran),
               ayak_kuvveti_N_03g=round(ana["mc_itme_N_08g"] / oran * 0.3 / 0.8), mc_strok_ihtiyaci_mm=round(s_mc_toplam, 1),
               pedal_yolu_mm=round(pedal_yolu), mc_strok_payi=f"{round(s_mc_toplam,1)} / {round(MC['strok_mm'],1)} mm",
               not_="Pedal yolu, balata boşluğu ve hortum genleşmesi varsayımına bağlı; prototipte ölçülecek."),
    park=dict(egim20_tork_Nm=round(T_park, 1), hat_basinci_bar=round(p_park * 10, 1), ayak_kuvveti_N=round(p_park * A_mc / oran)),
    motorlu_MC2=dict(itme_N_08g=ana["mc_itme_N_08g"], itme_N_03g=round(ana["mc_itme_N_08g"] * 0.3 / 0.8),
                     not_="Aktüatör (MC2) organizatör cevabını bekliyor; 7/8\" ve dört 1,12\" kaliperle 0,8 g itmesi bu kadar [Hesap]."),
)
(ROOT / "out").mkdir(exist_ok=True)
json.dump(out, open(ROOT / "out" / "fren_v11.json", "w"), ensure_ascii=False, indent=1)
print(json.dumps({k: out[k] for k in ("secenekler", "pedal", "park", "motorlu_MC2")}, ensure_ascii=False, indent=1))
