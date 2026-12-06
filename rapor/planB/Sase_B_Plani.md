# Şase B planı: yumuşatılmış üst yapı (ek seçenek, A planının yerine geçmez)

**İlke:** Bütün düğümler korunuyor: süspansiyon bağlantı noktaları, taban, koltuk rayları, bölme, kemer borusu, motor ve akü bağlantıları. Yalnız görünen üç zincir sabit yarıçaplı bükümlü tek boruya çevrildi:
- yan üst raylar: burun → ön direk → çatı → kuyruk;
- ön halka;
- ana halka.

Kod: `src/sase_planB.py`, FEM: `src/sase_planB_fem.py`. Görsel: `karsilastirma.png`.

**Neden sabit yarıçap?** Serbest eğri (spline) da denendi. Çatıyı yaklaşık 60 mm şişirdi ve değişken yarıçap CNC'de bükülemiyor, bu yüzden bırakıldı. Sabit yarıçaplı büküm dış zarfın içinde kalıyor (y_maks ≤ 950, z_maks ≤ 600).

| | A (mevcut) | B planı |
|---|---|---|
| Şase kütlesi | 25,10 kg | 25,28 kg (+0,18) |
| Burulma rijitliği | 591 N·m/° | 648 N·m/° (+%10) |
| Eğilme rijitliği | 295 N/mm | 306 N/mm |
| SF, 1g / 0,8g fren / 0,8g viraj | 3,77 / 3,68 / 3,32 | 3,56 / 3,78 / 3,16 |
| SF, 3g çukur | 1,26 | **1,19**: ana halka ayağı kaynağı (x 2150, taban); köşebent ile giderilir |
| Madde 26d 700 N, en düşük SF | 1,29 | **1,50** |
| Arka / ön halka tepesine 700 N, SF | 2,58 / 2,56 | 3,09 / 2,92 |
| Çekme kancası SF | 5,56 | 5,56 |
| Kask, en yakın boru ekseni | 303 mm | 304 mm |

**Bükümler**
- Halkalar R200, raylar R250. Ø30 boru için 5D = 150 mm sınırı sağlanıyor.
- Köşe düğümleri yayın tepesine 10–43 mm kayıyor; o düğüme bağlı diğer borular boyca birkaç mm kısalıyor.
- Ray, halka bükümüne 37 mm'lik bir küme bağıyla (köşebentle) kaynaklanıyor.

**Mühendislik uyarıları (karar bunlara bağlı)**
1. **Malzeme:** 6061-T6 boru R200'de çatlama riski taşır. Seçenekler:
   - O/T4 hâlde bükmek, sonra T6 yaşlandırma yapmak (fırın gerekir);
   - kaynak sonrası zaten ısıl işlem planlanıyorsa onunla birleştirmek;
   - 6063 kullanmak (daha zayıf, yeniden FEM gerekir).

   A planında bu sorun yok: yalnız düz kesim ve kaynak var.
2. **Üretim:** Bükümlü boruların aynı düzlemde ve doğru açıda tutulması için CNC büküm hizmeti gerekir (fikstür toleransı ±1 mm). Üç zincir için bu dışarıya iş, maliyet ve süre demektir.
3. **3g kaynağı:** Ana halka ayağına bir köşebent eklenmeden B planı onaylanmamalı.
4. Görünüm farkını asıl dış kabuk belirler. Kabuk köşeleri A planında da yuvarlatılabilir; şase görünmez.
