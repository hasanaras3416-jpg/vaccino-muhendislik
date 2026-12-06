# Vaccino minyatür: baskı notu

| Dosya | Boyut (U × G × Y) | Hacim | PLA |
|---|---|---|---|
| `vaccino_minyatur_1-20.stl` | 142,8 × 62,8 × 55,2 mm (avuç içi) | 38 cm³ | yaklaşık 47 g |
| `vaccino_minyatur_1-15.stl` | 190,3 × 83,7 × 73,8 mm (masa üstü) | 89 cm³ | yaklaşık 111 g |

Model tek ve kapalı (manifold) gövde; ayrı parça yok.

**İçerik:**
- v3.1 şase borularının tamamı ve 1 mm taban plakası;
- 4 köşede çift salıncak, dikme, rot ve coilover;
- tekerlekler (jant çanağı ve göbek kapağıyla);
- motor ve diferansiyel, akslar, akü kutusu;
- koltuk, direksiyon ve sürücü.

**İlk baskıdan farklar (kopma çözümü):**
- Bütün borular baskıda en az Ø2,2 mm. Şase boruları 1:20 ölçekte Ø2,4 mm.
- Her boru düğümünde dolu bir küre var; kopmalar genelde boru uçlarında olur.
- Dolu taban plakası bütün şaseyi tek parça gibi taşır.

**Önerilen ayarlar (FDM, PLA veya PETG):**
- Nozul 0,4 mm, katman 0,12–0,16 mm, duvar 3 çevre; ince borular böylece tamamen dolu basılır.
- Dolgu %20.
- Yön: dört tekerlek tablada. Tekerlek altları 0,4 mm düzlendi.
- Destek: "ağaç" (tree), yalnız tablaya temas eden. Destek arayüzü boşluğu 0,2 mm.
  - Destek isteyen yerler: taban plakasının altı, çatı ve halkalar.
- Kenar (brim) 3–4 mm. Tekerlek temas yüzeyleri küçük olduğu için gerekli.
- Destekleri çıkarırken önce çatı ve halkaları, en son taban altını alın. Gövdeyi taban plakasından tutun.

**Reçine yazıcı varsa en iyi sonucu o verir.** 1:20 ölçek doğrudan basılabilir. Taban plakası tablaya 30° açıyla yerleştirilir ve ağır destek kullanılır.

Yeniden üretmek için: `python3 src/minyatur.py 20` (ya da 15, 25).
- Minimum çubuk çapı `MIN_D_BASKI`, şase borusu kalınlığı `R_BORU` sabitinden değiştirilir.
- Not: 1:25 ölçekte de borular 2,2 mm'nin altına inmez, ama sürücü ve tekerlek ayrıntısı kaba kalır.
