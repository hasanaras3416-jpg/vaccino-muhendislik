# Vaccino göbek / porya / teker v2 — tasarım, testler, üretim
Tarih: 1 Aralık 2026 · Süspansiyon v1 hardpointleri · Etiketler: **[Ölçüm]** hesap/FEA · **[Ürün]** üretici/satıcı verisi · **[Varsayım]** doğrulanmalı

## 0. Özet
- **Lastik: Michelin 95/80 R16 (Shell Eco-marathon Urban Concept).**
  - Ø558 mm, 95 mm genişlik, 500 kPa, yuvarlanma direnci 1,3 kg/t [Ürün: Michelin].
  - Anlas'ın 16" moped lastikleri (2.50/2.75-16) 80 mm genişlik kuralını (Madde 49c) sağlamıyor.
- **Teker:** 16×2.15 alüminyum jant + CNC 5 kollu merkez (karar). Telli jant, rotiller ve direksiyon kolu jantın içinde olduğu için Ackermann'ı %61'den %0–11'e düşürüyordu.
- **Göbek mimarisi** (senin fikrin):
  - Sabit porya içinde DAC35720033 çift sıra teker rulmanı.
  - Rulmana geçen dönen göbek flanşı (42CrMo4), 4×M10 saplama, PCD 80.
  - Kollu merkez flanşa cıvatalı.
  - Fren diski Ø160×3,5 rulmanın içeri tarafında, dönen taşıyıcıda.
  - Arkada flanşın ortası kamalı ve delik: dış mafsal saplaması geçer.
- **Michelin lastiğin şaseye etkisi:** teker merkezi y=115'te tutuldu. Yer yüksekliği 120 → **144 mm**, ağırlık merkezi +24 mm.
  - Süspansiyon iyileşti: roll merkezi 40 → **46 mm**, scrub 6,2 mm, mekanik iz 17,2 mm.
  - Ön teker–burun rayı boşluğu tam kilit + tam tümsekte 20,5 mm.
- **Testler (v2):**
  - Tüm parçalar 1,2g viraj / 3g çukur / 1g fren durumlarında SF ≥3,1.
  - Süspansiyonun tüm hareket ve direksiyon aralığında çakışma yok.
- **Köşe başına yaysız kütle** (salıncaklar hariç) ≈**7,1 kg**. v1'de 8,1 kg'dı.

## 1. Yerleşim (sol köşe, teker merkezine göre z; + dışa)
| Parça | z aralığı | Yarıçap | Not |
|---|---|---|---|
| Lastik | −47,5…+47,5 | 203–279 | Michelin 95/80 R16 |
| Jant 16×2.15 (BSD 406) | −33…+33 | 185–214 | Al, motosiklet tipi; tel delikleri kullanılmaz [Varsayım: profil] |
| Kollu merkez (dönen) | +47…+62, ayaklar +5…+62 | ≤184 | **Rot ucu halkasından (r=125, z≤+34) en az 13 mm dışarıda** |
| Göbek flanşı (dönen) | +40…+47 (+spigot +53) | ≤50 | 4×M10 PCD80, Ø40 merkezleme |
| Rulman DAC35720033 | −29,5…+3,5 | 17,5–36 | Poryada sabit |
| Porya yuvası | −34…+5,5 | 36–48 | 7075-T6 |
| Rotiller (GE 10 E) | alt −28 / üst −60 | 100 / 155 | Porya gözlerinde |
| Rot ucu (SIKAC 10 M) | +23 | 125 | Ön |
| Fren diski Ø160×3,5 | −50,5…−47 | 27–80 | Dönen taşıyıcıda; alt salıncağa en az 6,5 mm |
| Kaliper | ≈−69…−29 | 52–96 | Önde aksın arkasında; arkada aksın önünde (toe kolu arkada) |

## 2. Testler ve sonuçlar [Ölçüm]
Malzemeler:
- 7075-T6: akma 503 MPa
- 42CrMo4 ıslah: akma ≥650 MPa
- Hedef SF ≥2. Döner parçalarda yorulma ayrıca değerlendirildi.

Yük durumları (köşe, temas noktasında; Michelin R=274 ile):
| Durum | Ön | Arka |
|---|---|---|
| 3g çukur | 1464 N | 1717 N |
| 1,2g viraj (dış teker) | 1014 ↑ + 1217 yanal | 1099 ↑ + 1318 yanal |
| 1g fren | 710 ↑ + 710 boyuna (tork 194 N·m) | 351 + 351 |

### 2.1 Porya (7075-T6, v1) — rulman yuvası sabit, rotil/rot kuvvetleri gözlere, fren torku kaliper deliklerine
| Durum | σ maks | Yer | SF | Çökme |
|---|---|---|---|---|
| 3g çukur | 28 MPa | alt rotil gözü | 17,8 | 0,13 mm |
| **1,2g viraj** | **149 MPa** | alt kolun yuva çıkışı | **3,4** | 0,54 mm |
| 1g fren | 111 MPa | üst kol | 4,5 | 0,64 mm |

### 2.2 Kollu merkez (7075-T6) — rijit jant halkası + temas kolu; temas iki kol arasında ve kol altında
| Durum | v1 (1,80 kg) | **v2 (1,18 kg)** |
|---|---|---|
| Viraj, kollar arası | 79 MPa (SF 6,4) | 89 MPa (SF 5,6) |
| Viraj, kol altta | 72 MPa | 84 MPa (SF 6,0) |
| 3g çukur | 58 MPa | 74 MPa (SF 6,8) |
| Fren | 48 MPa | 56 MPa (SF 9,0) |
| **Göbek flanşıyla birlikte (gerçek yük yolu), viraj** | — | **161 MPa (SF 3,1)** |

### 2.3 Göbek flanşı (42CrMo4, v2.1: boyun Ø42, R5, flanş Ø100×7 oyuklu) — kollu merkezle birlikte, mil yuvası sabit
| Kesit | 1,2g viraj | 1g fren |
|---|---|---|
| Boyun–flanş radyusu R5 | **174 MPa** (SF 3,7) | 39 MPa |
| Boyun gövdesi | 88 MPa | 30 MPa |
| Flanş plakası | 94 MPa | 16 MPa |
| Rulman yuvası ucu | 732 MPa (rijit sabitleme tekilliği, gerçek değil) | 322 MPa (aynı) |

**Yorulma:** göbek dönerken viraj momenti her turda tam ters yükler. Yorulma sınırı 42CrMo4 ≈306 MPa (yüzey ve boyut katsayılı). 1,2g'de 174 MPa → SF_yorulma 1,76, sonsuz ömür. Normal sürüş (≤0,4g) ≈60 MPa.

**İterasyon notu (dürüst kayıt):** v2'nin ilk halinde (boyun Ø40, radyussuz) viraj tepesi 360 MPa idi. Radyus R4 + Ø42 + R5 ile düzeltildi. Delik duvarına yük uygulanan basit model 241 MPa veriyordu; gerçek yük yolu (montaj) 174 MPa.

### 2.4 El hesapları [Ölçüm]
| Kontrol | Sonuç |
|---|---|
| Rulman L10 (C≈35 kN [Varsayım, satıcıdan teyit]; tipik sürüş P≈2,6 kN) | 2569 milyon devir ≈ 4,5 milyon km |
| Rulman statik güvenlik (1,2g viraj, iki sıra basınç merkezi arası 55 mm) | s0 ≈1,9. Aynı rulman binek otomobillerde ≈3 kat yük taşıyor |
| Saplamalar 4×M10 10.9 (ön yük ≈34 kN) | Moment ek çekmesi 4,5 kN; fren torku kayma güvenliği 4,2 |
| Göbek boynu nominal (Ø42/26) | σ ≈75 MPa, τ ≈18 MPa |

### 2.5 Çakışma (süspansiyon −25/0/+20 mm × direksiyon ±50,5 mm)
| | Ön | Arka |
|---|---|---|
| En dar | alt salıncak ↔ disk **6,5 mm** | alt salıncak ↔ porya 7,1 mm |
| Salıncaklar ↔ porya (göz bölgesi hariç) | ≥6,8 mm | ≥7,1 mm |
| Rot / toe kolu ↔ kollu merkez | 44,5 mm | 107,8 mm |
| Amortisör ↔ kaliper | 29,1 mm | 30,6 mm |

Köşe içi (porya–disk–kaliper–kollu merkez–jant): çakışma yok (`cad model interference` OK).

### 2.6 CNC imalat kontrolü (`cad model dfm`, genel kurallar)
| Parça | Süreç | Sonuç |
|---|---|---|
| Göbek flanşı | Torna + delikler için hareketli takım | **OK** |
| Kollu merkez | 3 eksen freze, tek bağlama | **OK** (ince/uzun kol uyarıları) |
| Porya | 3 eksen | **FAILED**: eğik kollar 5 bağlama ve özel kesici ister |
| Porya | 5 eksen | 1 keskin iç köşe kaldı (radyus eklenecek), tek bağlama |

## 3. Hazır mı alalım, CNC mi?
| Parça | Öneri | Neden |
|---|---|---|
| Porya | **CNC** (7075-T6 bloktan) | Hazır parçalar uymuyor: otomobil porya/akslarının rotil aralığı, KPI ve kol konumları bizim noktalarla tutmuyor, üstelik dökme ve 3–5 kg. ATV poryaları hafif ama 10–12" teker ve başka bijon düzeni için; süspansiyonu baştan değiştirmek gerekirdi. **5 eksenli tezgâh ya da v3'te 3 eksene uygun düzlemsel tasarım.** |
| Göbek flanşı | **CNC torna** (42CrMo4 ıslah) | Arka kamalı delik aks saplamasıyla birlikte tasarlanmalı (DIN 5480; broşlama ya da tel erozyon). Hazır otomobil göbeği bizim PCD ve kama ile uymaz. |
| Kollu merkez | **CNC** (7075-T6, 30 mm plaka, 3 eksen) | Tasarım bize özel, tek bağlama, basit. |
| Disk taşıyıcı | CNC (7075) | Küçük torna parçası. |
| Rulman DAC35720033 | **Hazır** | Binek otomobil parçası, her yerde bulunur (SKF / FAG / Koyo muadili). |
| Jant 16×2.15 Al | **Hazır** | Motosiklet jantı. Profil ölçüsü alınınca kollu merkez ayakları ona göre işlenir. |
| Lastik | **Hazır** (Michelin, Shell Eco-marathon tedarik kanalı) | Takım kaydıyla temin; teyit edilecek. |
| Fren diski ve kaliper | **Hazır (kural şartı)** | Madde 51c: ticari disk/kaliper/ana silindir, disk ≥3 mm. Fren konusunda seçilecek. |
| Saplama/somun, rotil ve rot başları | Hazır | SKF GE 10 E, SIKAC 10 M, M10 10.9. |

**Özet:** taşıyıcı ve geometriyi belirleyen parçalar (porya, flanş, kollu merkez) CNC; standart ve sertifikalı parçalar (rulman, fren, jant, lastik, mafsal) hazır. 4 köşe için porya 4 adet (2 ön + 2 arka ayna), flanş 4 (2 ön + 2 arka), kollu merkez 4 (hepsi aynı).

## 4. Kütle (köşe başına, salıncaklar hariç)
| | v1 | **v2** |
|---|---|---|
| Porya | 0,77 | 0,77 |
| Göbek flanşı | 1,29 | **0,85** |
| Kollu merkez | 1,80 | **1,18** |
| Rulman / disk / taşıyıcı / kaliper | 1,28 | 1,28 [tahmin] |
| Jant + lastik + iç lastik | 2,70 | 2,70 [tahmin] |
| Bağlantı elemanları | 0,30 | 0,30 |
| **Toplam** | **8,1 kg** | **≈7,1 kg** |
Kollu merkez SF 3,1 ve porya SF 3,4 ile hâlâ pay var. Porya v3'te (3 eksene uygun) ≈0,2 kg daha inebilir.

## 5. Açık konular ve sonraki adımlar
1. **Jant seçimi ve profil ölçüsü:** iç yüz yarıçapı (≈185 [Varsayım]) ve kollu merkez ayaklarının radyal M6 bağlantısı jant gelince kesinleşir. Ayaklar iç lastik bandının altında kalır.
2. **Fren** (sıradaki konu): Ø160×≥3 mm ticari disk, küçük hidrolik kaliper, çift devre ana silindir, park freni (Madde 51). Tahmini gereken sıkma kuvveti ≈3,6 kN/ped (1g, ped yarıçapı 68 mm) → ≈75 bar.
3. **Porya v3:** 3 eksenli üretime uygun düzlemsel tasarım (iki bağlama), iç köşelere R≥3.
4. **Arka aks mili:** dış mafsal merkezi göbeğin içinde ≈z=425 → mil mafsal merkezleri arası 354 → ≈329 mm (tahrik raporu güncellenecek; motor ölçüleri gelince).
5. Rulman C/C0 değerlerini satıcıdan teyit; Michelin lastiğin jant genişliği önerisini Shell/Michelin föyünden teyit.

**Üretim sonrası testler:**
- Teker salgısı (≤0,5 mm)
- Rulman ön yük kontrolü
- Köşe statik yük (3g, kalıcı iz yok)
- Kollu merkez cıvata torku ve 50 km sonra tekrar kontrol
- Fren torku testi (%20 rampada durma, Madde 51g)

## Dosyalar
- `export/gobek_kosesi_on_v2.step`, `export/gobek_kosesi_arka_v2.step`: köşe montajları
- `export/porya_on.step`, `export/porya_arka.step`, `export/gobek_flansi_v2.step`, `export/kollu_merkez_v2.step`
- Kod: `src/gobek.py` (CAD), `src/porya_yukler.py`, `src/gobek_carpisma.py`, `src/gobek_el_hesap.py`
- FEA sonuçları: `fea/porya`, `fea/km_v1`, `fea/km_v2`, `fea/flans_v2`, `fea/gkm` (result.json / result.vtu)

Kaynaklar:
- [Michelin SEM lastik basınç ve Crr](https://thetiredigest.michelin.com/michelin-ultimate-energy-tire)
- [Michelin 95/80 R16 UC föy kopyası](https://www.scribd.com/doc/83596331/Michelin-95-80r16-Uc-Specs)
- [Anlas NR-27 2.50-16](https://www.tomoshop.nl/en-gb/anlas-nr-27-2-50-x-16-tire.html)
- [16×2.15 Al telli jant (WM)](https://motor-x.pages.dev/product/rim-spoked-wheel-rim-215x16-aluminum-mz)
