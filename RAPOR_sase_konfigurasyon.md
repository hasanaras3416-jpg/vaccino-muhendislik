# Vaccino şase v3.1 — TEMEL ve B PAKETİ karşılaştırması (karar dokümanı)
> **v3.2 güncellemesi (2 Ara 2026):** kapı için D6 kaldırıldı, D16 eklendi (RAPOR_v32_kapi_ic_sim.md).
> Yeni değerler: TEMEL 23,7 kg / **385 N·m/° (roll ×2,1)**; B PAKETİ 25,1 kg / **591 N·m/° (roll ×3,25)**.
> D6 kalkınca TEMEL'in burulması yetersiz kaldı → **B paketi artık gerekli.** Aşağıdaki tablo v3.1 değerleridir.
Tarih: 1 Aralık 2026 · Ø30×2 Al 6061-T6 · Dingil mesafesi 2000, iz 1010/1010
Renkler (görseller): gri = 27 Kas çiziminden kalan · turuncu = v3.1 eklemeleri · mavi = koltuk rayları · **yeşil = B paketi**

## B paketinde ne var?
| Kod | Boru | Yeri | Ne işe yarar |
|---|---|---|---|
| D5 | 2 adet kuyruk yan çaprazı | (2565,0)→(2800,300), z=±250 | Kuyruğun yan yüzünü üçgenler (akü/diferansiyel bölgesi) |
| D10b | Burun tabanı arka göz X'i | x 525–770, taban (y=0) | Ayak/pedal bölgesinin tabanını üçgenler; pedal kutusu ve taban sacı için taşıyıcı |
| D13 | Çatı ön yarı X'i | ön halka → çatı yan rayı ortası | Çatıyı kapalı kutu yapar; ADC turuncu lambası için düğüm |
Toplam 6 fiziksel boru, ≈12 kaynaklı uç + 2 X kesişimi.

## Sayısal karşılaştırma [Ölçüm: aynı FEM ve yük durumları]
| Ölçüt | **TEMEL** | **B PAKETİ** | Fark |
|---|---|---|---|
| Şase kütlesi (borular, kaynaksız) | **25,1 kg** | 26,6 kg | +1,4 kg (+%5,7) |
| Araç toplamına etkisi (216 kg) | — | +%0,7 | tüketimde ≈ +%0,5 |
| **Burulma rijitliği** | 487 N·m/° | **669 N·m/°** | **+%37** |
| 500 N·m'de burulma açısı | 1,03° | 0,75° | |
| Burulma / yay roll rijitliği (194 N·m/°) | 2,5 × | **3,45 ×** | öneri ≥3 × |
| Eğilme rijitliği (koltuk) | 346 N/mm | 353 N/mm | ≈ aynı |
| Koltuk çökmesi, tam araç 1g | 3,06 mm | 2,97 mm | ≈ aynı |
| Tam araç 1g / fren / viraj SF | 3,46 / 3,44 / 3,30 | 3,47 / 3,42 / 3,28 | aynı |
| Tam araç 3g çukur SF | 1,15 | 1,16 | aynı |
| Madde 26d 700 N, en düşük SF | **1,80** | 1,31 (köşebentle ≈≥1,5) | Temel daha iyi |
| 700 N'de en büyük çökme | 8,1 mm | **5,8 mm** | B daha rijit |
| Çeki kancası SF (Madde 46j) | 5,56 | 5,56 | aynı |
| Kask boşluğu (Madde 26b, en kötü koltuk durumu) | **146 mm** | 128 mm | ikisi de ≥50 ✓ |
| Fiziksel boru adedi | 103 | 109 | +6 |
| Dayanım ve şartname | **tümü geçer** | **tümü geçer** | |

## Avantaj / dezavantaj
### TEMEL
**Avantajlar**
- 1,4 kg hafif. Mileage'da küçük ama bedava bir kazanç.
- Daha az boru ve kaynak (−6 boru, ≈−14 kaynak noktası) → daha az işçilik, daha az kaynak çarpılması.
- Çatıda düğüm olmadığı için 700 N devrilme yükünde daha yüksek pay (1,80), köşebent gerekmez.
- Kask üstü tamamen açık (146 mm), koltuk seçiminde daha fazla serbestlik.

**Dezavantajlar**
- Burulma rijitliği 487 N·m/°: yay roll rijitliğinin yalnız 2,5 katı.
  - Önerilen en az 3 kat; şase de bir yay gibi davranır.
  - Ön/arka yük transferi ayarı (yay, sönüm) beklenenden sapar. Virajda iki dingil arasında ≈0,6° burulma.
- Pedal kutusu ve ayak bölgesi tabanı için x 525–770 arasında taşıyıcı yok.
  - Pedal kutusu için yine 1–2 enine boru gerekecek (+0,3 kg). Gerçek fark ≈1,1 kg'a iner.
  - 1 mm taban sacı ayak bölgesinde daha geniş açıklığa yayılır.
- Kuyruk yan yüzü (akü ve diferansiyelin yanı) üçgenlenmemiş dikdörtgen göz olarak kalır.

### B PAKETİ
**Avantajlar**
- Burulma +%37 (669 N·m/°). Roll rijitliğinin 3,45 katı; süspansiyon hesapta tasarlandığı gibi çalışır.
  - ADC'de direksiyon/şerit takibi ve Mileage'da tekrarlanabilir ayar için daha öngörülebilir araç.
- Pedal/ayak bölgesi tabanı hazır (D10b): pedal kutusu ve ana silindir doğrudan X düğümüne bağlanır.
- Çatı kapalı kutu; 700 N'de çökme 8,1 → 5,8 mm. ADC turuncu lambası için hazır düğüm.
- Kuyruk yan yüzü üçgenlenmiş: akü tepsisi ve diferansiyel kızağının bağlandığı bölge daha rijit.

**Dezavantajlar**
- +1,4 kg.
- +6 boru, ≈+14 kaynak noktası, biraz daha fazla işçilik.
- Çatı yan rayı ortasında (X'in bağlandığı düğüm) 700 N'de SF 1,31.
  - Kural yine sağlanıyor (78 MPa < 103 MPa), ama ≥1,5 hedefi için o 2 düğüme 3 mm yuvarlak uçlu köşebent gerekir.
- Kask üstü boşluğu 146 → 128 mm (hâlâ 2,5 kat pay).

## Geri dönülebilirlik
- B paketi sonradan da eklenebilir. Alüminyum şase zaten kaynaklı (ısıl işlemsiz) hesaplandı.
- Ama **taban sacı, çatı paneli ve gövde kapanmadan önce** eklenmelidir:
  - D10b taban sacının altında kalır.
  - D13 çatının altında.
  - D5 kuyruk gövdesinin içinde.
- Sonradan eklemek, aynı kaynağı fikstür olmadan, hazır yapı üzerinde yapmak demek; çarpılma riski daha yüksek.

## Önerim
**B paketi.**
- 1,4 kg karşılığında burulma rijitliği %37 artıyor ve süspansiyonun dayandığı "şase ≥3 × roll" koşulu sağlanıyor.
- Pedal tabanını zaten ayrıca kurmak gerekeceği için gerçek kütle farkı ≈1,1 kg.
- 700 N düğümü için iki köşebent eklenecek.

**Alternatif yol:** TEMEL ile üret, ama D5/D10b/D13 bağlantı kulaklarını şimdiden kaynat. Üretim sonrası burulma testi ≥450 N·m/° çıkarsa olduğu gibi bırak, düşük çıkarsa sac kapanmadan B paketini ekle.

## Dosyalar
- `export/sase_v31_TEMEL.step` ve `export/sase_v31_B_PAKETI.step`: her boru ayrı gövde
- Görseller: `out/konfig_temel_*.png`, `out/konfig_bpaketi_*.png` (önden-üst, arkadan-üst, alt)
- Hesap: `src/konfig_karsilastir.py`, sonuçlar `out/konfig_karsilastirma.json`
