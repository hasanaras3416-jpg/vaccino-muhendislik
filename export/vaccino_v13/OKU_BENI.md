# Vaccino V13 tam araç (28 Aralık 2026)
Koordinat: X geri, Y yukarı (zemin −164), Z sola; mm. İki zip aynı koordinatta, birlikte açılınca tam araç olur.
- `Vaccino_V13_MEKANIK_STEP.zip`: tek STEP; şase + saclar, süspansiyon + direksiyon + teker, tahrik + fren + enerji, iç donanım (565 parça, 109 MB).
- Kabuk, cam, sensör, sürücü: V12'den aynen (`export/vaccino_v12`, 01g, 02a–c); bağlantı ayakları yeni şaseye göre kesildi (01e yerine 05, `araclar/v13_montaj.py E` üretir; 135 MB, depoda yok).
Üretim için bu dosyayı değil `export/v13_RevD` paketini kullanın.

**31 Aralık düzeltmesi:** önceki zip'te sağ tekerlerin saplama, bijon, disk ve kaliper cıvataları yanlışlıkla sol tarafa konmuştu; düzeltildi (601 parça, sağ–sol denetlendi). Üretim paketleri (`export/v13_RevD`) etkilenmedi.
- `Vaccino_V13_ALT_TAKIM_STEP.zip`: yalnız alt takım (süspansiyon, direksiyon, fren diski/kaliper, teker, tahrik; 266 parça).
