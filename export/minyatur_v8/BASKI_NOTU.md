# Vaccino v8 masa üstü minyatür (6 Aralık 2026)

Model, aracın güncel CAD verilerinden betikle üretildi:
- şase v4 düğümleri,
- süspansiyon v5 bağlantı noktaları,
- v8 kabuk istasyonları.

Üretici betikler: `src/minyatur_v8_kabuk.py` ve `src/minyatur_v8.py`.

## İki ölçek
| Klasör | Ölçek | Araç boyu | Ne zaman |
|---|---|---|---|
| `olcek_1-13/` | 1:13 | ≈250 mm | **Tek parça baskı.** 256×256 tablalara (Bambu X1/P1/A1, Prusa MK4 250×210) sığar |
| `olcek_1-10/` | 1:10 | ≈325 mm | Daha büyük ve detaylı. Kabuk ve şase tablaya sığmazsa `_on_yarisi` / `_arka_yarisi` dosyalarını basıp ortadan yapıştırın (CA / süper yapıştırıcı) |

## Parçalar
| Dosya | İçerik | Baskı yönü |
|---|---|---|
| `01_sase_alt_takim.stl` | Tek gövde: v4 boru kafesi, taban plakası, 4 köşe çift salıncak, dikmeler, rotlar, coilover'lar (gövde + yay), Ø160 fren diskleri, porya pimleri, motor-diferansiyel birimi ve akslar, akü kutusu, koltuk, direksiyon simidi ve kolonu, sürücü | Taban plakası tablada. Destek: ağaç (tree), salıncaklar ve kafes üstü için |
| `02_teker_x4.stl` | 4 teker (Michelin 95/80 R16, 5 kollu jant). Göbekte pim deliği. İç taraf açık; dikme ve fren diski jantın içine girer | Tablaya yatık (aks düşey). Kollar için destek gerekebilir |
| `03_kabuk_kapali.stl` | v8 kabuk, içi boş (duvar 1:10'da 1,6 mm, 1:13'te 1,2 mm). Alt ve davlumbazlar açık. Ayrı arka tampon, plaka nişi, sensör tacı ve LiDAR dahil | Dik (tekerlek açıklıkları aşağıda). Destek: ağaç, yalnız tablaya temas eden |
| `04_kabuk_yan_camsiz.stl` | Aynı kabuk, yan camlar açık: içerideki sürücü, koltuk ve kafes görünür | Aynı |
| `00_montaj_onizleme.stl` | Hepsi monte edilmiş tek dosya. **Basmak için değil**, slicer'da bakmak için | — |

## Montaj
1. **Tekerler:** Pimlere bastırarak takılır (pim Ø4,0, delik Ø4,4 mm). Gevşekse bir damla yapıştırıcı kullanın; sıkıysa deliği Ø4,5 matkapla açın.
2. **Kabuk:** Şasenin üstüne oturtulur. Şase kafesinden kabuğun iç yüzüne uzanan 6 pabuç kabuğu taşır (0,3 mm boşluk). Kabuğun iç yüzü şasenin çevresinden 0,3 mm boşlukla oyuldu; dış yüz değişmedi. Kabuk istenirse çıkarılıp alt takım gösterilir.
3. **Renk önerisi:**
   - Şase gri/alüminyum.
   - Tekerler siyah, jant gümüş.
   - Kabuk mat siyah ya da karbon desenli filament.
   - Işık bandı ve pençe stoplar için arkayı kırmızı boya kalemiyle, altın çizgi ve VACCINO yazısı için altın boya kalemiyle boyayın (baskıda çıkıntı yok, boyanacak). Kabuk yüzeyinde hafif mesh dalgası olabilir; 400 kum zımpara + astar ile düzelir.

## Önerilen ayarlar (FDM, PLA ya da PETG)
- Nozul 0,4 mm; katman 0,12–0,16 mm; duvar 3 çevre; dolgu %15–20.
- İnce borular (Ø3 mm, 1:13'te Ø2,3 mm) 3 çevreyle tamamen dolu basılır.
- Kenar (brim) 3–4 mm.
- Tabloda "hacim" dolu hacimdir. %20 dolguyla gerçek filament yaklaşık yarısıdır.

| Parça | 1:10 dolu hacim | 1:13 dolu hacim |
|---|---|---|
| Şase + alt takım | 171 cm³ | 78 cm³ |
| 4 teker | 54 cm³ | 24 cm³ |
| Kabuk (kapalı) | 125 cm³ | 57 cm³ |

## Bilinçli sadeleştirmeler
- Işıklar, ızgara ve yazılar kabukta boya ile yapılacak; geometrik detay olarak yok.
- Kapılar ayrı parça değil; kapı derzi yok.
- Süspansiyon sabittir (hareketli değil). Tekerler döner.
- Sürücü basit hacimlerden oluşur (174 cm sürücü noktalarından).
