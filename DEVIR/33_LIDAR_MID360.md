# 33 – LiDAR: Livox Mid-360 uygun mu? (30 Aralık 2026)
Danışman hoca sordu; kaptan araştırma istedi. **Sonuç: olur, düz montaj yapılmazsa. Sipariş yok, seçim kaptanın.** KTR/TYF'de yazan model hâlâ Hesai JT128.

| | Mid-360 (S) [Ürün, livoxtech.com] | JT128 [Ürün, Hesai kılavuzu] |
|---|---|---|
| Menzil, %10 yansıtma | 40 m | 40 m |
| Dikey görüş | −7…+52° | −4,4…+90° |
| Nokta/s | 200.000 | 1.152.000 |
| Besleme, güç, kütle | 9–27 V, 6,5 W, 265 g, IP67 | < 250 g |
| Fiyat (KDV/gümrük hariç) | 605 € (Kraus) | 1.129 € (Sensor Partners, JT128-S1, arama özeti) |

[Hesap] Çatıda (1,25 m) düz: yer ancak 10,2 m'den, 0,5 m koni 6,1 m'den görünür (JT128 düz: 16,2 / 9,7 m). 20° öne eğik, 1,2 m: önde yer 2,4 m'den; arkada alt sınır +13°. **KTR'deki çatı montajı JT128 için de düz yapılamaz.**
Kare başına nokta (10 Hz, eşit dağılım varsayımı): koni 0,3×0,5 10 m'de 2,6 (JT128 12,8); yaya 20 m'de 7,4 (36). Koni için 3–5 kare biriktirme + ZED gerekir. Durma: 20 km/s 5,9 m, 45 km/s 22,2 m (0,5 s + 0,5 g).
Kural: Robotaksi 2026 sensör sınırı koymuyor; KTR'de yazmayan sensör simülasyonda yasak → değişirse KTR düzeltilecek. SEM Bölüm IV: sensör için azami boyut aşılabilir.
Açık: Kraus Türkiye'ye gönderim ve gümrük; bağlantı kablosu ayrı (69 € net); braket (20° öne eğik) ve ikinci (arka) sensör yeri.

## Ek (31 Ara): RoboSense Airy 96
Kaptan sordu. **Teknik olarak olur, bu fiyata önerilmez.** [Ürün, quadruped.de md. 1172; robosense wiki] Yatay 360°, dikey **0…90°** (yatayın altını görmez), %10'da 30 m (en çok 60), 856.320 nokta/s, 9–32 V, 8 W, 210 g, IP67, IMU dahil. 1.259,66 € net; stok yok, 15.01.2027 bekleniyor, teslim 42–46 iş günü; kablo ve adaptör dahil. RoboSense mağazası 999 $ (vergi dahil diyor, varyant ve Türkiye belirsiz).
[Hesap] Düz montajda yer hiç görünmez; 20° eğik 3,3 m'den, 30° eğik 2,1 m'den. Koni 10 m'de kare başına 10,3 nokta (Mid-360 2,6; JT128 12,8).
JT128 aynı sınıfta daha ucuz, menzili daha uzun, noktası daha çok. Yazılım: rslidar_sdk zaman damgası ve IMU birimi FAST-LIO2 için düzeltme istiyor [topluluk raporları, GitHub].
Sıra: Mid-360 (bütçe) → JT128 (yoğun nokta) → Airy.

## Ek (31 Ara 2): JT128 Almanya'da nereden alınır
Kaptan "Almanya'da bulamadık" dedi; satıcı sayfaları okundu [Beyan: stok satıcının sayfasından, telefonla teyit edilmedi].
- **Handelshaus Kraus (Geretsried):** 1.100 € net / 1.309 € KDV dahil, "Auf Lager", 48 saatte kargo, Almanya içi 2–3 iş günü, kargo 25 €'dan. Kablo çıkışı alttan veya yandan iki sürüm. Kutu içeriği, bireysel satış ve Türkiye yazmıyor. livoxtech.de buraya yönleniyor.
- **OpenELAB (Garching):** adaptör + kablo dahil, yalnız Almanya'ya gönderir; stok belirsiz, 6 Ocak'a kadar kargo yok. Fiyat arama özetinde 1.199–1.239 €.
- **Sachtleben (Mucheln):** Alman stoku diyor, fiyat teklifle, ticari müşteri.
- quadruped.de: normal JT128 sayfası 404, UAV sürümü tükenmiş (kaptanın bulamamasını açıklayabilir).
Muadil: Livox Mid-360S (Kraus Mid-360 605 €; quadruped.de Mid360S "sofort verfügbar", fiyat sorulur). RoboSense E1R 999 € net, hemen var, ama 120°×90° (360° değil), 260 bin nokta/s, %10'da ≈30 m.

**Kraus düzeltme (31 Ara 5)** [Beyan: sitenin künyesi ve satış şartları, Aralık 2026]: Gebrüder Kraus GbR, Mozartweg 2, 82538 Geretsried; +49 8171 31550. **Yalnız işletmelere satar, bireysel satış yok** (şartlar § 1). **Türkiye'ye gönderir:** 55 € net; mal değeri 1.000 € net ve üstünde +99 € net gümrük işlemi; peşin ödeme; vergi ve gümrük alıcıda (DAP). JT128: 1.100 + 55 + 99 = 1.254 € net + Türkiye vergileri [Hesap]. Elden teslim ve depo adresi yazmıyor.
