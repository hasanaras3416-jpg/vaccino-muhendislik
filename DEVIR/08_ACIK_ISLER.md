# 08 — Açık işler ve bilinen eksikler (öncelik sırasıyla)

## Yüksek öncelik
0. **(6 Ara dış göz, `11_DIS_GOZ_ANALIZ.md`) Depo ve süreç:**
   - Kabuk **v8**, **sim v7** paketi (yay ön 8,5 / arka 11,2 kN/m) ve v8 STEP sitede var, bu depoda yok → depoya alınmalı.
   - Dal kuralı çözüldü: iki hesap doğrudan `main`'e push eder (CLAUDE.md).
   - v8 kabuk diğer hesapta CAD'de; teslim gelince depoya eklenecek, ardından kabuk analizi (kütle, laminat, Madde 50/30/52).
   - Yazılım ekibi: 2 günde bir rapor veriyor. Anlık durum için ayrı bir repo açıp oraya kaydetmeleri önerilecek.
   - Mekanik tarafta kalan test ve kararlar kaptanla birlikte tek tek incelenecek.
   - Fren mekik valfi için organizatöre yazılı soru (51c, brake-by-wire) gönderilmedi.
   - Robotaksi video tarihinden geriye üretim takvimi yok.
   - Kabuk kütlesi ≈35 kg olabilir (tabloda 20) → laminat/sandviç kararı ve kütle hedefi.
   - Mileage modu: otonom yığını joulemetre sonrası fiziksel kesme.
   - Madde 50: yön göstergesi, konum lambası, dörtlü ikaz tanımlanmalı; Madde 30c kapı tek hareketle içten/dıştan.
1. **Kabuk → Konya devri:**
   - A-sınıfı yüzey yeniden örme.
   - Ayrım çizgisi derzleri ve flanşlar.
   - Kapı ve kaput iç takviyeleri.
   - Silecek (Madde 52b–c zorunlu; bağımsız anahtar).
   - Kapı kolu ve kilit mekanizması.
   - Far ve stop iç gövdeleri (LED modülleri).
   - Üretim kalıp sayısı ve sırası.
2. **Yay sertliği (v5 iz 1080):** MR 0,37 → yaylar ≈×1,38. Yeni yay oranı seçilip coilover listesi güncellenmeli.
3. **Kütle ve ağırlık merkezi güncellemesi:** v7 karbon kabuk (3 mm) + camlar + bağlantılar hesaplanmalı (eski tabloda kabuk 20 kg tahmini). Ağırlık dağılımı ve süspansiyon frekansları yeniden kontrol edilmeli.
4. **Robotaksi test planı ve test videosu:** Geçen yıl elenme nedeni. Erken başlanmalı.
5. **Elektronikte eksik bilgiler:**
   - STM32 modeli.
   - SEM-G4 konnektör listesi.
   - BMS modeli.
   - Hücre kimyası doğrulaması (LFP mi?).
   - Kablo demeti çizimi (`araclar/elektrik_demet.py` başlangıcı var).

## Orta öncelik
6. **v7'de kalan küçük çakışmalar** (toplam ≈31 cm³):
   - Sensör tacı–tavan 8,6 cm³.
   - Valans–difüzör 4,3 + 1,2 cm³.
   - Tavan dzus pedleri 2×1,1 cm³.
   - Işık bandı kenarı 0,9 cm³.
   - Kemer–koltuk: gerçekte delikten geçiyor, sorun değil.
   - Ön fren hatları ortak kesim: v3'ten kalan modelleme.
   - Direksiyon kolonu–gösterge kirişi 0,19 cm³.
7. **Simülasyon modelini güncelle:** İz 1080, v5 hardpointleri, kabuk kütlesi ve şekli (`sim/`).
8. **Web sitesi:** v7 GT kabuklu araç GLB, render'lar ve güncel ölçüler.
9. **Robotaksi KTR/TYF:** Araç özellikleri v7'ye güncellenmeli. Şubat 2027 şablonlarıyla biçim güncellemesi.
10. **Dönüşte teker–kabuk açıklığı:** ±24,5° direksiyon ve ±25 mm yaylanmada ön tekerin iç çamurluk / davlumbaz ile açıklığı kontrol edilmeli. v7'de iç çamurluk (liner) modeli yok.
11. **Düğüm köşebentleri:** Katı FEA'nın önerdiği köşebentler kesim listesine eklenmeli.

## Düşük öncelik / fikir
12. Altın kılıç çizgisi kabukta geri istenirse eklenecek (eskizde kapatıldı).
13. Kalçaları genişliğin sınırına yaklaştırmak: Daha "referans" duruş verir ama genişlik payını azaltır. Kaptan pay istiyor, şimdilik yok.
14. Tavanı alçaltmak: Şase ve sürücü duruşu değişikliği gerektirir; şimdilik yok.
15. Minyatür baskı: Yeni araç (kabuklu) minyatürü (`export/minyatur/` şase minyatürü var).

## Kararı bekleyen sorular
- Hücre kimyası ve son akü dizilimi (15s3p LFP kabul edildi; ölçümle teyit).
- Şase üretimi: Okulda MIG/TIG mi, dış atölye mi?
- Coilover markası: DNM mi, Cane Creek mi?
