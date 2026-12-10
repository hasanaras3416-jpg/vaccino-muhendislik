# Vaccino süspansiyon köşe maketi, 1:4 (ön sol + arka sol)

Üretici: `src/kose_maketi.py` (model), `araclar/kose_maketi_disa.py` (dışa aktarım). Montaj ölçüsü köşe başına ≈140 × 121 × 140 mm.
Kaynak geometri: v10 aracının gerçek hardpointleri (`out/susp_kinematik_v5.json`) ve gerçek CNC parçaları (`src/gobek.py`).

## Dosyalar (her köşe için `on/` ve `arka/`)
| Dosya | Ne için |
|---|---|
| `tabla_*_1.3mf`, `tabla_*_2.3mf` | Slicer'a doğrudan: parçalar baskı yönünde, 245×245 tablaya dizili (256 mm tablaya sığar) |
| `STL/*.stl` | Her parça ayrı, baskı yönünde, tabanı z=0 |
| `kose_maketi_*_montaj.step / .glb` | Monte edilmiş hâl (sunum, CNC görüşmesi, görüntüleme) |
| `../gorsel/*.png` | Montaj ve tabla görüntüleri |

## Baskı ayarı (öneri)
- PLA, 0,2 mm katman, 2 duvar, %15 dolgu. Tahmin [hesap]: köşe başına ≈130 g. Yarısından fazlası lastik; lastiği %10 dolguyla ya da TPU ile basabilirsiniz.
- Destek gerekenler: porya, coilover mili (göz altta), kaliper. Salıncaklar, jant, kollu merkez ve disk desteksiz basılır.
- Stand kulaklarının altı 45° pahlıdır. Yalnızca pim gözlerinin alt yarısı küçük bir destek isteyebilir.
- Önerilen renkler: stand antrasit, salıncaklar turuncu, porya ve göbek gri, disk ve kaliper kırmızı, kollu merkez mavi.

## Mafsallar: pim = 1,75 mm filament
Bütün mafsal delikleri Ø2,0 mm. 1,75 mm filamenti keserek pim yapın; uçlarını havyayla hafifçe ezin ya da bir uca damla yapıştırıcı sürün. İsterseniz M2 cıvata da geçer.

| Mafsal | Adet | Pim boyu (yaklaşık) |
|---|---|---|
| Salıncak iç mafsalları (stand ↔ alt/üst salıncak) | 4 | 15 mm |
| Salıncak dış mafsalları (çatal ↔ porya gözü) | 2 | 9 mm |
| Coilover üst (stand) / alt (alt salıncak) | 2 | 13 mm / 12 mm |
| Rot / toe kolu iç (stand kulesi) ve dış (porya) | 2 | 10 mm / 8 mm |

## Montaj sırası
1. Rulmanı poryanın yuvasına bastırın (gerekirse bir damla yapıştırıcı).
2. Göbek flanşını dıştan rulmana geçirin. İçeriden disk grubunu milin ucuna yapıştırın; göbek serbest döner. Ön köşede kilit somununu mil ucuna yapıştırın. Arka köşede aks-kardan parçasını göbeğin deliğine yapıştırın.
3. Kaliperi poryanın kaliper kulağına yapıştırın; disk yarığın içinde döner.
4. Kollu merkezi göbek flanşının merkezleme çıkıntısına, jantı kollu merkezin ayaklarına yapıştırın; lastiği janta geçirin.
5. Alt ve üst salıncağı stand kulaklarına, sonra çatallarını poryanın gözlerine pimleyin.
6. Coilover milini gövdeye sokun (teleskopik), yayı geçirin; üstünü stand kulağına, altını alt salıncak kulağına pimleyin.
7. Rot/toe kolunu stand kulesi ile poryanın kolu arasına pimleyin.

## Dürüst notlar
- **Kalınlaştırılanlar** [tasarım kararı]: 1:4'te basılamayacak kadar ince olan yerler büyütüldü. Fren diski 3,5 → 6 mm (baskıda 1,5 mm), salıncak çatal ve kulak plakaları 4–5 → 8 mm (baskıda 2 mm). Gerçek araçta içi boş olan salıncak boruları maket içinde doludur. Coilover üst gözü yanal oyun için 22 → 28 mm uzatıldı.
- **Sadeleştirilenler:** Cıvata, somun ve GE10 küresel mafsallar yerine pim kullanıldı. Disk taşıyıcı ile disk tek parça. Arka göbekteki kamalı delik yerine aks yapıştırılıyor. Aks ve kardan, tek mafsallı temsili bir parça.
- **Hareket:** Salıncaklar ve coilover yaylanma yönünde hareket eder, teker döner. Ön köşede direksiyon dönmez: gerçek araçtaki küresel mafsallar maketde düz pimdir ve rot sabit boydadır. PLA basılan yay pratikte serttir; hareket göstermek için yayı TPU'dan basın ya da takmayın.
- **Kontroller:** İki montajda parçalar arası çakışma yok (`cad model interference`). Dört tabla `cad model dfm --process printing --technology fdm --build-volume 256x256x256` kontrolünden hatasız geçti; kalan uyarılar destek ve köprü uyarılarıdır. Pimlerin oturması ve boşluklar ancak baskıda doğrulanır; yazıcıya göre 0,1–0,2 mm ayar gerekebilir.
