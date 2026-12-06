# Vaccino: ekibin sürücü modeli, kabin yerleşimi ve oturma basıncı
Tarih: 2 Aralık 2026 · Sürücü: ekibin 174 cm Blender modeli (`input/surucu/driver-adc.glb`, `driver-mileage.glb`) · 70 kg (Madde 20)
Etiketler: **[Ölçüm]** hesaplandı · **[VARSAYIM]** doğrulanmalı

## 1. Modelin araca yerleştirilmesi
**Dönüşüm:** GLB (m, Y yukarı, +Z ileri) → şase (mm, X geri). Kodu `src/surucu_glb_hazirla.py`.
- Yerleşim: X = 1468 − 1000·z, Y = 1000·y − 165, Z = 1000·x.
- Mesh görsel amaçla seyreltildi: 57 bin üçgenden 23 bine. Aslı `input/surucu/` altında duruyor.

**Duruş (mesh'ten ölçüldü)** [Ölçüm]:
- sırt ≈42° yatık
- kalça (1508, 125), omuz (1858, 505), kask merkezi (1888, 697)
- diz (1168, 235), ayak bileği (728, 105)
- topuklar oturak yüksekliğinde

**Yerleşim sınırları:**
- Kask arkası X=2050, bölmeye 115 mm.
- Ayak uçları X=632, ön çember borusuna 92 mm.
- Oturak alt noktası Y=35: taban çaprazı + 3 mm kabuk + 17 mm köpük.

**İki sürüm de araçta:**
- ADC: eller kucakta, emniyet ekipmanı var.
- Mileage: eller simitte.
- `src/arac_tam.py` içinde `SURUCU = "adc" | "mileage"`.

**Bu modele göre değişenler:**
- **Simit** Mileage modelinin ellerine taşındı: merkez (1268, 525), Ø320.
  - Kolon tek kardan mafsala (420, 124) düz iniyor.
  - Bacaklara 35 mm, x=525 ve x=960 borularına ≥64 mm.
- **Pedal kutusu** sağ ayak tabanının önüne alındı (X 532–612). Ayağa 19,5 mm.
- **Koltuk:** vücudun alt ve sırt zarfından çıkarılan **kontur kabuk**: 17 mm köpük + 3 mm kompozit, 440 mm genişlik.
  - Rayları x=1450'de; arkada x=1850 rayına iki destek ayağı.

## 2. Boşluk kontrolü [Ölçüm] (`out/surucu_bosluk.json`)
| Kontrol | ADC | Mileage | Şart |
|---|---|---|---|
| Kask → en yakın boru | 128.3 mm (D8 omuz borusu) | 128.4 | ≥50 (26b) ✓ |
| Kask → çatı paneli | 130.8 mm | 130.7 | ≥50 ✓ |
| Kask → bölme | 115.3 mm | 115.3 | ≥50 ✓ |
| Vücut → en yakın boru | 18.1 mm (topuk ↔ burun taban çaprazı) | 18.1 | — |
| Vücut → kapı iç yüzü | 249.8 mm | 297.2 | — |
| Kolon → vücut | 34.8 mm | 34.8 | — |
| Simit halkası → eller | 225.9 mm | -6.6 (eller kavrıyor) | — |
| Pedal kutusu → ayak | 19.5 mm | 19.5 | — |

**Topuk dayama plakası gerekli.** Topuklar burun taban çaprazlarının 18 mm üstünde; 2 mm Al topuk plakası ve kaymaz kaplama önerilir.

**Koltuk ve iç donanımın çakışma kontrolü:** şaseyle çakışma yok.
- Fren hattı güzergâhı koltuğun altından geçiyordu; kabin sağ yanına (Z=−420) alındı.
- Sürücü kabuğu hacimsiz olduğu için bu kontrole girmiyor; sürücünün boşlukları yukarıdaki sayısal kontrolle ölçüldü.

## 3. Oturma basıncı ve yük paylaşımı [Ölçüm, model varsayımlarıyla] (`src/oturma_basinci.py`)
**Model:**
- İki rijit gövde, kalçada serbest mafsal (gevşek kas):
  - gövde + baş + kollar 47.0 kg
  - bacaklar 23.0 kg
- Kütleler Dempster segment oranlarıyla, mesh'ten ölçülen eklemlere yerleştirildi.
- Temas: yüzey başına normal yönde doğrusal yay, yalnız basınç taşıyor. Sürtünme ve kemer yükü yok.
- Çözüm toplam potansiyel enerjinin minimumu.
  - İki ayrı çözücü (doğrusal aktif küme ve enerji minimizasyonu) aynı sonucu verdi.
  - Denge hatası 0 N; düşey toplam 686,7 N = 70 × 9,81.

### A) Kontur (kalıp) koltuk, 1 g — önerilen
| Bölge | Düşey N | Boyuna N | Ağırlık payı | Temas cm² | Ort. kPa | Tepe kPa |
|---|---|---|---|---|---|---|
| Oturak: kalça / oturma kemikleri | 189.9 | 28.6 | **%27.7** | 748 | 2.87 | **4.9** |
| Oturak: uyluk altı | 271.5 | 148.1 | **%39.5** | 883 | 3.99 | **5.0** |
| Sırtlık | 166.4 | -169.1 | **%24.2** | 1660 | 1.5 | **4.0** |
| Topuklar (zemin plakası) | 59.0 | -7.7 | **%8.6** | 215 | 3.26 | **5.7** |

### B) Düz kabuk koltuk (oturak önü 12° yukarı), doku + köpük ≈40 mm [VARSAYIM k=0,0025 N/mm³], 1 g
| Bölge | Düşey N | Boyuna N | Ağırlık payı | Temas cm² | Ort. kPa | Tepe kPa | Çökme mm |
|---|---|---|---|---|---|---|---|
| Oturak: kalça / oturma kemikleri | 493.5 | 104.9 | **%71.9** | 280 | 18.02 | **50.4** | 20.2 |
| Oturak: uyluk altı | 9.6 | 2.0 | **%1.4** | 36 | 2.76 | **7.1** | 2.8 |
| Sırtlık | 96.7 | -106.9 | **%14.1** | 115 | 12.56 | **33.0** | 13.2 |
| Topuklar (zemin plakası) | 86.9 | 0.0 | **%12.7** | 80 | 10.87 | **24.8** | 9.9 |

**Yorum:**
- **Kontur koltukta** yük oturma kemikleri, uyluk altı ve sırta yayılıyor.
  - Tepe basınç 5–6 kPa. Uzun süre oturmada kılcal damar sınırı olarak alınan ≈4–4,5 kPa'ya yakın; yarış süresi (≈35–60 dk) için konforlu.
  - Basınç yükü 1600 cm² üstüne yayıldığı için sürücü yorulmaz.
- **Düz koltukta** ağırlığın %72'si 280 cm²'lik oturma kemiği bölgesinde, tepe ≈50 kPa.
  - Uyluklar oturağa değmiyor; düz oturak uyluğun yukarı kalkan altını taşıyamıyor.
  - Sırt yalnız kürek kemiği hizasında temas ediyor.
  - Bu, 30–60 dakikada uyuşma ve kontrol kaybı demek.
- **Sürtünmesiz düz oturak dengede kalamıyor:** yatık sürücü öne kayıyor. Bu yüzden düz oturakta en az ≈10–12° ön eğim ve kemer gerekli.
- **Öneri: kontur koltuk.** Sürücü vakum torbasında (köpük boncuk) oturtulup kalıp alınır, kompozit kabuk dökülür; ya da hazır kalıpta köpük kesilir.
  - Basınç dağılımı yukarıdaki A durumuna yaklaşır.
  - Kemer olarak 5 noktalı kemer (Madde 29) kullanılır.

### Koltuk bağlantılarına (raylara) binen yük
- Sürücü (topuk payı düşülerek) + koltuk 3 kg:
  - 1 g'de **657.1 N**
  - 3 g çukurda **1971.4 N**
- Şase hesabında koltuk yükü 850 N alınmıştı. Gerçek yük bunun altında, yani şase hesabı güvenli tarafta.
- Sırtlık yükünün yatay bileşeni (1 g'de 169.1 N, öne doğru) koltuk arka ayaklarından x=1850 rayına iner. Ayak bağlantısı bu kesmeyi taşıyacak şekilde çizilecek: 2× M8 + köşebent.

## 4. Kütle tablosu güncellemesi
| | Değer |
|---|---|
| Toplam | **202.8 kg** |
| Ön aks payı | %43.4 |
| AM yerden | 414.5 mm |

Yaylanan/yaysız kütle ve simülasyon dosyaları (`sim/`) yeni sürücü noktalarıyla yeniden üretildi; testler geçti.

## 5. Sınırlar
- Model rijit gövde ve doğrusal (Winkler) temas kullanıyor. Gerçek doku ve köpük doğrusal değil; tepe basınçlar mertebe olarak okunmalı.
- **Kesin değerler için basınç haritası ölçümü önerilir:** koltuk yapılınca sürücü üstünde (Tekscan / XSENSOR türü ped).
- Kollar ADC duruşunda kucakta varsayıldı. Mileage'da kolların bir kısmını simit taşır; oturak yükü ≈%3 azalır.
- Dinamik yükler (fren, viraj) kemer + koltuk yanlıkları ile taşınır; bu analize dahil değil.

## Dosyalar
- **Sürücü:**
  - `src/surucu_glb_hazirla.py`
  - `src/surucu_model.py`
  - `input/surucu/`
- **Boşluk ve basınç:**
  - `src/surucu_bosluk.py`
  - `src/oturma_basinci.py`
  - `out/oturma_basinci_adc.json`
  - `out/oturma_basinci_adc.png`
- **Görseller:**
  - `out/montaj/kabin_mileage_yan.png`
  - `out/montaj/kabin_mileage_3b.png`
  - `out/montaj/surucu_kapi_acik.png`
- **Paylaşım:**
  - `export/arac_tam_surucu_adc.glb`: sürücüyle tam araç, 4 MB
  - `export/arac_tam_surucusuz.step`: 10,6 MB
