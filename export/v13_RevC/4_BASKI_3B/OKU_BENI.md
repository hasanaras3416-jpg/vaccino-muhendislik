# 3B baskı seti (STL, mm, taban z = 0)
"2:1" iki kat büyük demektir. Yarı boy istiyorsanız adı **1:2**'dir; dosyalar buna göre hazır, dilimleyicide ölçek değiştirmeyin.

| Klasör | Ölçek | Ne için |
|---|---|---|
| `1_CNC_1e1` | 1:1 | Rulman, mil, disk denemesi. Atölyeye göstermek için |
| `2_CNC_1e2_yarim` | 1:2 | 256 mm tablaya 1:1 sığmayanlar (poryalar 301 ve 287 mm, kollu merkez 356 mm) ve uzun miller |
| `3_plakalar_1e1` | 1:1 | 36 plaka + 2 mastar. Kesimden önce delik ve yuva kontrolü |
| `4_sase_1e5` | 1:5 | Bütün şase, poz poz. Adet dosya adında. Profiller **dolu**: 2 mm et 0,4 mm'ye iner, basılmaz |
| `5_pivot_kosesi_1e1` | 1:1 | Arka sol alt pivotun profil kesiti. Üstüne 1:1 kanat + kulak + mastar takılıp prova yapılır |

- **Önce bunu basın:** `5_pivot_kosesi_1e1`, `C-L12`, `C-L16`, 1 adet `C-L20`, 1 adet `C-L21`, 2 adet `C-L29` ve `M_arka_pivot_mastari`. Yuva sistemini kesimden önce gösterir.
- PLA, 0,2 mm katman, 3 duvar, %15–20 dolgu. Baskı delikleri 0,1–0,3 mm dar çıkar; mil denemesinden önce delin.
- Sağ/sol: STL'de "SAG" yazan ayna parçadır. Plakalarda ayna gerekmez, ters çevrilir.
- **Baskı dayanım kanıtı değildir**; yalnız oturma ve erişim gösterir. Yük taşıyan yere takmayın.
