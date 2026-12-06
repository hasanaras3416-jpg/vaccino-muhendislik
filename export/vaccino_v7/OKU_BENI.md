# Vaccino v7 GT — bütünleşik araç (STEP)

Arka tasarım, ekibin referans görselinden Blender'da 3B eskiz olarak geliştirildi (v6b) ve CAD'e aktarıldı.

## Dosyalar
| Dosya | İçerik |
|---|---|
| `Vaccino_v7_GT_tam.step` | Tam araç, 478 parça |
| `Vaccino_v7_GT_kabuk_parcalari.step` | Yalnız kabuk parçaları |
| `goruntu/` | Kontrol görüntüleri |

## Ölçüler (Shell 2027 Madde 45)
| | v7 | Kural |
|---|---|---|
| Uzunluk | 3232 mm | 2200–3500 ✓ |
| Genişlik | 1222 mm | ≤1300 ✓ (78 mm pay) |
| Yükseklik (LiDAR dahil) | 1210 mm | ≤1300 ✓ |
| İz | 1080 mm | ≥1000 ✓ |
| Dönüş yarıçapı | 5,65 m | ≤6 m ✓ |

## v6 → v7 değişiklikleri
- Cam evi B direğinden geriye doğru daralıyor (tumblehome). Kabin bel hattı ±530 mm.
- Fastback camı x=2950'ye kadar iniyor, alçak (~605 mm) yatay bir arka güverteye bağlanıyor.
- Güvertenin sonunda ducktail dudağı var.
- Dudağın altında koyu oyuk (`isik_bandi_oyugu`) ve tam genişlik ışık bandı (`isik_bandi`); bant köşelerden yana dönüyor.
- Gömme plaka; sağ üstünde acil durdurma butonu (`acil_durdurma_butonu`, Robotaksi).
- Koyu valans (`arka_valans`), 4 kanatçıklı difüzör.
- Kalça ile kabin arasındaki basamak kaldırıldı; tavandan kuyruğa tek, sürekli bir yüzey var.
- Kalıp ayrımı:
  - `kabuk_arka_clamshell`: x 2250–2960, fastback camı dahil.
  - `kabuk_arka_tampon`: x 2960 ve sonrası.

## Kontroller
- **Şase–kabuk boşluğu:** En az 10,2 mm (156 boru, 5 mm altı yok).
- **Çakışma:** Toplam 31 cm³.
  - Kemerler PFD koltuğun kemer deliklerinden geçiyor (gerçekte de öyle).
  - Küçük temaslar: sensör tacı–tavan 8,6 cm³, valans–difüzör 4,3 cm³, tavan dzus pedleri, ışık bandı kenarı. Kalıp tasarımında giderilecek.

## Açık konular
- Kabuk stil loft'u. Konya'da A-sınıfı yüzey olarak yeniden örülmeli; ayrım çizgilerine 2–3 mm boşluk ve flanş eklenmeli.
- Yay sertliği: iz 1080'de amortisör oranı (MR) 0,37. Aynı tekerlek sertliği için yaylar yaklaşık ×1,38 sertleştirilmeli.
