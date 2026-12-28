# Salıncaklar Rev F (28 Aralık 2026) – İMALAT ONAYLI (kaptan, 28 Aralık 2026)
**BEKLEYEN PARÇA: `K1`, `K2` (amortisör kulakları).** Satıcılar amortisör burcunu 24 × 8 mm yazıyor, çizimde aralık 23 ve cıvata M10. Amortisör elde ölçülmeden bu iki parça kesilmez, kaynatılmaz. Kalan her şey yapılabilir.

Eski ön (VCN-v11-210/220) ve arka (VCN-v12-230/240) salıncak paftaları **geçersizdir**. Bağlantı noktaları değişmedi.

| Dosya | Ne için |
|---|---|
| `Salincak_RevF_paftalari.pdf` | 4 kol + torna parçaları + sac parçalar (6 sayfa, A3). Mastar koordinatları içinde |
| `Boru_ucu_sablonlari_1e1_A4.pdf` | Boru uçlarını kesmek için sarılan kâğıt şablon. %100 yazdır, 100 mm çizgisini ölç |
| `STEP/kaynakli`, `STEP/parca`, `DXF` | Bitmiş kollar (sol, sağ), tek tek parçalar (sol), lazer konturları |

## Malzeme (araç başına, 8 kol; boruya uç başına pay eklendi, fire hariç)
| Malzeme | En az | Nerede |
|---|---|---|
| Ø25×3,5 E355+N boru | 1,9 m | alt kol bacakları, arka bağ borusu |
| Ø30×2,5 E355+N boru | 0,8 m | alt kolda kovan (iç Ø25: bacağa geçer) |
| Ø20×2 E355+N boru | 1,8 m | üst kol bacakları, ön bağ borusu, arka payanda |
| Ø27/Ø30 S355J2 çubuk | 8 × 20 + 8 × 36 (Ø27), 8 × 36 (Ø30) | rotil ve pivot yuvaları |
| Ø25 ve Ø20 S355J2 çubuk | 8'er uç tapası | torna |
| S355J2 sac 8 / 6 / 3 mm | küçük parçalar | taban plakası / kulak / takviye |
| GE 10 E + 2 × DIN 472-19×1 | 24 yatak, 48 segman | 8 kol × 3 |
| M10×55 imbus 10.9 + nyloc | 4 | amortisör alt |

## Dikkat
1. **Kulak kaynağı uçta kulağın çevresini dönmeli.** Dönmezse köşede emniyet 1,7–1,9'a iner.
2. Ø19 yuvalar kaynaktan sonra H7'ye raybalanır. Yuva kaynakta çeker.
3. Amortisör alt cıvatasının başı imbus olmalı; altıgen baş taban plakasına değer.
4. Kaynak mastarı şart: pivot eşeksenliliği Ø0,1.
5. Kovan bacağa kaynaktan önce geçer ve pivot ucu şablondan 3 mm kısa kesilir; yoksa bacağın pivot kaynağı kovanın altında kalır. Boruların birbirine geçtiğini satın alırken dene.
6. Boru akma değeri 3.1 sertifikada ≥355 MPa olmalı. **Önce bir arka alt kol yapın**, ölçün, penetrantla bakın; sonra diğerlerine geçin.

## Hesap (3 g çukur + 0,8 g fren; 3 g + 1,2 g yanal; 1 g fren) [Hesap]
Ön alt 136 MPa (2,6), arka alt 176 MPa (2,0), ön üst 29 MPa (12), arka üst 15 MPa (23); akma 355 MPa [malzeme sertifikasıyla teyit]. İç yataklar serbest döner alındı. Yorulma, kaynak kalitesi ve kaldırıma çarpma hesaplanmadı.
Hareket taraması: ±40 mm × tam direksiyon, çakışma 0. En dar yer alt kol–fren diski: ±25 mm'de ön 1,3, arka 1,8 mm.
