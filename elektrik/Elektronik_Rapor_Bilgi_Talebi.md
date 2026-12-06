# Elektronik rapor: ekipten istenen bilgiler

Mekanik rapordaki düzeyde bir elektronik rapor (mimari, ölçülü yerleşim, kablo demeti, kural uyum tablosu, güç bütçesi, malzeme listesi) için gerekenler. Kalın olanlar raporun iskeletini belirliyor; ilk onları rica ediyorum.

## A. Güç tarafı
1. **Hücre datasheet'i** (HDA Power 32700, 6000 mAh): kimya (LFP olduğunu teyit), sürekli ve tepe deşarj akımı, iç direnç, kütle, sıcaklık aralığı.
2. **BMS:** marka/model (ya da fotoğrafı), sürekli/tepe akım, kesme eşikleri, dengeleme akımı, haberleşme (UART/CAN/Bluetooth) var mı, ölçüleri.
3. **Hücre bağlantısı:** nikel şerit kalınlığı ve genişliği (punta mı, lazer mi?), hücre tutucu tipi.
4. **Şarj cihazı:** marka/model, LFP profili (Madde 57d-iii); şarjda yangın önlemi olarak çanta mı kutu mu (Madde 24j).
5. **Ana sigorta / kontaktör:** tercih edilen ürünler varsa (sigorta ~60–80 A ANL/MEGA; kontaktör normalde açık, 12 V veya 48 V bobinli).
6. **DC-DC dönüştürücüler:** 48→12 V ve 48→19 V için ürün tercihi, yoksa ben öneririm.

## B. Motor sürücü (SEM-G4)
7. **Giriş/çıkış listesi:** besleme girişi, 3 faz çıkışı, hall/enkoder girişi, CAN, gaz girişi (analog mı CAN mı), durum LED'leri.
8. **Kart ölçüleri ve konnektör tipleri** (şasedeki 160 × 120 mm kutu doğru mu?); giriş kondansatörü, ön şarj devresi var mı.
9. **Diğer sohbette onaylanan ana değerler:** akım sınırı, PWM frekansı, MOSFET'ler, soğutma.

## C. Kontrol ve haberleşme
10. **CAN mimarisi:** tek hat mı, bit hızı (500 kbit/s önerisi), sonlandırma dirençlerinin yeri, mesaj kimlikleri (taslağı ben de hazırlayabilirim).
11. **STM32F103 kartları:** her birinin kullanacağı giriş/çıkışlar. Örneğin:
    - **#1 gaz:** pedal pot (ADC), sürücüye CAN, dead-man girişi.
    - **#2 fren:** pedal pot + 2 basınç sensörü (ADC), motor H-köprüsü (PWM), stop lambası çıkışı, el emniyet düzenekleri (412f).
    - **#3 direksiyon:** enkoder, STEP/DIR/EN, kavrama rölesi.
12. **Direksiyon step motoru ve sürücüsü:** model, besleme (48 V önerisi), tutma torku; kavrama ürünü.
13. **Fren:** motorlu ana silindir motoru ve vidalı mil tercihi; basınç sensörü (0–100 bar, 0,5–4,5 V); mekik valf ürünü.

## D. Otonom sistem (Bölüm IV)
14. **Bilgisayar kararı:** Jetson AGX Orin 64 GB önerisi uygun mu (dev kit mi, taşıyıcı kart mı?).
15. **Sensör montajı:** LiDAR (Hesai JT128) ve ZED 2i için yer tercihi (çatı X düğümü ya da burun); kablo tipleri (LiDAR arayüz kutusu var mı, Ethernet, PPS/GNSS).
16. **Yarışma donanımı:** ADC turuncu lamba ürünü, organizatör telemetri kutusu ve otonom durum rölesi (412e), iki el emniyet düzeneğinin yeri ve tipi.

## E. Kural ve kontrol belgeleri
17. Organizatöre yazılı soru (fren mekik valfleri ve BMS haberleşme kablosunun paketten çıkışı; 57a-i).
18. Varsa ekibin mevcut şemaları (KiCad/EasyEDA) ve kablo renk/kesit standardı.

**Rapor planı:**
1. Mimari ve kural uyum tablosu (Madde 24, 31, 32, 37, 56, 57, 66; Bölüm IV 410–413).
2. Güç bütçesi ve enerji (tur başına Wh).
3. Bileşen yerleşimi (ölçülü, şase koordinatında).
4. Kablo demeti: güzergâh, kesit, uzunluk, konnektör, sigorta tablosu.
5. CAN mesaj sözlüğü.
6. Test ve devreye alma listesi.
