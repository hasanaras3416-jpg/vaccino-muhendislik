# 05 — TEKNOFEST Robotaksi 2027 (Özgün Araç)

## Bağlam
- 2026'da takım bütün raporları geçti, **son raporun test videosu aşamasında elendi**.
- 2027'ye erken başlamak için TYF (Teknik Yeterlilik Formu) ve KTR (Kritik Tasarım Raporu) hazırlandı. Kaynaklar:
  - Yarışmanın 2026 şablonları: `Robotaksi-TYF-Ozgun_Arac*.docx`, `Robotaksi_Ozgun_KTR_2026*.docx`.
  - Takımın 2026 raporları: `Vaccino_KTR.pdf`, `vaccino_TYF.pdf`.
  - Hepsi `Vaccino_Belgeler_Girdiler_Gorseller.zip` içinde `girdiler/robotaksi_2026/` klasöründe.
- **Şubat 2027'de yeni şablonlar yayımlanınca biçim güncellenecek.** İçerik hazır bir tablo işlevi görüyor; kaptan içerikten memnun.

## Çıktılar (`robotaksi/`)
- `Vaccino_Robotaksi_2027_TYF.docx/.pdf`
- `Vaccino_Robotaksi_2027_KTR.docx/.pdf`
- **Üretici betikler:**
  - `tyf_build.py`, `ktr_build.py`: Belgeyi oluşturuyor.
  - `ktr_icerik.py`, `ktr_motor.py`: İçerik metinleri.
  - `ortak.py`: Biçim.
  - `fig_build.py`: Şekiller, çıktısı `sekil/`.

## KTR şablonu puanlaması (2026)
| Bölüm | Puan |
|---|---|
| Giriş | 2 |
| Takım organizasyonu | 3 |
| Zaman akışı ve bütçe | 5 |
| Genel özellikler | 5 |
| Mekanik | 15 |
| Donanım mimarisi | 20 |
| Yazılım mimarisi | 20 |
| Özgün bileşenler | 10 |
| Güvenlik | 5 |
| Test | 10 |
| Düzen | 5 |

**Biçim kuralları:** Times New Roman 12, en fazla 50 sayfa, kapak ve içindekiler zorunlu. Takım üyelerinin kişisel bilgileri yazılmaz ("üye-1", "kaptan" gibi ifadeler kullanılır).

## Güncellenmesi gerekenler (rapor araç sürümünün gerisinde kalıyor)
- **Araç genel özellikleri tablosu:** v7 ölçüleri (3232 × 1222 × 1210, iz 1080) ve GT kabuk görselleri girilmeli. KTR hazırlanırken araç v3.2/v4 düzeyindeydi.
- **Test bölümü:** Geçen yıl elenme nedeni test videosuydu. Bu yıl test planı ve video erken hazırlanmalı (öncelikli).
- **Donanım:** STM32 modeli, BMS ve hücre kimyası netleşince güncellenmeli.
