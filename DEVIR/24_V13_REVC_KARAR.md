# 24 — V13 Rev C: 1010 mm kabin, V12 kabuğu ve V12 kafesi (27 Ara 2026)
> **27 Ara gece:** Paket Rev D oldu (`export/v13_RevD`); ölçü ve dayanım için önce `DEVIR/25`.
**Kaptan (27 Ara):** "eski çizim çok daha iyiydi … çaprazları eski haline döndür ve gerekirse B planına da geçebiliriz, kabuk giydirilince araba çok biçimsiz duruyor … net bir karar ver … iç içe geçme olmasın … kurt ağzı … hata payımız yok."

## Karar: B planı (kabin dışı 1010 mm). A (1230 mm) ve geniş kabuk eskizi iptal.
Kök neden: 1230 mm taban V12 kabuğuna sığmıyordu; kabuğu genişletmek biçimi bozdu, kafeste de peş peşe değişiklik doğurdu. 1010 mm'de **V12 kabuğu hiç değişmeden** giyilir.

| | A 1230 (27 Ara) | **Rev C 1010** |
|---|---|---|
| V12 kabuğu | sığmıyor | kesişme 0, en dar 12–13 mm (marşpiyel) [Ölçüm, `out/v13/kabuk_uyum.json`] |
| Dış genişlik | kabuk genişletilecekti | ~1215–1219 mm (45b: 1200–1300) |
| Üst şase | 36 boru, 7,1 kg | V12 düğümleri ve bütün çaprazlar: 40 boru, 8,8 kg |
| Burulma [Hesap] | 535 N·m/° | **847** (V12: 706) |
| 3 g en büyük | 110 MPa | 107 MPa (arka yan kiriş; aynı yer katı FEA'da Rev B'de 64) |
| 700 N (26d) | 61 MPa / 3,8 mm | 57,5 MPa / 2,3 mm |
| Sürücüsüz (45h ≤225) | 186,5 / 175,3 kg | **187,5 (monolitik) / 176,3 kg (sandviç)** |

## Ayrıntı değişiklikleri
- Öndeki açık uç ve kaynaklı kapak kalktı: ön dikme (x 10) de 30×50, köşe ve kırılma gönye.
- Ana halka dikmesi tek düz boru; ayak ray ekseninde (z ±490), tepe V12 düğümünde (±505).
- Ön çapraz ayağına 5 mm plaka (160×52): boru 12° yatık, izi 145×41 mm, 30 mm yüze sığmıyordu.
- **Birleşim denetimi** (`araclar/v13_oturma.py`): 204 ucun dış kenarı nokta nokta ölçüldü. İç içe girme 0; en büyük boşluk 0,77 mm. Eski sürümde boru uçları düğümü 14 mm geçtiği için 5 mm'ye varan dudaklar vardı; uzatma 5 mm yapıldı.
- Hareket taraması ±40 mm × tam direksiyon: şase ile çakışma 0.

## Üretim paketi
`export/v13_RevC/` (+ zip). **Eski `KESIM_A_kabin1230` ve `V13_UST_SASE_KESIM` paketleri geçersiz**, depodan kaldırıldı (git geçmişinde durur).

## Açık
- Alt salıncak/amortisör cıvataları V12 boyunda modelde: kulaklar kalınlaştığı için M10×80/85 gerekir. Motor askı kelepçesi x 2385 eninesine 231 mm³ giriyor (V12 parçası; kelepçe bu profile göre yeniden kesilecek).
- Kemer kulakları, koltuk, taban sacı, pedal plakası, çeki kancası yeni tabana uyarlanacak. Kaynak fikstürü ve sırası. Kaynak yorulması hesaplanmadı.
- Rev C ek yeri düğümleri çubuk modelle hesaplandı; katı FEA Rev B kulak düğümlerine aittir (kulaklar aynı).
