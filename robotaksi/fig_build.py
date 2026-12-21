# Robotaksi 2027 TYF/KTR şekilleri: graphviz + matplotlib
import subprocess, os, math
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Wedge, Rectangle, FancyBboxPatch, Circle
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'sekil')
NAVY, BLUE, GOLD, GREY = '#1f3a5f', '#2f5597', '#b08a3a', '#6b7280'
plt.rcParams.update({'font.family': 'Liberation Sans', 'font.size': 10})

def dot(name, src):
    p = os.path.join(OUT, name)
    open(p + '.dot', 'w').write(src)
    subprocess.run(['dot', '-Tpng', '-Gdpi=220', p + '.dot', '-o', p + '.png'], check=True)
    os.remove(p + '.dot')

COMMON = 'fontname="Liberation Sans"; node [fontname="Liberation Sans", fontsize=11, shape=box, style="rounded,filled", fillcolor="#eef2f8", color="#2f5597", penwidth=1.2]; edge [fontname="Liberation Sans", fontsize=9, color="#4b5563"];'

# 1) Organizasyon şeması
dot('org', f'''digraph G {{ {COMMON} rankdir=LR; nodesep=0.12; ranksep=0.5; splines=ortho;
 dan [label="Danışman", fillcolor="#fbf3e2", color="{GOLD}"];
 kap [label="Takım Kaptanı\\n(proje yönetimi, sistem mühendisliği)", fillcolor="#1f3a5f", fontcolor=white];
 dan -> kap;
 mek [label="Mekanik\\nekip lideri", fillcolor="#dbe4f3"]; ele [label="Elektrik-Elektronik\\nekip lideri", fillcolor="#dbe4f3"];
 yaz [label="Yazılım\\nekip lideri", fillcolor="#dbe4f3"]; pr [label="PR ve\\nDokümantasyon", fillcolor="#dbe4f3"];
 kap -> {{mek ele yaz pr}};
 m1 [label="CAD ve analiz\\n(şase, FEM, kinematik)"]; m2 [label="İmalat\\n(kesim, TIG kaynak, montaj)"]; m3 [label="Süspansiyon, direksiyon,\\nfren ve aktarma"];
 e1 [label="Güç sistemi\\n(batarya, BMS, dağıtım)"]; e2 [label="SEM-G4 motor sürücü\\n(PCB, gömülü yazılım)"]; e3 [label="Kontrol kartları, CAN,\\nkablo demeti, HMI"];
 y1 [label="Algılama\\n(kamera, LiDAR, derin öğrenme)"]; y2 [label="Haritalama, lokalizasyon\\nve planlama"]; y3 [label="Kontrol, simülasyon\\nve test otomasyonu"];
 p1 [label="Sponsorluk, sosyal medya"]; p2 [label="Rapor düzeni, bütçe,\\ntest videosu kurgusu"];
 mek -> {{m1 m2 m3}}; ele -> {{e1 e2 e3}}; yaz -> {{y1 y2 y3}}; pr -> {{p1 p2}};
}}''')

# 2) Sistem ürün kırılımı
dot('urun_kirilimi', f'''digraph G {{ {COMMON} rankdir=LR; nodesep=0.08; ranksep=0.35; node [fontsize=10];
 v [label="VACCINO v3.1\\nözgün otonom araç", fillcolor="#1f3a5f", fontcolor=white];
 subgraph cluster_m {{ label="Mekanik"; color="#c7d2e5"; fontsize=11;
  s01 [label="01 Şase: 105 boru Ø30×2 6061-T6, 37 kaynaklı levha"]; s02 [label="02 Süspansiyon: 8 salıncak, 4 coilover, rot ve toe kolları"];
  s03 [label="03 Göbek ve fren: 4 porya, 4 göbek, 4 Ø160 disk, 2 ana merkez"]; s04 [label="04 Teker: 16×2,15 jant, Michelin 95/80 R16"];
  s05 [label="05 Aks milleri: kardanlı yarım akslar (P4–P13)"]; s06 [label="06 Motor + diferansiyel: 48 V 1 kW"];
  s07 [label="07 Direksiyon: kremayer, kolon, step motor + kavrama"]; s08 [label="08 Kabin: koltuk, 5 noktalı kemer, pedallar, panel"]; }}
 subgraph cluster_e {{ label="Elektrik-elektronik"; color="#c7d2e5"; fontsize=11;
  s09 [label="09 Enerji: 15s3p LFP 864 Wh, BMS, çelik tepsi"]; s11 [label="11 Güç dağıtımı: F1, K1, DC-DC, acil durdurma zinciri"];
  s12 [label="12 SEM-G4 motor sürücü (takım tasarımı)"]; s13 [label="13 Kontrol kartları #1 araç, #2 fren, #3 direksiyon (CAN)"]; s14 [label="14 HMI: 7\\" Nextion, panel butonları"]; }}
 subgraph cluster_o {{ label="Otonom sistem"; color="#c7d2e5"; fontsize=11;
  s15 [label="15 Bilgisayar: Jetson AGX Orin 64 GB"]; s16 [label="16 Sensörler: LiDAR, stereo kamera, GNSS, IMU, enkoderler"];
  s17 [label="17 Yazılım: ROS 2 algılama, lokalizasyon, planlama, kontrol"]; s18 [label="18 Güvenlik: UMS alıcısı, izleyici, otonom lambası"]; }}
 v -> {{s01 s02 s03 s04 s05 s06 s07 s08 s09 s11 s12 s13 s14 s15 s16 s17 s18}};
}}''')

# 3) Harness diyagramı
E = [ # (a,b,label,tür)
 ('AKU','BMS','paket içi','p48'),('AKU','F1','W01 4 mm²','p48'),('F1','K1','40 A','p48'),('K1','JM','W03 4 mm²','p48'),
 ('JM','SEM','W04 4 mm²','p48'),('SEM','MOT','W05 3×4 mm² U/V/W\\nW06 hall + NTC (ekranlı)','p48'),('JM','DCDC','W07 1 mm² · F2 5 A','p48'),
 ('DCDC','PC','W08 1,5 mm² · F3 7,5 A','p12'),('DCDC','LID','W09 0,75 mm² · F4 3 A','p12'),('DCDC','K2','W11 1,5 mm² · F5 10 A','p12'),
 ('DCDC','K3','W13 1 mm² · F6 5 A','p12'),('DCDC','K1K','W15 0,75 mm² · F7 2 A','p12'),
 ('K2','FM','W12 H-köprü','p12'),('K3','STEP','W14 faz A/B + kavrama','p12'),
 ('PC','LID','W10 Ethernet','veri'),('PC','CAM','USB 3','veri'),('PC','GNSS','USB','veri'),('PC','K1K','W18 CAN 500 kbit/s','veri'),
 ('K1K','K2','W19 CAN','veri'),('K2','K3','W20 CAN (120 Ω uç)','veri'),('K1K','SEM','W16 UART + ESTOP_IN','veri'),('K1K','NEX','W17 UART','veri'),
 ('PED','K2','W21 pedal pot + 2 basınç','veri'),('ENC','K3','kolon enkoderi','veri'),('EL','K1K','W25 412f / müdahale','veri'),
 ('ES1','K1','W22 NC seri','acil'),('ES2','K1','W23 NC seri','acil'),('UMS','K1','UMS NC kontağı','acil'),('PC','LAMP','W24 otonom lambası','veri'),
]
col = {'p48':'#d9480f','p12':'#b08a3a','veri':'#1971c2','acil':'#e03131'}
nodes = {'AKU':'Akü 15s3p LFP\\n48 V · 864 Wh','BMS':'BMS 15s','F1':'Ana sigorta F1\\n40 A','K1':'Kontaktör K1 (NO)','JM':'Akım/enerji ölçer','SEM':'SEM-G4\\nmotor sürücü','MOT':'Motor + diferansiyel\\n48 V 1 kW',
 'DCDC':'DC-DC 48→12 V ≥ 200 W\\n+ 48→24 V (fren aktüatörü)','PC':'Jetson AGX Orin','LID':'Hesai JT128 LiDAR','CAM':'ZED 2i kamera','GNSS':'GNSS RTK alıcı','K1K':'Kart #1 araç\\nSTM32F103','K2':'Kart #2 fren\\nSTM32F103','K3':'Kart #3 direksiyon\\nSTM32F103',
 'FM':'Fren aktüatörü 24 V BLDC\\n(SFU1605 → MC2)','STEP':'Step motor\\n+ kavrama','NEX':'Nextion 7 inç','PED':'Pedal sensörleri','ENC':'AS5048A\\nkolon enkoderi','EL':'El düzenekleri\\nve pedal müdahalesi',
 'ES1':'İç acil durdurma','ES2':'Dış acil durdurma','UMS':'UMS alıcısı','LAMP':'Turuncu otonom\\nlambası'}
fill = {'AKU':'#fde2d4','BMS':'#fde2d4','F1':'#fde2d4','K1':'#fde2d4','JM':'#fde2d4','SEM':'#fde2d4','MOT':'#fde2d4','DCDC':'#fbf3e2','ES1':'#ffe3e3','ES2':'#ffe3e3','UMS':'#ffe3e3'}
src = f'digraph G {{ {COMMON} rankdir=TB; nodesep=0.3; ranksep=0.55; splines=true; node [fontsize=11];\n'
for k,v in nodes.items(): src += f' {k} [label="{v}", fillcolor="{fill.get(k,"#e7f0fb")}"];\n'
for a,b,l,t in E: src += f' {a} -> {b} [label="{l}", color="{col[t]}", fontcolor="{col[t]}", penwidth={2.4 if t=="p48" else 1.4}, arrowsize=0.6{", style=dashed" if t=="acil" else ""}];\n'
src += ' subgraph cluster_leg { label="Lejant"; fontsize=10; color="#cccccc"; l1 [label="48 V güç", color="#d9480f", fillcolor=white]; l2 [label="12 V yardımcı", color="#b08a3a", fillcolor=white]; l3 [label="Veri (CAN · UART · Ethernet · USB)", color="#1971c2", fillcolor=white]; l4 [label="Acil durdurma zinciri (NC seri)", color="#e03131", fillcolor=white]; }\n}'
dot('harness', src)

# 4) Yazılım mimarisi (ROS 2)
dot('yazilim', f'''digraph G {{ {COMMON} rankdir=TB; nodesep=0.18; ranksep=0.45; node [fontsize=10];
 subgraph cluster_s {{ label="Sensörler ve sürücüler"; color="#c7d2e5"; lid [label="hesai_ros_driver\\n/points"]; cam [label="zed_wrapper\\n/image, /depth, /imu"]; gn [label="ublox_gps\\n/fix"]; od [label="can_bridge\\n/odom_wheel, /steer_angle"]; }}
 subgraph cluster_p {{ label="Algılama"; color="#c7d2e5"; det [label="YOLO (TensorRT)\\ntabela · ışık · yaya · araç · koni"]; lane [label="Şerit segmentasyonu\\n+ kuşbakışı polinom"]; gnd [label="Zemin ayrıştırma\\n(Patchwork++)"]; clu [label="Kümeleme + takip\\n(Öklid / Kalman + Macar)"]; fus [label="Kamera–LiDAR\\nnesne füzyonu"]; }}
 subgraph cluster_l {{ label="Haritalama ve lokalizasyon"; color="#c7d2e5"; map [label="FAST-LIO2 ile\\npist haritası (çevrimdışı)"]; ndt [label="NDT harita eşleme"]; ekf [label="robot_localization EKF\\n/odometry/filtered"]; }}
 subgraph cluster_pl {{ label="Planlama"; color="#c7d2e5"; ll [label="Lanelet2 rota\\n(görev noktaları)"]; bt [label="Davranış: hiyerarşik FSM\\n(durak, park, ışık, slalom)"]; loc [label="Yerel planlayıcı\\nFrenet kafes / Hybrid A*"]; }}
 subgraph cluster_c {{ label="Kontrol ve güvenlik"; color="#c7d2e5"; ctl [label="Yanal: Pure Pursuit / MPC\\nBoyuna: PID + ileri besleme"]; sup [label="Sağlık izleyici\\n(topic hızı, sınır, zaman aşımı)"]; out [label="/vehicle_cmd → CAN 0x100\\n(gaz, fren basıncı, açı)", fillcolor="#1f3a5f", fontcolor=white]; }}
 cam -> det; cam -> lane; lid -> gnd -> clu -> fus; det -> fus; lid -> ndt; map -> ndt -> ekf; gn -> ekf; od -> ekf; cam -> ekf [label="IMU"];
 ekf -> ll -> bt; fus -> bt; det -> bt; lane -> loc; bt -> loc -> ctl -> out; ekf -> ctl; fus -> loc;
 sup -> out [label="güvenli duruş", color="#e03131", fontcolor="#e03131"]; lid -> sup [style=dotted]; cam -> sup [style=dotted]; od -> sup [style=dotted];
}}''')

# 5) Durum makinesi
dot('fsm', f'''digraph G {{ {COMMON} rankdir=LR; nodesep=0.3; ranksep=0.55; node [fontsize=10, shape=box];
 H [label="HAZIR\\n(kontrol listesi)"]; S [label="ŞERİT TAKİBİ\\nhız profili"]; T [label="KAVŞAK / IŞIK\\ndur-bekle-geç"]; D [label="DURAK\\nyolcu indir/bindir"];
 P [label="PARK\\nHybrid A*"]; O [label="ENGEL KAÇINMA\\nşerit değiştirme"]; L [label="SLALOM\\nkoni geçitleri"]; Y [label="YAVAŞLA / DUR\\n(TTC, yaya)"];
 G [label="GÜVENLİ DURUŞ\\nfren + gaz 0", fillcolor="#ffe3e3", color="#e03131"]; M [label="MANUEL\\n(sürücü devraldı)", fillcolor="#fbf3e2", color="{GOLD}"];
 H -> S [label="otonom izin"]; S -> T [label="ışık / dur tabelası"]; T -> S [label="yeşil / yol açık"]; S -> D [label="durak tabelası"]; D -> S [label="süre doldu"];
 S -> P [label="park görevi"]; S -> O [label="statik engel"]; O -> S; S -> L [label="koni dizisi"]; L -> S; S -> Y [label="dinamik engel"]; Y -> S [label="engel kalktı"];
 S -> G [label="sensör / CAN hatası", color="#e03131", fontcolor="#e03131"]; G -> M [label="sürücü müdahalesi"]; S -> M [label="pedal / el düzeneği"]; M -> H [label="sıfırlama"];
}}''')

# 6) Sensör görüş alanı (üstten)
fig, ax = plt.subplots(figsize=(8.6, 5.2))
L, Wd = 2.88, 1.23
ax.add_patch(FancyBboxPatch((-L/2, -Wd/2), L, Wd, boxstyle='round,pad=0.02,rounding_size=0.25', fc='#dbe4f3', ec=NAVY, lw=1.5))
lx = 0.20   # LiDAR + kamera çatıda, ön dingilden ~0,8 m geride (araç önü +x)
ax.add_patch(Circle((lx, 0), 30, fc=BLUE, alpha=.06, ec=BLUE, ls='--'))
ax.add_patch(Wedge((lx+0.05, 0), 20, -55, 55, fc=GOLD, alpha=.22, ec=GOLD))
ax.add_patch(Wedge((lx+0.05, 0), 6, -55, 55, fc=GOLD, alpha=.25, ec='none'))
ax.plot([lx],[0],'o',color=NAVY); ax.annotate('LiDAR + stereo kamera (çatı)', (lx,0), (lx-9, -9), arrowprops=dict(arrowstyle='->', color=NAVY), fontsize=9)
ax.text(14, 2.2, 'ZED 2i derinlik\n110° yatay · 0,3–20 m', color='#7a5d1e', fontsize=9)
ax.text(-27, 15, 'Hesai JT128\n360° yatay (menzil datasheet ile teyit)', color=BLUE, fontsize=9)
ax.text(3.0, -1.1, 'yakın alan: tabela ve\nşerit ≈ 3–15 m', color='#7a5d1e', fontsize=8)
ax.annotate('ön', (1.6, 0), (4.5, -3.5), arrowprops=dict(arrowstyle='->'), fontsize=9)
ax.set_xlim(-32, 32); ax.set_ylim(-20, 20); ax.set_aspect('equal'); ax.grid(alpha=.25)
ax.set_xlabel('x (m), araç önü +x'); ax.set_ylabel('y (m)'); ax.set_title('Sensör görüş alanları, üstten (ölçekli; araç gövdesi 3,24 × 1,22 m)', fontsize=10)
fig.tight_layout(); fig.savefig(os.path.join(OUT, 'fov.png'), dpi=220); plt.close(fig)

# 7) Gantt
import datetime as dt
gor = [('Mekanik', 'Şase kesim ve TIG kaynak', '2027-01-04', '2027-02-07', 'm'), ('Mekanik', 'Göbek/porya CNC, aks mili, süspansiyon montajı', '2027-01-11', '2027-02-25', 'm'),
 ('Mekanik', 'Direksiyon, fren (MC2 ünitesi), aktarma montajı', '2027-02-01', '2027-02-28', 'm'), ('Mekanik', 'Karbon kabuk (Konya) ve sensör tacı', '2027-01-15', '2027-03-31', 'm'),
 ('Elektronik', 'Batarya montajı, BMS, güç dağıtımı', '2027-01-10', '2027-02-28', 'e'), ('Elektronik', 'SEM-G4 prototip üretimi ve tezgâh testi', '2027-01-05', '2027-03-05', 'e'),
 ('Elektronik', 'Kontrol kartları, CAN, kablo demeti', '2027-02-01', '2027-03-31', 'e'), ('Yazılım', 'Simülasyonda algılama-planlama döngüsü', '2026-12-01', '2027-03-15', 'y'),
 ('Yazılım', 'Veri seti toplama ve model eğitimi', '2026-12-15', '2027-04-30', 'y'), ('Yazılım', 'Pist haritası ve lokalizasyon', '2027-03-15', '2027-05-15', 'y'),
 ('Test', 'Alt sistem testleri (fren, direksiyon, güç)', '2027-03-01', '2027-04-15', 't'), ('Test', 'Araç üzerinde otonom görev testleri', '2027-04-15', '2027-07-15', 't'),
 ('Test', 'Test videosu çekimi (prova + asıl)', '2027-06-01', '2027-07-20', 't'), ('Rapor', 'TYF', '2026-12-01', '2027-02-15', 'r'), ('Rapor', 'KTR', '2027-03-01', '2027-05-31', 'r')]
cc = {'m': NAVY, 'e': '#d9480f', 'y': BLUE, 't': '#2b8a3e', 'r': GOLD}
fig, ax = plt.subplots(figsize=(9.2, 5.0))
for i, (g, ad, a, b, k) in enumerate(gor[::-1]):
    a, b = dt.date.fromisoformat(a), dt.date.fromisoformat(b)
    ax.barh(i, (b - a).days, left=matplotlib.dates.date2num(a), color=cc[k], height=.6)
ax.set_yticks(range(len(gor))); ax.set_yticklabels([f'{g[1]}' for g in gor[::-1]], fontsize=8.5)
ax.xaxis_date(); ax.xaxis.set_major_formatter(matplotlib.dates.DateFormatter('%b %y')); ax.xaxis.set_major_locator(matplotlib.dates.MonthLocator())
ax.tick_params(axis='x', labelsize=8.5); ax.grid(axis='x', alpha=.3)
ax.axvline(matplotlib.dates.date2num(dt.date(2026, 12, 21)), color='#e03131', ls='--', lw=1); ax.text(matplotlib.dates.date2num(dt.date(2026, 12, 23)), len(gor) - .6, 'bugün', color='#e03131', fontsize=8)
from matplotlib.patches import Patch
ax.legend(handles=[Patch(color=cc[k], label=l) for k, l in [('m', 'Mekanik'), ('e', 'Elektronik'), ('y', 'Yazılım'), ('t', 'Test'), ('r', 'Rapor')]], fontsize=8, loc='lower right', ncol=5)
ax.set_title('Proje zaman akış çizelgesi, Aralık 2026 – Temmuz 2027 (yarışma takvimi açıklanınca güncellenecek)', fontsize=10)
for kod, gun in (('G2', (2027, 1, 4)), ('G3', (2027, 2, 28)), ('G4', (2027, 3, 14)), ('G5', (2027, 3, 31)), ('G6', (2027, 4, 30)), ('G7', (2027, 5, 10))):   # kalite kapıları (sezon planı)
    xg = matplotlib.dates.date2num(dt.date(*gun)); ax.axvline(xg, color='#868e96', ls=':', lw=.8); ax.text(xg, -0.9, kod, ha='center', fontsize=7.5, color='#495057')
fig.tight_layout(); fig.savefig(os.path.join(OUT, 'gantt.png'), dpi=220); plt.close(fig)

# 8) Güvenlik katmanları
dot('guvenlik', f'''digraph G {{ {COMMON} rankdir=TB; nodesep=0.2; ranksep=0.35; node [fontsize=10, width=6.5];
 a [label="Katman 1 · Fiziksel: iç / dış acil durdurma ve UMS alıcısı → K1 bobin zinciri (NC seri, mantık devresi yok)", fillcolor="#ffe3e3", color="#e03131"];
 b [label="Katman 2 · Sürücü önceliği: fren pedalı (MC1 rijit), gaz pedalı ve el düzenekleri otonom durumu bitirir", fillcolor="#fbf3e2", color="{GOLD}"];
 c [label="Katman 3 · Gömülü: SEM-G4 donanım aşırı akım kesmesi, 200 ms haberleşme bekçisi; kartlarda CAN zaman aşımı"];
 d [label="Katman 4 · Yazılım: sağlık izleyici, veri sınır kontrolleri, TTC; hata → GÜVENLİ DURUŞ"];
 e [label="Katman 5 · Operasyonel: test öncesi kontrol listesi, kapalı alan, gözlemci, hız sınırlı ilk denemeler"];
 a -> b -> c -> d -> e [style=invis];
}}''')
print('ok', sorted(os.listdir(OUT)))
