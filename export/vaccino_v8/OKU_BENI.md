# Vaccino v8 — STEP paketi (6 Aralık 2026)

İki dosya aynı koordinat sisteminde. CAD programınızda **ikisini birlikte açın (ya da birini diğerine ekleyin)**; tam v8 aracı oluşur.

| Dosya | İçerik | Boyut |
|---|---|---|
| `Vaccino_v8_01_mekanik_kabuksuz.step` | 433 parça: şase v4, süspansiyon v5, göbek/fren/tahrik, iç donanım, koltuk, sürücü, kabuk bağlantı elemanları, aynalar, sensör tacı | 105 MB |
| `Vaccino_v8_02_kabuk_ve_camlar.step` | 54 parça: v8 kabuk (yeni arka), camlar, ızgara, farlar, oval maske, ışık bandı, 8 pençe stop, altın çizgi, VACCINO yazısı, ayrı arka tampon, plaka, acil durdurma, valans, difüzör | 74 MB |

**Ölçüler:** 3250 × 1232 × 1210 mm (aynalar dahil; kabuk genişliği 1219 mm). İz 1080, dingil 2000.

## Neden iki dosya?
Tek dosyalık STEP denemeleri 16 GB'lık bulut makinesinin belleğini aştı. Kabuktaki B-spline yüzeyler, montajla birlikte yazılırken 14 GB'ı geçiyordu.

## v7'deki "kaput görünmüyor" sorunu
O sorunun nedeni OFFSET_SURFACE tipiydi. İki dosyada da bu yüzey tipi **0 adet**.

Kabuk parçalarının dış yüzeyleri tam NURBS'tür. Ancak eskiden ofset yüzeyle kalınlaştırılmış olan parçalar bu dosyada **dış yüzey + kenar şeridi** (açık kabuk) olarak yer alır; 3 mm et kalınlığı bu parçalarda STEP'e yazılmadı. Bunun nedeni şu: kalınlaştırılmış hâlin B-spline'a çevrilmesi parça başına 1,4 GB'a varan dosyalar üretiyordu. Et kalınlığı, Konya'daki A-yüzey ve kalıp çalışmasında verilecek. Katı parçalar (camlar, lambalar, ızgara çıtaları, tampon kabuğu vb.) katı olarak durur.

## Görseller
`goruntu/` klasöründe kabuğun CAD görüntüleri var. Stüdyo render'ları `tasarim/gt3d/render/v8/` klasöründe.
