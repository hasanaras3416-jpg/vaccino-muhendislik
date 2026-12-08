# 13 — Üretime hazırlık değerlendirmesi (v10, 8–9 Aralık 2026)

> Kaptanın sorusu: "STEP ile ilgili hiç soru işareti kalmamalı; tamam dersen üretim proseslerine geçeceğiz."
> Bu belge v10 tam aracının **ölçülen** kontrol sonuçlarını, açık kalanları ve alt sistem bazında **üretime hazır mı** kararını verir.
> Etiketler: [Ölçüm, CAD] B-rep geometriden · [Ölçüm, mesh] GLB üçgen ağından (sapma <1 mm) · [Hesap] el hesabı · [VARSAYIM].

## 1. v10'da ne değişti
| Konu | Değişiklik | Neden |
|---|---|---|
| Kabuk profili | Kaput (x 700) → tavan (x 1700) tek kübik Hermite eğri; her 100 mm istasyon (`src/kabuk_profil.py`) | Kaptan: kaput–ön cam birleşimindeki çukur ve ön camdaki keskin iniş. Kök neden: x 900–1000'de eğim 0,17→0,60 kırılması ve x=1000'de iki ayrı loft'un buluşması |
| Bağlantılar | Ayak boruya eyer kaynaklı, ped kabuk iç yüzüne, Dzus başı dış yüze, menteşe/kilit iç yüze oturur | v9'da yaklaşık iç gövdeye ışın atıldığı için 5–9 mm boşluk (21 parça "havada") |
| Montaj braketleri | ADC bilgisayarı, BMS/kontaktör, joulemetre, ışık/korna kutusu, SEM-G4, kablo demeti (3 kelepçe) | Hiçbir yere bağlı değildi |
| Uydurma | Trim/cam/iç çamurluk/ped/silecek/sinyal/sensör tacı/gösterge kirişi (Ø+2 mm kolon deliği) kesişmeleri giderildi | v9 tam mesh kontrolünde 75 çakışan çift |
| İç çamurluk | R 312 → 324 | Madde 48b: v9'da tam dönüş + 25 mm yaylanmada lastiğe 3,9 mm |
| Kanatçıklar | Ön tampona teker önü kanatçığı; arka kanatçığın alt ucu tam genişlik | Madde 46b: önden bakınca lastik omzu dingil ortasından 70 mm yukarı görünüyordu |
| Elektronik yerleşimi | BMS/kontaktör z +40, joulemetre z −25 | Madde 46h: bagaj hacmine giriyorlardı |

## 2. Kontrol sonuçları (v10)
_(zincir bitince doldurulur: `out/mesh_kontrol_v10.json`, `out/mesh_kural_v10.json`)_

## 3. Hesaplar
| Kontrol | Sonuç | Kaynak |
|---|---|---|
| Madde 29d kemer bağlantısı (her yönde 200 N) | SF 30 ✓ | [Hesap] `out/baglanti_hesap_v10.json` |
| Kemer kulağı, 10 kN (motor sporları mertebesi, kural değil) | SF 0,6 ✗ → **öneri:** kemer kulakları 6 mm + takviye levhası ya da çelik kulak | [Hesap, VARSAYIM ölçü] |
| Salıncak kulakları, 3 g çukur + 0,8 g fren (çift plaka) | SF 2,7 ✓ | [Hesap, VARSAYIM kaldıraç 2,0] |
| Şase FEM (v4) | 1 g SF 3,93; 3 g SF 1,31; burulma 706 N·m/°; 700 N çatı SF 1,70 | `RAPOR_sase_analiz.md` |
| Göbek/porya FEA | SF ≥ 2,2 | `RAPOR_gobek.md` |
