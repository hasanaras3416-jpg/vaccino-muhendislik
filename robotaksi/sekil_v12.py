# Robotaksi 2027 TYF/KTR — V12 hesap şekilleri (21 Ara 2026). Girdiler out/*.json; çıktı robotaksi/sekil/v12_*.png
# Çalıştır: python3 robotaksi/sekil_v12.py   (şase FEM değerleri src/fem_v4.py çıktısından, 21 Ara'da yeniden koşuldu)
import json, os
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
H = os.path.dirname(os.path.abspath(__file__)); V = os.path.dirname(H); OUT = os.path.join(H, 'sekil')
J = lambda p: json.load(open(os.path.join(V, p)))
NAVY, GOLD, BLUE, RED, GREEN = '#1f2a44', '#b49a5e', '#1c7ed6', '#e03131', '#2b8a3e'
plt.rcParams.update({'font.family': 'DejaVu Sans', 'font.size': 9})
def kaydet(fig, ad): fig.tight_layout(); fig.savefig(os.path.join(OUT, ad), dpi=220); plt.close(fig); print('yazıldı', ad)

# 1) Şase v4 FEM — src/fem_v4.py (Timoshenko kiriş), en düşük SF
fem = [('1 g statik', 3.93), ('3 g çukur', 1.31), ('1 g + 0,8 g fren', 4.12), ('1 g + 0,8 g viraj', 3.41), ('Burulma 500 N·m', 2.16),
       ('1000 N koltukta', 3.79), ('700 N arka halka tepe', 3.35), ('700 N ön halka tepe', 3.08), ('700 N çatı X düğümü', 2.73),
       ('700 N çatı ortası (en kötü)', 1.70), ('700 N arka halka yanal', 3.29), ('700 N ön halka yanal', 3.12)]
fig, ax = plt.subplots(figsize=(8.6, 4.2))
ad, sf = zip(*fem); renk = [RED if s < 1.5 else GOLD if s < 2.5 else NAVY for s in sf]
ax.barh(range(len(ad))[::-1], sf, color=renk)
for i, s in zip(range(len(ad))[::-1], sf): ax.text(s + 0.05, i, f'{s:.2f}'.replace('.', ','), va='center', fontsize=8)
ax.set_yticks(range(len(ad))[::-1]); ax.set_yticklabels(ad, fontsize=8.5); ax.axvline(1.0, color=RED, ls='--', lw=1)
ax.set_xlabel('En düşük güvenlik katsayısı (kaynaklı bölge akma dayanımına göre)')
ax.set_title('Şase v4 kiriş FEM: yük durumları (hesap; burulma rijitliği 706 N·m/°)', fontsize=10); ax.grid(axis='x', alpha=.3)
kaydet(fig, 'v12_sase_fem.png')

# 2) Süspansiyon kinematiği — out/susp_kinematik_v5.json
K = J('out/susp_kinematik_v5.json')
fig, axs = plt.subplots(1, 2, figsize=(9.0, 3.2))
for a, (anah, bas, birim) in zip(axs, [('kamber', 'Kamber', '°'), ('RC', 'Yalpa merkezi yüksekliği', 'mm')]):
    for kose, r, ls in (('on', NAVY, '-'), ('arka', GOLD, '--')):
        k = K[kose]['kinematik']; a.plot([x['hareket'] for x in k], [x[anah] for x in k], ls, color=r, label='ön' if kose == 'on' else 'arka')
    a.set_title(bas, fontsize=9.5); a.set_xlabel('Teker hareketi (mm, + yukarı)'); a.set_ylabel(birim); a.grid(alpha=.3)
axs[0].legend(fontsize=8)
fig.suptitle('Süspansiyon kinematiği v5 (iz 1080; hesap). Ön toe değişimi direksiyon şeklinde.', fontsize=10)
kaydet(fig, 'v12_kinematik.png')

# 3) Direksiyon — kremayer stroku ↔ teker açısı + bump steer (Kaz kremayeri, TRi x 290)
D = K['on']['direksiyon']; KZ = J('out/kaz_tri_v11.json')['sonuc']
fig, axs = plt.subplots(1, 2, figsize=(9.6, 3.4))
axs[0].plot([p[0] for p in D], [p[1] for p in D], color=NAVY); axs[0].axhline(0, color='k', lw=.5); axs[0].axvline(0, color='k', lw=.5)
axs[0].set_xlabel('Kremayer konumu (mm)'); axs[0].set_ylabel('Sol teker açısı (°)'); axs[0].grid(alpha=.3)
axs[0].set_title(f'Kaz kremayeri ±{K["on"]["kremayer"]["kullanilabilir_yarim_strok_mm"]:.1f} mm → iç {KZ["ic_teker"]:.1f}° / dış {KZ["dis_teker"]:.1f}°'.replace('.', ','), fontsize=9.5)
bs = KZ['bump_steer_derece']; x = [float(k) for k in bs]; y = [bs[k] for k in bs]
axs[1].plot([-25] + x[:2] + [0] + x[2:], [y[0]] + y[:2] + [0] + y[2:], 'o-', color=GOLD)
axs[1].set_xlabel('Teker hareketi (mm)'); axs[1].set_ylabel('Toe değişimi (°)'); axs[1].grid(alpha=.3)
axs[1].set_title(f'Bump steer, en çok {KZ["bump_steer_maks"]:.3f}°'.replace('.', ','), fontsize=9.5)
fig.suptitle(f'Direksiyon (hesap): dönüş yarıçapı {KZ["donus_yaricapi_m"]:.2f} m, Ackermann %{KZ["ackermann_yuzde"]:.1f}'.replace('.', ','), fontsize=10)
kaydet(fig, 'v12_direksiyon.png')

# 4) Aks mili — out/aks_mili_v12.json
A = J('out/aks_mili_v12.json')['kinematik']
fig, ax = plt.subplots(figsize=(8, 3.2)); ax2 = ax.twinx()
h = [x['hareket'] for x in A]
ax.plot(h, [x['ic_aci'] for x in A], color=NAVY, label='iç mafsal açısı'); ax.plot(h, [x['dis_aci'] for x in A], '--', color=NAVY, label='dış mafsal açısı')
ax2.plot(h, [x['dalma_mm'] for x in A], color=GOLD, label='boy değişimi (kayar kovan)')
ax.set_xlabel('Teker hareketi (mm)'); ax.set_ylabel('Mafsal açısı (°)'); ax2.set_ylabel('Boy değişimi (mm)', color='#7a5d1e'); ax.grid(alpha=.3)
l1, n1 = ax.get_legend_handles_labels(); l2, n2 = ax2.get_legend_handles_labels(); ax.legend(l1 + l2, n1 + n2, fontsize=8, loc='upper center')
ax.set_title('Arka yarım aks: DIN 808 iğneli mafsal 20/42/82, mafsal arası 306 mm (hesap)', fontsize=10)
kaydet(fig, 'v12_aks.png')

# 5) Kütle dağılımı — out/kutle_tablosu.json kalemleri + V12 kabuk (out/kutle_v11.json sandviç senaryosu)
T = J('out/kutle_tablosu.json')['kalemler']; KV = J('out/kutle_v11.json')['senaryolar'][0]
GR = [('Sürücü (70 kg)', ('surucu_',)), ('Şase + taban/bölme sacı', ('sase', 'taban_saci', 'bolme_saci')),
      ('Köşeler (porya, göbek, fren, teker)', ('kose_',)), ('Süspansiyon (salıncak, coilover, kulak)', ('salincak', 'coilover', 'susp_kulak', 'rot_', 'toe_kolu')),
      ('Motor, diferansiyel, aks', ('motor_', 'aks_mili')), ('Akü ve güç elektroniği', ('aku_', 'BMS', 'joulemetre', 'semg4', 'kablolar')),
      ('Otonom donanım', ('ADC_',)), ('Kabin (koltuk, kemer, direksiyon, pedal, ekran)', ('koltuk', 'kemer', 'direksiyon', 'kremayer', 'fren_', 'gosterge')),
      ('Kapılar, lambalar, kanca', ('kapi_', 'isik_', 'on_yapi'))]
g = {a: 0.0 for a, _ in GR}
for k in T:
    if k['ad'] == 'govde_kabugu': continue
    for a, on in GR:
        if k['ad'].startswith(on): g[a] += k['kg']; break
    else: g.setdefault('Diğer', 0.0); g['Diğer'] += k['kg']
g['Dış kabuk (karbon sandviç)'] = KV['kabuk_kg']
fark = KV['toplam_kg'] - sum(g.values())
if abs(fark) > 0.05: g['V12 ekleri (46h, kemer takviyesi, MC2 ünitesi vb.)'] = fark
s = sorted(g.items(), key=lambda x: x[1])
fig, ax = plt.subplots(figsize=(8.6, 4.0))
ax.barh([a for a, _ in s], [v for _, v in s], color=[GOLD if 'Sürücü' in a else NAVY for a, _ in s])
for i, (_, v) in enumerate(s): ax.text(v + 0.6, i, f'{v:.1f}'.replace('.', ','), va='center', fontsize=8)
ax.set_xlabel('kg'); ax.grid(axis='x', alpha=.3); ax.tick_params(axis='y', labelsize=8.5)
ax.set_title(f'Kütle dağılımı (hesap): toplam {KV["toplam_kg"]:.1f} kg, sürücüsüz {KV["surucusuz_kg"]:.1f} kg, ön aks %{KV["on_yuzde"]:.1f}'.replace('.', ','), fontsize=10)
kaydet(fig, 'v12_kutle.png')
