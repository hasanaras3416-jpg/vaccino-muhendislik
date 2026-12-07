# Vaccino v9 — STEP paketi ve görüntüler (7 Aralık 2026)

`Vaccino_v9_STEP.zip` içinde iki dosya var; ikisi de aynı koordinat sisteminde (X geri, Y yukarı, zemin y = −164, Z sola; mm). **İkisini birlikte açın** (ya da birini diğerine ekleyin); tam v9 aracı oluşur.

| Dosya | İçerik |
|---|---|
| `Vaccino_v9_01_mekanik_kabuksuz.step` | Şase v4, süspansiyon v5, göbek/fren/tahrik, iç donanım, PFD koltuk, sürücü, kabuk bağlantı elemanları (menteşe, kilit, Dzus, destek ayakları), bagaj paneli mandalları ve yuvaları, aynalar, sensör tacı + LiDAR + kamera |
| `Vaccino_v9_02_kabuk_ve_camlar.step` | v9 karbon kabuk (kalıp parçaları, 2,5 mm derzli), camlar (ön cam A direkleriyle sınırlı; arka cam = aletsiz sökülen bagaj paneli, 4 × Ø9 mandal deliği), ızgara, farlar + ön sinyaller, ışık bandı, amber pençe sinyaller, maske, VACCINO yazısı, arka tampon, plaka, acil durdurma, valans, difüzör, silecek takımı, kapı kolları, 4 iç çamurluk, arka teker kanatçıkları |

**Ölçüler:** 3252 × 1222 (aynalar hariç; kabuk 1219, aynalar dahil 1232) × 1210 mm. İz 1080, dingil 2000. Kabuk alt kenarı zeminden 114 mm.

## Bilinmesi gerekenler
- Ofset yüzlü kabuk parçaları **dış yüzey + kenar şeridi** olarak yazıldı (3 mm et STEP'te yok; v8 ile aynı, `DEVIR/07` madde 12). Et kalınlığı ve katman yapısı Konya'daki A-yüzey/kalıp çalışmasında verilecek.
- Yüzeyler stil loft'udur; kalıp için A-sınıfı (G2) yeniden örülmelidir.
- Bilerek modellenmeyenler: ayrım çizgisi flanşları, kapı/kaput iç takviye kabukları, kapı kolu–kilit bağlantı çubuğu, LED modül cepleri (`DEVIR/12` §6).

## Görüntüler
`goruntu/` — CAD önizleme görüntüleri (on34, arka34, yan, on, arka, ust34). Stüdyo render'ları: `tasarim/gt3d/render/v9/`.

## Üretim
`bash araclar/v9_zincir.sh` (derleme → `src/kontrol_v9.py` → `src/cakisma_v9.py` → görüntü → `src/step_v9.py`). Sonuçlar: `out/kural_kontrol_v9.json`, `out/kabuk_kutle_v9.json`, `out/cakisma_v9.json`.
