# 15 — Ürün adayları: rot başı, fren seti, kremayer (12 Ara 2026, Hesap A)

> **14 Ara güncellemesi: kaptan önerilen ürünleri tasarım için onayladı** (rot başı SIKAC 10 M, kaliper PS-1, disk Ø160×4,8, tandem 260-14957; 13 Ara'da kremayer Kaz). **Sipariş verilmedi, fiyat ve stok doğrulanmadı.** Aşağıdaki aday tabloları karşılaştırma kaydı olarak kalıyor.
> Fiyat, stok ve teslim süresi bu turda doğrulanmadı. Katalog verisi dağıtıcı sayfalarından okundu: [Ürün: kaynak]. Kaynak listesi en altta.
> Şartlar bizim v11 geometrimizden: `out/mafsal_aci_v11.json` (12 Ara, B1/B2 sonrası) [Ölçüm, kinematik].

## 1. Rot başı (ön rot dış ucu + arka toe kolu dış ucu, ×4)

> **SEÇİLDİ (14 Ara, kaptan): SKF SIKAC 10 M** (sağ dişli), sol dişli eşi **SILKAC 10 M**.
> - **Açık iş: 13° eğim değeri bu kod için teyitsiz.** SKF ve dağıtıcı sayfaları 14 Ara'da okunamadı (RS 403, SKF ürün sayfası betikle yükleniyor, katalog PDF bağlantısı kırık). CAD modeli (`src/suspansiyon_cad.py` `rot_basi`) hâlâ [VARSAYIM] ölçülerle: gövde gözü Ø24 × 13, iç bilezik 14 geniş, Ø10,2 delik. Ürün elde ya da SKF kataloğunda: eğim α, iç bilezik B, gövde C, d2 ölçülmeli. α < 11,0° çıkarsa (ön rot dış ihtiyacı [Hesap, `out/mafsal_aci_v11.json`]) ara burç konikliği artırılır ya da yüksek açılı rot başına geçilir.
> - Kaz kremayeri rot ucu 1/4-28 UNF; rot borusu–SIKAC (M10) arasında adaptör gerekli (açık iş, §3).

**Şart (v11 B1 sonrası):** M10 cıvata, çift kesme (porya çatalı 28 mm aralık), iç bilezik ≤14 mm genişlik [model]; gereken eğim ön 10,6°, arka 8,1° (yaylanma ±25 × tam dönüş). Yüksek açılı ara burçlar (konik, 7 mm/yan) bizde CNC'de yapılır, ürüne bağlı değil. Rot gövdesine dişli bağlantı: ön rot ve arka toe kolu boru, uçlarında sağ/sol diş (toe ayarı).

| Aday | Tip | Delik / diş | İç bilezik | Eğim (katalog) | Yük | Artı | Eksi |
|---|---|---|---|---|---|---|---|
| **SKF SIKAC 10 M** (modeldeki) | dişi, sağ, bakımlı (yağdanlık) | 10 / M10×1,5 | 14 mm | 13° (aynı aileden SIKB 10 F listesi; bu kod için doğrulanmadı) | dinamik 10 kN, statik 12,2 kN | Avrupa'da kolay bulunur (RS), DIN 71412 / ISO 8139 | Eğim değeri bu kod için teyitsiz; sol dişli eşi (SILKAC) ayrı sipariş |
| SKF SALKAC 10 M | erkek, sağ | 10 / M10×1,5 | 14 mm | ≈13° (aile) | ≈SIKAC | Rot borusuna somunla kontra | Rot borusu içten dişli olmalı |
| Aurora CM-M10 | erkek, ekonomik seri | 10 / M10×1,5 | — (doğrulanmadı) | **26°** (dağıtıcı listesi) | — | Yüksek eğim: ara burçsuz bile yeterli | Ekonomik seri (boşluk/ömür), metrik stok Türkiye'de belirsiz |
| Timken/IES MM-M10 | erkek, hassas | 10 / M10×1,5 | 14 mm (bilye) | 17° (çatal montajlı) | — | Hassas seri, gövde 10,5 mm | Bulunabilirlik teyitsiz |

**Karar için:** (1) Eğim 13° olan ürünle bizim 10,6° payı yalnız 2,4°; ara burçlar bunu artırır ama katalog değeri teyit edilmeli. (2) İç bilezik genişliği 14 mm değilse porya çatal aralığı (28) ve burç boyu yeniden çizilir (`src/gobek.py` `ROT_CATAL`).

## 2. Fren seti (madde 51: 4 disk, ticari disk/kaliper/ana silindir, disk ≥3 mm, bağımsız ya da X devre, en çok 2 ana silindir)

**Şart:** 4 kaliper, disk Ø160 (porya kaliper kulağı mevcut), MC1 pedal + MC2 motorlu = 2 ana silindir → **her ikisi tandem olmalı** (51d bağımsız devre + 51e en çok 2 ana silindir). Mekik valf ×2 (organizatör sorusu taslakta, gönderilmedi).

> **SEÇİLDİ (14 Ara, kaptan): Wilwood PS-1 ×4, disk Ø160 × 4,8 mm ×4, Wilwood compact tandem 260-14957 (7/8") ×2.** CAD'e işlendi (`src/gobek.py` `kaliper`, `PS1`; `src/fren.py` `MC`), hesap `elektrik/hesap_fren_v11.py` → `out/fren_v11.json`.
> - **PS-1 katalog ölçüleri [Ürün: Wilwood FL40, rev 01-12-15]:** piston 1,00" (120-5453 RH / 120-5456 LH; 1/8-27 NPT giriş, Ø8,1 kulak deliği) ya da 1,12" (120-8373 / 120-8374; M10×1,25 giriş, M8×1,25 dişli kulak). Disk çapı 6–9", genişlik 0,15–0,20" (çizimde 0,19" = 4,8). Bağlantı 2 kulak, aralık 2,50" (63,5), kulak 0,41" (10,4), boss Ø0,80" (20,3), bağlama yüzü disk ortasından 0,83" (21,1), delik çizgisi D1 = disk yarıçapı − 1,22" (30,9) → Ø160'ta 49,1. Boy 3,79" (96,3), dış yarıçap disk + 24,5. Balata 150-4091, 2,66 × 1,00 × 0,30" (67,6 × 25,4 × 7,6), üstü disk dış çapıyla hizalı. Kütle 0,93 lb (0,42 kg).
> - **KARAR (14 Ara öğleden sonra, kaptan): dört kaliper aynı çap → 1,12" (120-8373 RH / 120-8374 LH) ×4.** Gerekçe [Hesap]: aynı basınçta 1,00"dan %25 fazla tork → 0,8 g için ana silindir itmesi 1450 N (1,00" ile 1819 N), hat 37,4 bar (46,9), MC2 aktüatörü %20 hafif; metrik M10×1,25 giriş ve M8 dişli kulak (NPT adaptörü, somun yok). Kilitlenme iki çapta da aynı (arka, 0,74 g). Pedal 5,5:1 korundu (en az 5,0 gerekli): ayak 264 N @0,8 g, 99 N @0,3 g, park %20: 9,2 bar / 65 N, MC stroku 8,6 / 27,9 mm, pedal yolu ≈47 mm. Arka kilit 0,74 g < hedef 0,8 g: istenirse arka hatta ayarlı oransal valf ile düzeltilebilir (ayrı ürün, şimdilik yok).
> - Önceki öneri (karşılaştırma kaydı): ön 1,12" (120-8373/74), arka 1,00" (120-5453/56). Tandem iki devreye aynı basıncı verir; dört kaliper aynı olursa kurulu dağılım %50 ön, 0,8 g'de ideal %60 → arka 0,74 g'de kilitlenir. Ön 1,12 / arka 1,00 ile %55,6 ön, arka kilit 0,81 g (μ lastik 0,9 [VARSAYIM]). Piston çapı seçimi de sipariş öncesi kaptan onayına açık.
> - **260-14957 [Ürün: Wilwood FL467, rev 05-30-2025]:** 7/8" (alan 3,88 cm²), strok 1,10" (27,9), flanştan boy 6,55" (166,4), bore ekseninden yükseklik 3,03" (77,0), oval delikli flanş cıvata aralığı 3,22–3,40" (81,8–86,4), her devrede iki çıkış (iki yandan), entegre rezervuar, itme çubuklu. Siyah: 260-14957-BK, krom: -P. Aile kütlesi ≈3 lb. **Katalogda olmayan** (gövde çapı, rezervuar genişliği/boyu, flanş dış ölçüsü, çıkış dişi) CAD'de [VARSAYIM]; ürün gelince ölçülecek.
> - **Pedal oranı 4:1 → 5,5:1** (7/8" ile). Dört 1,12" kaliperle (güncel): 0,8 g'de hat 37,4 bar, MC itmesi 1,45 kN, ayak ≈264 N; 0,3 g'de ≈99 N; park (%20 eğim) ≈65 N; MC stroku 8,6 / 27,9 mm, pedal yolu ≈47 mm. (Ön 1,12 / arka 1,00 karışık düzende: 41,6 bar, 293 N, 44 mm.) [Hesap; balata boşluğu ve hortum genleşmesi VARSAYIM].
> - **ORANSAL VALF (14 Ara akşam, kaptan: "Valfi ekle"): Wilwood 260-8419 ayarlı oransal valf (topuzlu), arka devrede, mekik valften sonra** (MC1 ve MC2'yi birlikte düzeltir).
>   - [Ürün: Wilwood DS-488B rev 06-25-12 + ürün sayfası]: en çok %57 basınç düşürme, ayar 150–1200 psi, giriş/çıkış 1/8-27 NPT (3/8-24 ters havşa adaptör ×2 dahil), 2 × Ø0,250" yan delik aralık 1,00", 5,2 oz (147 g). Gövde/topuz ölçüleri katalogda yok [VARSAYIM 51×25×25, topuz Ø28×20]. Valf eğrisi katalogda yok: diz noktası ayarlı, diz üstü eğim 0,43 varsaydım [VARSAYIM].
>   - 51c: madde disk, kaliper ve ana silindirin piyasada satılan ürün olmasını istiyor; valf de ticari ürün (üretici belgesi DS-488B). Kurallarda oransal valfi yasaklayan madde yok. Ayar topuzu ayardan sonra telle kilitlenir (sürücü erişimi dışında, burunda).
>   - CAD: `src/fren.py` `oransal_valf()` x 530–581, y 70, z 80, arka ana hat iki parçaya bölündü (`fren_hatlari_arka_valf_girisi` → valf → `fren_hatlari_arka_ana`); 6 mm Al braket mekik valf braketine bitişik.
>   - **Sonuç [Hesap, `out/fren_v11.json` `oransal_valf`]:** başlangıç ayarı **175 psi (12,1 bar)** → **ilk kilitlenen ön aks, 0,867 g** (valfsiz: arka, 0,74 g). μ lastik duyarlılığı: 0,7 → ön 0,64 g; 0,8 → ön 0,75 g; 1,0 → ön 0,995 g; dördünde de ön önce kilitlenir. 230 psi'de 0,90 g'ye çıkıyor ama μ 1,0'da arka önce kilitleniyor; 300 psi ve üstünde arka önce (0,86 → 0,74 g).
>   - 0,8 g'de: ön 47,5 bar, arka 27,3 bar (ön pay %63,5), MC itmesi 1841 N → **pedal 5,5:1 ile ayak ≈335 N** (0,3 g: 104 N; park %20: 9,2 bar dizin altında, valf etkilemez, 65 N). 300 N hedefi için 6,5:1 gerekirdi (MC1 direksiyon kardanına yaklaşır); oran 5,5'te bırakıldı. MC2 itmesi 0,8 g'de 1,84 kN, 0,3 g'de 0,57 kN.
> - MC2 aktüatörü (valfsiz hesap) 0,8 g için ≈1,6 kN itme isterdi (5/8" ile ≈1,0 kN idi). Aktüatör ve mekik valf organizatör cevabını bekliyor; organizatör sorusu taslak, gönderilmedi.

### 2a. Kaliper (×4)
| Aday | Piston | Disk | Kütle | Bağlantı | Not |
|---|---|---|---|---|---|
| **Wilwood PS-1** | 2 piston, Ø1,00" ya da Ø1,12" | 0,15–0,20" (3,8–5,1 mm), disk çapı 6–9" (152–229 mm) → **Ø160 uyar** | 0,93 lb (0,42 kg) | 2,50" (63,5 mm) bağlantı aralığı, 1,22" yükseklik | Sol/sağ ayrı kod; 0,19" disk için ayrı kod; Türkiye stoku teyitsiz |
| Wilwood billet kart kaliperi | 2 piston, 1,00" | 0,18–0,19" | — | — | Kart pazarı, PS-1'e benzer |
| Ticari kart kaliperi (CRG / OTK / Righetti) | 2–4 piston | kart diski (genelde 4–5 mm, Ø150–206) | — | marka özel | Yedek parça kolay; bağlantı ölçüleri ürüne göre çizilir |

### 2b. Disk (×4)
- Ticari kart diski Ø160–180 × 4–5 mm; ya da Wilwood PS-1 ile uyumlu 0,19" (4,8 mm) disk. **Modeldeki Ø160 × 3,5 disk değişir** (51c ≥3 mm sağlanıyor; ama kaliper 3,8 mm altı disk kabul etmiyor). Delik çemberi ürüne göre: disk taşıyıcı CNC'den önce.

### 2c. Ana silindir (MC1 pedal, MC2 motorlu; ikisi de tandem)
| Aday | Tip | Çap | Strok | Not |
|---|---|---|---|---|
| **Wilwood compact tandem 260-14957** | tandem, 2 çıkış, Al | 7/8" (alan 0,600 in² = 3,87 cm²) | 1,10" (27,9 mm) | 6,55" boy, itme çubuklu; fiyat listeleri 320–590 $ arası (doğrulanmadı) |
| Wilwood tandem, daha küçük çap (aynı seri "dört çap") | tandem | doğrulanmadı | 1,10" | Küçük çap = aynı pedal kuvvetiyle daha yüksek basınç; varsa tercih |
| Tilton 78 serisi (5/8"–1") | **tek çıkış** | 5/8"… | 1,1" | **Uygun değil:** tek çıkışlı; 51d + 51e ile bizim mimaride 3 silindir gerekir |

**Karar için:** pedal oranı ve basınç hesabı seçilen MC çapına göre yeniden yapılacak (7/8" ile ≈53 bar ön [Hesap, DEVIR/14]). MC2 aktüatörü ve mekik valf, organizatör cevabından önce alınmamalı.

## 3. Direksiyon kremayeri

> **SEÇİLDİ (13 Ara, kaptan): Kaz Technologies FSAE rack** (strok 82,6 mm, 4,71"/tur). Porya direksiyon kolu 113,9 mm'ye kısaltıldı (`DEVIR/16`).
> **Ürün şartları (sipariş öncesi ürün sayfasından teyit):**
> - **Kremayer uç mafsalı (iç rot mafsalı) en az 16,7° sapma vermeli** [Hesap, `out/mafsal_aci_v11.json` rot_ic: +25 mm yaylanma, tam dönüş]. Hazır uç bunu vermiyorsa yüksek açılı rot başı ya da ara burç.
> - Kullanılabilir strok ≥ 80,5 mm (±40,27; her uçta 1 mm stoper payı) [VARSAYIM pay].
> - Rot ucu dişi 1/4-28 UNF (Kaz) → rot ve SIKAC 10 M (M10) arasında adaptör ya da uygun rot başı seçimi.
> - **15 Ara — adaptör tasarlandı ve Kaz ölçüleri okundu.**
>   - [Ürün: Kaz ETG-0215.A.00, ETG-0234.C.00, kaztechnologies.com/steering-rack]: kremayer uçları **dişi** 1/4-28 ("internal threaded rack extensions"), uç yüzleri arası **15,225" (386,7 mm)**, Ø0,875 uzatma; kremayerle Al çatal (yarık 0,50", delik Ø0,328", pim merkezi taban yüzünden 0,80") + 1/4" top hat + cıvata gelir; 3 lb.
>   - İç mafsal: çatal pimi dikey konursa 16,7°'nin yatay kısmı (13,4°) pim etrafında serbest; rot başına düşey **10,05°** kalır [Hesap]. 1/4" rot başı (erkek 1/4-28 sap) ≥ ±10,1° düşey sapma vermeli (top hat ile).
>   - Adaptör **VCN-v11-410** (`src/rot_adaptor.py`): 42CrMo4 +QT SW17 × 44, dişi 1/4-28 UNF sağ | dişi M10×1,25 SOL; rot Ø14 iç uç M10 sol, dış uç M10 sağ → SIKAC: rot döndürülerek toe ayarı (2,5 mm/tur). 2,1 kN'da adaptör 11 MPa, 1/4-28 sap 90 MPa [Hesap].
>   - **15 Ara öğleden sonra — KARAR UYGULANDI (kaptan: "Mafsalı Kaz'a göre taşı"):** TRi = (330,0; 86,81; ±213,68) [`out/kaz_tri_v11.json`]. x 350,4 → 330: x 350'de Ø14 rot −25 mm yaylanma + tam iç kilitte fren diskine değiyordu (13,9 mm³), x 330'da boşluk 3,5 mm. Porya kolu 113,9 mm korundu (porya dış ölçüsü aynı, yalnız rot cebi → CNC PO-F **Rev E**). Dış/iç teker 20,52° / 22,62°, **R 5,706 m ✓ (madde 47)**, Ackermann %45,4, bump steer ±0,239° (hedef 0,15 [VARSAYIM]; kaptan kararıyla ≤0,25 kabul), SIKAC 8,08° (önce 11,0°; sınır 13°), rot iç 14,13°, rot gözü–pim 341,1 mm, rot çubuğu Ø14 × 269,3 (VCN-v11-420; SIKAC gövde payı 23 mm [VARSAYIM]). Köşe taraması 110 poz 0 çakışma; zincir 10 temiz. Aşağıdaki bulgu metni karar öncesi kayıttır.
>   - **BULGU (karar öncesi):** Kaz ile iç mafsal merkezi z ≈ ±213,7'ye gelir; tasarım TRi ±333 → **her yanda 119 mm eksik** (`out/kaz_tri_uyum.json`). 13 Ara karşılaştırması yalnız stroku karşılaştırmıştı, kremayer boyu kontrol edilmemişti (benim hatam).
>     - TRi'yi Kaz'ın doğal konumuna almak: bump steer ±0,24°'ye çıkar (hedef 0,15 [VARSAYIM]; şimdi 0,05), en iyi y ≈ 86–87, x etkisiz; rot ≈ 340 mm; Ackermann ve dönüş yarıçapı yeniden hesaplanmalı.
>     - TRi ±333'te kalıp 1/4-28'e vidalı ≈119 mm uzatma: 2,1 kN'da ≈75 N·m eğilme → **yapısal olarak olmaz**.
>     - Diğer yollar: uzatmayı ikinci yatakla taşıyan özel kremayer gövdesi / daha uzun kremayer; ya da iç salıncak pivotlarını yeniden çözüp TRi'yi kısa rotla uyumlu yapmak (büyük değişiklik).
> - Kötüye kullanım yükü: rot / kremayer ≈2,1 kN (simite 250 N [VARSAYIM]); rot başı ve kremayer kapasitesi bundan büyük olmalı.
> - Rot dış ucu (SIKAC 10 M sınıfı) ≥ 11,0° (sınır 13° [VARSAYIM]).

**Şart (v11, bugünkü kol):** toplam strok **≈96 mm** (±48; Ackermann iç 23,6° / dış 20,7°, madde 47 R ≤ 6 m, bizde 5,65 m). *13 Ara düzeltmesi: ilk yazılan ≥103 mm, mafsal taramasının iki yönü de iç teker açısıyla taramasından geliyordu; gerçek ihtiyaç dış teker 20,7° için ±48,0 mm [Hesap, `out/kol_kisalt_v11.json`]. Kaptan kararı (13 Ara): hazır kremayer + kısa kol → `DEVIR/16_KREMAYER_KISA_KOL_v11.md`.*, iç rot mafsalı eksenel bilyeli ≥13,2° sapma (`out/mafsal_aci_v11.json` rot_ic), merkez çıkışlı (rot iç noktaları TRi z ±333).

| Aday | Toplam strok | Hız | Not |
|---|---|---|---|
| Kaz Technologies FSAE rack | 3,25" = **82,6 mm** | 4,71"/tur | 1/4-28 rot ucu; **strok yetmez** |
| Pegasus kart/formula rack (9 diş pinyon) | ≈3" = **76 mm** | 2,54"/tur (7 diş: 50 mm/tur) | Ara burçla strok sınırlanabilir, artırılamaz; **strok yetmez** |
| NARRco Mk II | doğrulanmadı (kılavuz s. 6–9) | — | Kılavuzdan okunmalı |
| Kendi üretim: ticari pinyon + kremayer dişli (m1,5–2) | serbest (≥110 mm) | seçilen pinyona göre | Gövde, yatak ve iç mafsal bizde; TEKNOFEST özgün araç puanına artı |

**Önemli [Hesap, yaklaşık]:** 76–83 mm stroklu hazır kremayerlerle mevcut porya kolu boyunda iç teker ≈17–18°'ye çıkar, dış teker dönüş yarıçapı ≈7,5 m olur → **madde 47 (≤6 m) sağlanmaz.** Hazır kremayer seçilirse porya direksiyon kolu kısaltılmalı (rot gözü TRo kingpine yaklaşır; bump steer, mafsal açıları ve kremayer kuvveti yeniden hesaplanır) ya da strok uzatılmış sürüm istenmeli.

## Kaynaklar (dağıtıcı/üretici sayfaları, 12 Ara 2026'da arandı)
- SKF SIKAC/SALKAC M10: https://uk.rs-online.com/web/p/rod-ends/2322776 · https://uk.rs-online.com/web/p/rod-ends/2322775 · SIKB 10 F (13°): https://uk.rs-online.com/web/p/rod-ends/2322781
- Aurora CM-M10: https://www.applied.com/c-brands/c-aurora-bearing-co-/cm-m10/CM-M-Series-General-Purpose-Economy-Male-Rod-End/p/102088859
- Timken MM-M10: https://cad.timken.com/item/metric-rod-ends/ies-male-rod-ends-metric-general-purpose-precision/mm-m10
- Wilwood PS-1: https://www.wilwood.com/PDF/Flyers/fl40.pdf · https://www.kartek.com/parts/ps-1-two-piston-brake-caliper-left-hand-019-rotor-width-uses-18-27-npt-fittings.html
- Wilwood compact tandem: https://wilwood.com/PDF/Flyers/fl467.pdf · https://shop.wilwood.com/blogs/news/tandem-master-cylinders-from-wilwood
- Tilton 78: https://tiltonracing.com/?p=9432 · https://www.pegasusautoracing.com/2019/127.pdf
- Kaz rack: https://kaztechnologies.com/steering-rack · Pegasus rack: https://www.pegasusautoracing.com/productdetails.asp?RecID=3091 · NARRco: https://cdn.shopify.com/s/files/1/0368/1989/files/NARRco_Rack_Mk_II_11.4_T15_191221.pdf
