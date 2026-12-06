# 01 — Proje ve kurallar

## Yarışmalar
1. **Shell Eco-marathon 2027:** Urban Concept (UC) sınıfı, batarya elektrikli araç.
   - **ADC (Autonomous Driving Challenge):** Otonom sürüş görevleri, Bölüm IV.
   - **Mileage:** Verimlilik koşusu; tahrik dışı tüketim de joulemetreden geçer.
2. **TEKNOFEST Robotaksi 2027, Özgün Araç kategorisi:**
   - 2026'da takım bütün raporları geçmiş, son aşamadaki **test videosunda elenmişti**.
   - 2027 için TYF (Teknik Yeterlilik Formu) ve KTR (Kritik Tasarım Raporu) erkenden hazırlandı (`05_ROBOTAKSI_RAPORLARI.md`).

Şartname dosyaları `Vaccino_Belgeler_Girdiler_Gorseller.zip` içinde, `kurallar/` klasöründe:
- `Shell_Eco_Marathon_2027_Bolum_I_Turkce.pdf`: Genel ve teknik kurallar.
- `Shell_Eco_Marathon_2027_Bolum_IV_Otonom_Surus_Turkce.pdf`: Otonom sürüş.

## Tasarımda uyulan maddeler (Bölüm I)
| Madde | Konu | Vaccino'da durum |
|---|---|---|
| 45 | Uzunluk 2200–3500, genişlik 1200–1300, yükseklik 1000–1300, ön iz ≥1000, yerden yükseklik ≥100 mm | v7: 3232 × 1222 × 1210, iz 1080 ✓. Yerden yükseklik şase ~144 mm; kabuk alt kenarı ~119 mm |
| 46 | Gövde tekerleri örtmeli; kapı ≥500×800; sabit tavan; ön cam + silecek; bagaj 500×400×200; köşe yarıçapları ≥50 | Kapılar kabukta ≥500×800. Bagaj şasenin arka bölmesinde (kontrol edildi). Silecek henüz modellenmedi (açık iş) |
| 46j | Çeki kancası | Ön çeki kancası var, SF 5,56 ✓ |
| 26 | Takla koruması; kask ile her boru/panel arasında ≥50 mm (26b); 700 N yükte kalıcı şekil değişimi yok (26d) | Kask boşluğu v4'te 115 mm ✓; 700 N en kötü SF 1,70 (v4) ✓ |
| 27 | Sürücü bölmesi ile motor/akü bölmesi arasında bölme | Bölme sacı var |
| 29d | 200 N yük | ✓ |
| 32d | Otonom direksiyon arızada elle sürülebilmeli | Step motor kolona kayış ve elektromanyetik kavramayla bağlı; enerjisizken kavrama açık |
| 37 | Acil durdurma: iç ve dış buton + dead-man, normalde açık kontaktör, araya mantık devresi konmaz | Mimariye işlendi |
| 48b | Teker hiçbir şeye değmemeli | Kontrol edildi, en küçük açıklık 32,9 mm (v3.2) |
| 51 | 4 diskli hidrolik, tek pedal (≥2500 mm²), pedal ana silindiri rijit bağlantıyla sürmeli (kablo yasak), disk ≥3 mm, bisiklet freni yasak, park freni, %20 eğimde durma | Pedal → tandem MC1 (rijit). Otonom fren için motorlu MC2 + mekik valf ("Rev D"). Brake-by-wire 2027'de izinli değil |
| 56–57 | Azami 60 V; ≤1000 Wh; akü tek paket, tek (+) ve (−) çıkış; BMS paket içinde; aksesuar aküsü yok; kesintisiz çelik akü tepsisi | 15s3p LiFePO₄ (en fazla 54,75 V), çelik tepsi şasede |
| IV-412c | Emniyet sürücüsü frene basınca otonom mod kapanmalı | Pedalda potansiyometre + basınç sensörü |

**Dönüş yarıçapı:** Dış teker için ≤6 m hedefi kullanıldı. v5/v7'de kremayer ±48 mm ile 5,65 m.

## Kabul ölçütleri (mühendislik hedefleri, kural değil)
| Ölçüt | Hedef |
|---|---|
| 1 g işletme güvenlik faktörü | ≥2,0 |
| 3 g çukur | SF ≥1,0 |
| Burulma rijitliği | ≥3 × yay roll rijitliği (≈600 N·m/°) |
| Teker–boru açıklığı | ≥25 mm |
| Şase borusu ile kabuk iç yüzü arası hava | ≥5 mm (v7'de en küçüğü 10,2 mm) |

Ölçütlerin kaynağı ve ayrıntısı: `belgeler/RAPOR_sase_analiz.md`.

## Koordinat sistemi (BÜTÜN dosyalarda aynı)
- **X:** Geriye (0 = eski burun referansı; ön dingil x=475, arka dingil x=2475).
- **Y:** Yukarı. 0 = taban borusu ekseni. Zemin y=−164 (v4+; eski belgelerde −159).
- **Z:** Sola.
- Birim: mm. Sağ taraf z → −z aynası.
- Blender stil modelinde dönüşüm: `B(X,Y,Z) = (−X/1000, Z/1000, (Y+164)/1000)` [m].
