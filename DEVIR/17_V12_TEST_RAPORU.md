# V12 test tekrarı (17 Ara 2026, Hesap A)

İstek (kaptan, oturumlar arası): "dış tasarımda yenilik yoksa testleri tekrar yapalım". **Dış tasarım değişmedi:** `src/gt_kabuk_cad.py` ve `tasarim/` en son 12 Ara (difüzör kanatçığı, v11'de vardı); V12 STEP'inde kabuk dosyaları v11'den aynen. Testler V12 mekanik geometrisiyle yeniden koşuldu.

| Test | Sonuç | Önceki | Değişim |
|---|---|---|---|
| Şase kiriş FEM v4 (`src/fem_v4.py`, 30 yük durumu) [Hesap] | ✓ 1 g SF 3,93; 3 g çukur **SF 1,31** (x 2150 alt köşe kaynağı); 700 N çatı SF 1,70; burulma 706 N·m/° | aynı | Yok (şase değişmedi). 3 g SF 1,31 bilinen durum (`DEVIR/02`) |
| 46h FEM takılı/sökülü (`src/fem_46h.py`) | ✓ | aynı | Yok |
| Süspansiyon yükleri (`susp_yukler.py`, `porya_yukler.py`) [Hesap] | ✓ alt salıncak SF 3,69; rot kuvveti en çok 158 N (viraj 1,2 g) | 141 N | +12 % (TRi x 290); rot burkulma SF hâlâ >100 |
| Rotil yükleri v11 yöntemi (`araclar/rotil_yuk_v11.py`) | LBJ 2,26 kN (3 g + 0,8 g fren) | 2,25 kN | +1 % (kütle 246,3 → 249,0 kg, monolitik kabuk) |
| **Porya Rev G FEA** (`out/fea_v12/porya_sonuc`, 3 mm ağ, aynı yük) [Hesap, ilk geçiş] | ✓ tepe 148,8 MPa SF 3,38 (rulman yuvası kenarı); alt çatal plakaları 109 / 94 MPa → **SF ≈4,6** | 178,8 / SF 2,81; çatal 120 MPa SF 4,2 | İyileşti. Not: sabitleme yüzü yeniden eşlendi (Ø72 yuva), sonuç kıyası ±%10 |
| **MC2 beşik braketi FEA (yeni parça)** (`out/fea_v12/mc2_sonuc`) [Hesap] | ✓ 1840 N itme (47,5 bar × 7/8") tepe 58 MPa SF 4,7 (6061-T6); kaynak HAZ (≈110 MPa [VARSAYIM]) ile **≈1,9** | — | **Bulgu:** silindir yalnız beşik çentiğinde (8 mm) oturuyor, flanşı hiçbir plakaya cıvatalı değil. Eksenel itmeyi taşıyacak flanş plakası gerekli (MC1'de 8 mm bağlama plakası var). Aktüatör belli olunca eklenmeli |
| Kremayer braketi (yeni parça) [Hesap, el] | ✓ ayak 20×30, z kuvveti ≤300 N, kol 87 mm → σ ≈9 MPa, HAZ'a göre SF >10 | — | — |
| Kütle + AM (`araclar/kutle_v11.py` + v12 GLB) | ✓ sürücüsüz 167,9 kg (sandviç) / 179,0 (monolitik), ≤225 (45h) | 167,9 / 179,0 | Yok (±0,1) |
| Yay frekansları (DNM 350/475) | ön 2,09 Hz, arka 2,07 Hz (sürüş) | — | Onaylı yaylarla ilk sonuç. **19 Ara: 550 lb/in dört köşe** → ön 2,13 / arka 2,04 Hz (monolitik; sandviç 2,17 / 2,11) — 19 Ara coilover A ile (alt kulak pivota, MR 0,297/0,341), çökme ön 12,5 mm (%24) / arka 15,8 mm (%31) [Hesap] |
| Aks mili açıları (`aks_mili.py`) | ✓ en çok 4,2° | 4,18° | Yok |
| Göbek el hesabı | ✓ saplama kayma güvenliği 4,2 | aynı | Yok |
| Ağırlık dengesi | ✓ | aynı | Yok |
| Fren hatları (`araclar/fren_hat_kontrol.py`) | ✓ en yakın boru 2,6 mm (arka ana, B007); kaliper uçlarında 30 mm³ = hat ucunun giriş portuna girmesi (bağlantı, hata değil) | 6 Ara | MC1 hatları borudan 18 mm (önce pedal kutusuna 4 mm) |
| Köşe taraması (110 poz) | ✓ 0 çakışma, disk–rot ≈3,4 mm | 216 mm³ çakışma (zincir 11) | Düzeldi (V12) |
| Tam araç (V12 zinciri, 16 Ara) | ✓ şartname kuralları, boşta 0, mafsal açıları; B-rep gerçek çakışma yalnız 2 kemer omuz–B102 (192 mm³) | aynı | Yok |

Eski köşe betikleri (`direksiyon_kontrol.py`, `rot_teker_kontrol.py`) eski köşe modelini kullanıyor; yerlerini köşe taraması aldı, koşulmadı.
FEA'lar doğrusal statik ilk geçiş kontrolüdür; kaynak dikişi, HAZ, yorulma, temas modellenmedi. Sertifika değildir.
