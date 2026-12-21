# TYF ve KTR için ortak veri ve docx yardımcıları
import copy
from docx.shared import Pt, Cm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

ARAC = [  # TYF/KTR genel özellikler (21 Ara 2026: V12 CAD ölçümü, out/mesh_kural_v12.json)
 ('Araç Uzunluğu', 'cm', '324 (karbon fiber kabuk dahil)'),
 ('Araç Genişliği', 'cm', '122,2 (aynalar hariç)'),
 ('Araç Yüksekliği', 'cm', '121 (LiDAR dahil)'),
 ('Ön Tekerlekler Arası Açıklık', 'cm', '108 (iz genişliği)'),
 ('Arka Tekerlekler Arası Açıklık', 'cm', '108 (iz genişliği)'),
]

def fmt_tl(x):
    return f'{x:,.0f}'.replace(',', '.') + ' TL'

MEKANIK = [  # bileşen, üretici, model, özellik, fiyat(TL|str)
 ('Şasi', 'Takım tasarımı ve üretimi', 'Vaccino V12 uzay kafes (şase v4)', 'Ø30×2 mm EN AW-6061-T6, TIG kaynak; 25,65 kg; burulma rijitliği 706 N·m/° (FEM); sökülebilir bagaj borusu', 24000),
 ('Süspansiyon', 'DNM / takım üretimi', 'RCP2S 190×51 coilover (550 lb/in); çift salıncak', 'Dört köşe çift salıncak, E355 çelik boru, SKF GE 10 E; hareket oranı 0,30 / 0,34, sürüş frekansı ≈ 2,1 Hz', 16000),
 ('Göbek ve porya', 'Takım tasarımı, CNC fason', 'Vaccino porya Rev G', '7075-T651 porya ve kollu merkez, 42CrMo4 göbek flanşı ve disk taşıyıcı, DAC35720033 rulman; porya FEA SF 3,38', 38000),
 ('Direksiyon mekanizması', 'Kaz Technologies + takım üretimi', 'Kaz FSAE kremayeri, tek kardanlı kolon', '±40,3 mm strok, teker 20,8° / 19,9°, dönüş yarıçapı 5,88 m; Ø320 simit', 7500),
 ('Direksiyon aktüatörü', 'ECUS (envanter) + kavrama', 'NEMA 23 step motor + elektromanyetik kavrama', 'Kavrama enerjisizken açık: arızada ve müdahalede sürücü direksiyonu serbestçe kullanır', 4500),
 ('Fren sistemi', 'Wilwood + takım', 'PS-1 kaliper ×4, 7" disk ×4, 260-14957 ana merkez ×2', 'Pedal ana merkezi (rijit, 5,5:1) + motorlu ikinci ana merkez, mekik valfler, arka oransal valf; 0,8 g için pedal 292 N', 14000),
 ('Motor ve diferansiyel', 'Satıcı (tedarik)', '48 V 1000 W fırçasız, entegre diferansiyel', 'Çıkış 450 d/dk, 7,5 kg; kardanlı iki yarım aks, Ø28 kamalı göbek', 11000),
 ('Yarım akslar', 'Takım tasarımı, fason torna', 'P4–P13 aks seti', '42CrMo4 +QT mil ve kovanlar, DIN 808 iğneli kardan mafsal 20/42/82, kayar kamalı ara mil; en çok 4,5°', 6500),
 ('Teker ve lastik', 'Michelin / hazır jant', '95/80 R16, 16×2,15 jant', 'Düşük yuvarlanma dirençli lastik', 18000),
 ('Koltuk ve kemer', 'Hazır ürün (seçim sürüyor) + hazır kemer', 'Yarış tipi koltuk, FIA 8853-2016 5 noktalı kemer', '6 mm + 3 mm takviyeli kaynaklı kemer kulakları; kask boşluğu ≥ 94 mm', 8000),
 ('Dış kabuk', 'Takım tasarımı, Konya’da kalıp ve üretim', 'Karbon fiber GT kabuk + PC camlar', 'Çok parçalı, sandviç ≈ 30,5 kg; kapı, bagaj, sensör tacı dahil', 15000),
]
ELEKTRONIK = [
 ('Ana bilgisayar', 'NVIDIA', 'Jetson AGX Orin 64 GB', '275 TOPS, 12 çekirdekli ARM, Ubuntu 22.04 + ROS 2 Humble; 12 V, 30 W güç modu', 95000),
 ('Motor sürücü', 'Takım tasarımı (SEM-G4)', 'SEM-G4 rev 0.2', '48 V / 1 kW FOC, STM32G474, 6 × 100 V MOSFET; UART + CAN, sürüş kaydı', 9500),
 ('Kontrol kartları', 'Takım tasarımı', 'STM32F103CBT6 × 3', 'Araç (gaz), fren ve direksiyon kartları; CAN 500 kbit/s', 4500),
 ('Batarya', 'HDA Power hücre + takım montajı', '15s3p 32700 LiFePO4', '48 V nominal, 18 Ah, 864 Wh; çelik tepsi, saydam PC kutu', 12000),
 ('BMS', 'Tedarik (seçim sürüyor)', '15s LFP BMS', 'Hücre gerilimi, akım ve sıcaklık koruması; paket içinde', 3000),
 ('DC-DC dönüştürücü', 'Tedarik (seçim sürüyor)', '48→12 V ≥ 200 W ve 48→24 V (fren ünitesi)', '36–60 V giriş; bilgisayar, sensör ve aktüatör beslemesi', 5000),
 ('Güç dağıtımı ve acil durdurma', 'Tedarik + envanter', 'NO DC kontaktör, F1 40 A + 8 sigorta', 'Acil durdurma ve UMS kontakları bobin zincirinde seri; butonlar envanter', 5000),
 ('Fren aktüatörü', 'Takım tasarımı ünite + tedarik', '57BLDC 24 V 200 W + SFU1605 bilyalı vida + HTD-3M kayış', 'İkinci ana merkezi iter; 1,45 kN sürekli, ≈ 4,3 kN tepe, ≈ 125 mm/s (hesap); basınç geri beslemeli kapalı çevrim', 9000),
 ('Sürücü ekranı', 'Nextion', 'NX8048P070 (7")', '800×480; hız, enerji, otonom durum, hata sayfaları', 'Envanter'),
 ('Haberleşme donanımı', 'Tedarik', 'USB-CAN arayüzü, gigabit ağ anahtarı', 'Jetson–CAN omurgası, LiDAR Ethernet', 3000),
 ('Otonom lambası ve arayüz röleleri', 'Tedarik', 'Turuncu LED lamba, NO röle kartı', 'Otonom durumu dışarıya bildirir', 1500),
]
SENSOR = [
 ('LiDAR', 'Hesai', 'JT128', '128 kanal, 360° yatay, çok geniş dikey görüş; Ethernet, ROS 2 sürücüsü', 60000),
 ('Stereo kamera', 'Stereolabs', 'ZED 2i', '2 × 1080p, derinlik 0,3–20 m, 110° yatay; dahili IMU; ilk testler envanterdeki ZED 2 ile', 25000),
 ('GNSS', 'u-blox', 'ZED-F9P (RTK)', 'Çok bantlı GNSS, RTK düzeltmesiyle santimetre seviyesinde konum', 12000),
 ('IMU', 'CEVA', 'BNO085', '9 eksen, donanım füzyonlu yönelim; 100 Hz', 'Envanter'),
 ('Direksiyon açı enkoderi', 'ams', 'AS5048A', '14 bit mutlak açı, SPI; kolon üzerinde', 'Envanter'),
 ('Ultrasonik sensör × 6', 'JSN', 'JSN-SR04T', 'Su geçirmez, 25–450 cm; park ve yakın alan', 'Envanter'),
 ('Fren basınç sensörü × 2', 'Tedarik', '0–100 bar, 0,5–4,5 V', 'Ön ve arka devre; otonom fren kapalı çevrimi', 2400),
 ('Pedal sensörleri', 'Tedarik', 'Hall açı sensörü + potansiyometre', 'Gaz ve fren pedalı; sürücü müdahalesinin algılanması', 800),
 ('Motor hall sensörleri', 'Motorla birlikte', '3 hall + NTC', 'SEM-G4 üzerinden hız ve odometri', 'Motorla'),
]
ALGORITMA = [
 ('YOLO (v8/11) + TensorRT', 'Trafik tabelası, trafik ışığı, yaya, araç ve koni tespiti; Jetson üzerinde FP16, hedef ≥ 20 FPS. Takımın kendi veri setiyle ince ayar.'),
 ('Şerit segmentasyonu + kuşbakışı polinom', 'Hafif bir segmentasyon ağı şerit piksellerini çıkarır; kuşbakışı dönüşümden sonra 2. derece polinom ile şerit merkezi ve eğrilik hesaplanır. OpenCV tabanlı yöntem yedek olarak tutulur.'),
 ('Patchwork++ zemin ayrıştırma', 'LiDAR nokta bulutunda zemini ayırır; eğimli yolda da kararlıdır, engel tespitinde yanlış pozitifleri azaltır.'),
 ('Öklid kümeleme + Kalman/Macar takip', 'Zemin dışı noktalar nesnelere ayrılır, kareler arası eşlenir; nesnenin hızına göre dinamik/statik ayrımı yapılır.'),
 ('Kamera–LiDAR füzyonu', 'YOLO kutuları LiDAR kümelerine izdüşümle eşlenir; nesnenin sınıfı kameradan, konumu LiDAR’dan alınır.'),
 ('FAST-LIO2 + NDT', 'Pist haritası LiDAR-IMU odometrisiyle önceden çıkarılır; sürüşte NDT harita eşleme konum verir.'),
 ('EKF (robot_localization)', 'NDT, RTK GNSS, IMU, teker ve direksiyon odometrisini birleştirir; bir kaynak kesilse de konum sürer.'),
 ('Lanelet2 + A*', 'Şerit ağı ve görev noktaları (durak, park) üzerinde global rota.'),
 ('Hiyerarşik sonlu durum makinesi', 'Şerit takibi, kavşak/ışık, durak, park, engel kaçınma, slalom ve güvenli duruş durumları arasında geçiş.'),
 ('Frenet kafes planlayıcı / Hybrid A*', 'Engel ve slalom için çarpışmasız yerel yörünge; park manevrası için Hybrid A*.'),
 ('Pure Pursuit / MPC + PID', 'Yanal kontrol Pure Pursuit (yüksek hızda MPC); boyuna kontrol PID + ileri besleme, fren basınç kontrolü kartta PI.'),
 ('TTC + sağlık izleyici', 'Çarpışma süresi eşiğinde yavaşlama/duruş; sensör yayın hızı, veri sınırı ve zaman aşımı kontrolü ile güvenli duruş.'),
]
OZGUN = [
 ('Şasi ve süspansiyon', 'Hazır platform yerine kendi tasarımımız: alüminyum uzay kafes, dört köşe çift salıncak; FEM, kinematik ve 597 parçalık tam araç çakışma kontrolleriyle doğrulandı.'),
 ('SEM-G4 motor sürücü', 'Takımın tasarladığı 48 V/1 kW FOC sürücü: donanım aşırı akım kesmesi, haberleşme bekçisi, enerji kaydı; simülasyonda 41/41 kontrol geçti.'),
 ('Brake-by-wire', 'İki ana merkezli fren: pedal hattı rijit kalır; otonom fren, takımın tasarladığı fırçasız motorlu bilyalı vida ünitesinin ittiği ikinci ana merkezden mekik valfle devreye girer.'),
 ('Steer-by-wire', 'Step motor kolona kavramayla bağlanır; enerji kesilince kavrama açılır ve direksiyon tamamen mekanik kalır.'),
 ('Throttle-by-wire', 'Pedal sinyali ve otonom komut kontrol kartında birleşir; SEM-G4’e dijital tork komutu gider, analog pedal taklidi yoktur.'),
 ('Göbek ve porya', 'CNC ile işlenen 7075/42CrMo4 göbek grubu; katı model FEA ile boyutlandırıldı.'),
 ('Kontrol kartları ve CAN sözlüğü', 'Üç STM32 kartı ve takımın tanımladığı CAN mesaj seti; her kartta zaman aşımında güvenli duruma geçiş.'),
 ('Sürücü arayüzü', '7" Nextion üzerinde takımın tasarladığı sürüş, enerji, sistem ve otonom sayfaları.'),
 ('Simülasyon modeli', 'CAD montajından üretilen MuJoCo ve ROS 2 (URDF/RViz) araç modeli; süspansiyon, Ackermann ve fren dahil.'),
 ('Otonom yazılım', 'ROS 2 üzerinde algılama, lokalizasyon, planlama ve kontrol katmanları takım tarafından geliştirilir.'),
]
GOREV = [
 ('Trafik İşaretleri Tanınması', 'ZED 2i görüntüsünde YOLO tabelayı sınıflandırır; LiDAR/derinlikle mesafesi bulunur, en az 3 ardışık karede doğrulanan tabela durum makinesine iletilir (hız sınırı, dur, durak, park, yön).'),
 ('Trafik Işıkları', 'YOLO ışık kutusunu ve rengini verir; kırmızı/sarıda araç durma çizgisine göre hız profiliyle yavaşlayıp durur, yeşilde devam eder.'),
 ('Şerit Takibi', 'Şerit segmentasyonu ile şerit merkezi ve eğrilik çıkarılır; harita şeridiyle birleştirilen referans Pure Pursuit/MPC ile izlenir. Şerit kaybolursa harita şeridi kullanılır, o da yoksa güvenli duruş.'),
 ('Dinamik Engel Tespiti', 'LiDAR kümeleri Kalman ile takip edilir, hız > 0,3 m/s olan nesne dinamik sayılır; yaya ise kameradan doğrulanır. TTC eşiğine göre yavaşlama veya tam duruş, engel kalkınca devam.'),
 ('Statik Engel Tespiti', 'Şeritteki hareketsiz kümeler haritaya maliyet olarak işlenir; karşı şerit boşsa Frenet planlayıcı şerit değiştirerek geçer.'),
 ('Yolcu İndirme/Bindirme', 'Durak tabelası ve haritadaki durak noktası birlikte doğrulanır; araç durağa yanaşır, şartnamedeki süre kadar bekler ve ayrılır.'),
 ('Park Etme', 'Park alanı haritadan, boşluk LiDAR ve ultrasoniklerle doğrulanır; Hybrid A* ile park yörüngesi üretilir, düşük hızda izlenir.'),
 ('Algı Sistemleri', 'Çatıda 360° LiDAR ve stereo kamera, gövdede ultrasonikler; sensörler fabrika ve takım kalibrasyonuyla ortak çerçevede birleştirilir.'),
 ('Kontrol', 'Jetson 20 Hz’de gaz, fren basıncı ve direksiyon açısı hedefini CAN’e yazar; kartlar 50 Hz’de aktüatörleri kapalı çevrimle sürer.'),
 ('Rota Planlama', 'Lanelet2 şerit ağında görev noktalarından geçen en kısa rota A* ile bulunur.'),
 ('Davranış Planlama', 'Hiyerarşik durum makinesi algı ve rota bilgisinden aktif görevi seçer (şerit, kavşak, durak, park, engel, slalom).'),
 ('Lokalizasyon', 'Önceden çıkarılan LiDAR haritasında NDT eşleme; EKF ile RTK GNSS, IMU ve teker odometrisi birleştirilir.'),
 ('Karar verme', 'Durum makinesi kurallar ve TTC ile karar verir; belirsizlikte (düşük güven, sensör hatası) her zaman yavaşlama/duruş seçilir.'),
 ('Slalom Manevrası', 'Koniler LiDAR kümeleri + YOLO ile bulunur; koni çiftlerinin orta noktalarından geçen yumuşak yörünge Frenet planlayıcıyla üretilir.'),
]

def set_cell(cell, text, size=9, bold=False, align=None, font=None, color=None):
    for p in cell.paragraphs[1:]:
        p._p.getparent().remove(p._p)
    p = cell.paragraphs[0]
    for r in list(p.runs):
        r._r.getparent().remove(r._r)
    run = p.add_run(str(text))
    run.font.size = Pt(size); run.bold = bold
    if font:
        run.font.name = font; run._r.get_or_add_rPr().get_or_add_rFonts().set(qn('w:eastAsia'), font)
    if color: run.font.color.rgb = RGBColor.from_string(color)
    if align is not None: p.alignment = align
    pf = p.paragraph_format; pf.space_before = Pt(1); pf.space_after = Pt(1)
    return p

def uniq_cells(row):
    out, seen = [], set()
    for c in row.cells:
        if id(c._tc) in seen: continue
        seen.add(id(c._tc)); out.append(c)
    return out
