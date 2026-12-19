# 19 — Şaft siparişi, coilover seçenekleri, MC2 aktüatörü (19 Ara 2026, Hesap A)

İstek (kaptan, doğrudan): "Şaftçıya güzel bir teknik çizim ve liste, her şey tek dosyada; Bursa küçük sanayide araştırma; coilover için ölçü değişikliği dahil araştırma (sert süspansiyondan kurtulmak); aktüatör için hazır kit, yoksa aktüatör + kabı; tam ölçüleri araştır, bulamadıklarında örnek ölçü." **Sipariş verilmedi.**
Etiketler: [Ölçüm] [Hesap] [VARSAYIM] [Ürün] [Beyan].

## 1. Şaft sipariş paketi → `cizim/Aks_Mili_Siparis_Paketi.pdf` (10 sayfa, yer imli)
- Kapak: iş özeti, çalışma koşulu (450 dev/dk, 32 N·m tepe, 149 N·m tasarım, açı ≤4,46°, dalma −1,63…+0,69), parça listesi (P4, P6, P7, P8, P9, P13, mafsal pimleri, mafsal), malzeme (42CrMo4 +QT çubuk, ham ölçüleriyle), kritik kurallar (Ø20 h7, Ø6 H8 pim mafsalla birlikte, DIN ISO 14 6×16×20 kayar kama ±10 mm, P8 kaması flanşla aynı mastar, kaynak yok), teslim kontrolü, atölyeye sorular.
- Bursa atölye aday tablosu (aşağıda §2), tahrik hattı görüntüleri, VCN-v12-500 montaj, P4/P6/P7/P8 Rev C paftaları, VCN-v12-505 mafsal.
- **PDF'in içine gömülü STEP ekleri:** `export/aks_mili/VAC-TAH-P{4,6,7,8}_*.step` (kama dişleri modellenmedi; resim geçerli). Betikler: `araclar/saft_step.py`, `araclar/saft_paketi_pdf.py`.
- Kütleler [Hesap]: P4 0,14 · P6 0,57 · P7 0,41 · P8 0,58 kg.

## 2. Bursa — gidilecek yerler (internetten; kapasiteler firma beyanı, doğrulanmadı)
| Firma | Yer | Neden |
|---|---|---|
| DBS CNC | Üçevler, Bursa Küçük Sanayi Sitesi (Nilüfer) | CNC torna Ø1–270, freze, dişli imalatı, yivli mil |
| Güvensan Makina | Bursa | Kama açma, dişli frezeleme, **broşlama** (P7 iç kama) |
| Ceyan Makina | Nilüfer | Dişli, CNC torna/freze, diş açma |
| Bursa CNC Torna | Nilüfer Çamlıca | Mil/burç/flanş, 5 eksen (göbek flanşı da) |
| Onur Torna-Freze | Küçük Sanayi Sitesi 4. Blok 19-21-23 | Klasik torna-freze |
| Yılşen Makine | Beşevler K.S.S. 79. Blok No:68, Nilüfer | Torna-freze |
| RHM Makina | konum doğrulanmadı | İç/dış kama kanalı |
| Önerler Isıl İşlem | Bursa OSB Turuncu Cad. 12 | Gerekirse ısıl işlem (çubuk +QT alınırsa gerekmez) |
Bursa'da kardan mili uzmanı bulunamadı (Uzman Kardan Konya'da); bizim iş mafsallı aks mili → torna + kama atölyesi yeterli. Sıra: DBS veya Ceyan (P6/P8 + torna) → iç kama yapamazlarsa Güvensan → P8 ile göbek flanşı FL-R aynı yerde ya da aynı mastarla.

## 3. Coilover: sert süspansiyondan kurtulmak
Sorun: DNM RCP2S 190×51 Türkiye'de yalnız 550 lb/in yayla var (`DEVIR/18`); MR 0,372/0,367 ile frekans ön 2,61 / arka 2,18 Hz (hedef ≈2,1). [Hesap, `out/kutle_v11.json`]

| Seçenek | Ne değişir | Sonuç [Hesap] | Artı | Eksi |
|---|---|---|---|---|
| **A. Hareket oranını düşür (önerilen)** | Alt amortisör kulağı salıncakta pivota doğru **ön 22 mm, arka 12 mm** kayar; üst braket eksen boyunca ön ≈7 mm yukarı/5 mm içeri, arka ≈5/5 mm (statik boy 190 aynı). `araclar/coilover_mr_v12.py` → `out/coilover_mr_v12.json` | MR ön 0,372→**0,297**, arka 0,367→**0,341**; 550 lb ile teker oranı 8,50 / 11,18 N/mm → **≈2,1 Hz** (eski hedefle aynı). Teker yolu kapasitesi 172 / 150 mm | Ürün aynı (Türkiye'de var), yalnız iki kulak/braket konumu; ek satın alma yok | Amortisör kuvveti ön ×1,25, arka ×1,08; alt salıncak eğilmesi kulak noktasında ≈+%16 (ön boru SF 2,29 → ≈1,97 tahmini, FEA ile teyit); salıncak paftaları VCN-v11-210 ve üst braketler değişir; çakışma taraması gerekir |
| B. Yayı değiştir | Geometri aynı; ön 350 lb, arka 450–500 lb ayrı yay | 2,09 / 2,0–2,1 Hz | Geometri bozulmaz | Türkiye'de bulunamadı. Yurt dışı: RockShox Metric coil 134 mm, 47,5–55 mm strok, 350 lb ≈ $34–45 [Ürün]. DNM yay iç çapı ile uyumu **doğrulanmadı** (Cane Creek yaylar 36,5 mm iç çap) |
| C. Daha uzun amortisör (200×55, 210×61…) | Bağlantı noktaları değişir | Tek başına frekansı düşürmez (yay sertliği MR² ile tekere gider); A ile birlikte strok payı verir | Daha çok yol | Daha büyük geometri değişikliği, kabukla/teker ile yer yok |
| D. 550 lb ile kal | — | 2,61 / 2,18 Hz | Hiç iş yok | Ön sert, konfor ve tutuş düşer |

**Öneri: A.** Küçük bir kulak kaydırmasıyla hedefe dönülüyor, yeni ürün gerekmiyor. Onay gelirse: salıncak ve üst braket CAD'i, salıncak FEA tekrar, köşe/tam araç çakışma taraması, VCN-v11-210 Rev C.

## 4. MC2 aktüatörü (otonom fren)
**Gereken [Hesap]:** Wilwood 7/8" MC'de 47,5 bar → **1,84 kN**; çalışma stroku ≈10 mm (balata boşluğu + hortum esnemesi; tam strok 28 mm); hızlı fren için 10 mm ≤0,25 s → **≥40 mm/s yükte** (≈75 W mekanik).

**Hazır kit:** Türkiye'de bulunamadı. Yurt dışında otonom araç dönüşümleri için CAN'lı aktüatörler var (Kar-Tech CAN actuator, AutonomouStuff), kuvvet/hız verisi yayımlanmamış, pahalı; önerilmez.
**Hazır lineer aktüatör (Türkiye):** 12 V 1500 N modelleri var (Hobi Mekatronik ₺2.250, Robotistan ₺2.695; **7 mm/s**). 1500 N'de hız 4–25 mm/s → 10 mm 0,4–2,5 s: **otonom fren için yavaş**. Hızlı modeller (Actuonix L16 vb.) 50–200 N: güçsüz.
**Öneri: kendimiz kuralım (hazır parçalardan):** SFU1605 bilyalı vida (Direnç.net 200 mm ≈₺582 KDV dahil [Ürün]) + BK12 sabit yatak + 57BLDC 24 V 200 W 0,64 N·m (tepe 1,9) + sürücü (BLD-750 sınıfı, yurt dışı ≈$245 kit) + HTD-3M 20T/40T kayış (2:1) + lineer pot ya da hat basınç sensörü.
- [Hesap] vida torku 1,28 N·m → **1,45 kN sürekli, ≈4,3 kN tepe**, vida 1500 dev/dk → **125 mm/s**. Enerji kesilince MC yayı geri iter (bilyalı vida kendini tutmaz) → fren bırakır (güvenli yön; acil durdurmada pedal MC1 zaten bağımsız).
- **Kap:** `rapor/plan/cizim/VCN-v12-445_mc2_aktuator_unitesi.pdf` (A2, kavram): A1 adaptör plaka 10 mm (MC flanşı 2×M8 oval ±42), A2 U kap 3 mm, A3 arka plaka 10 mm (BK12 + motor), A4 kapak 2 mm, A5 itme bloğu (dönme kilidi + pot kolu). Kuvvet halkası kap içinde kapalı → **`DEVIR/17`'deki "MC2 flanşı cıvatasız" bulgusu da bu plakayla çözülür.** Betik `araclar/mc2_aktuator_v12.py`.
- Örnek ölçüler [VARSAYIM]: SFU1605 somun Ø28/Ø48 flanş × 42, BK12 25×60×43 (eksen yük. 25), motor 57×57×100. Ürün gelince ölçülüp çizim güncellenir.
- **Yerleşim sorunu:** ünite MC flanşından ≈150 mm uzar; araçta MC2 flanşı x 170, kremayer x 271'de → **ünite kremayere girer**. MC2'nin yeri/yönü yeniden seçilmeli (ör. MC2'yi yan yatırmak ya da burunda alta almak). Karar ve CAD yerleşimi bir sonraki iş.

## 5. Açık / karar bekleyen
1. Coilover: A seçeneği onayı (sonra CAD + FEA + tarama).
2. MC2: önerilen kendin-kur ünite onayı ve MC2 yerleşim kararı; MC2 için Wilwood mu yerli 19,05 mm mi (`DEVIR/18`).
3. Şaft: atölye seçimi, fiyat/termin (paket hazır); mafsalların (norelem) önce alınması (pim deliği birlikte delinecek).

## 6. Güncelleme — 19 Ara gece (kaptan kararları)
### 6.1 Coilover seçenek A uygulandı
- Hardpoint'ler iki kinematik json'da güncellendi (`coilover_onceki` alanında eskisi), MR 0,297 / 0,341. Frekans [Hesap, `out/kutle_v11.json`]: **ön 2,13 / arka 2,04 Hz** (monolitik kabuk), sandviçte 2,17 / 2,11.
- Mafsal açıları ✓ (coilover gözü ≤1,34°), ön köşe taraması 110 poz **0 çakışma** (`out/kose_tarama_v12.json`).
- Amortisör kuvveti [Hesap, `out/susp_yukler.json`]: statik 1,31 kN, 3 g çukur 3,92 kN (ön).
- Alt salıncak FEA: netgen ağ örülemedi (4,5–7 mm). Oransal tahmin: kulak noktasında eğilme +%16 → boru SF ≈1,97 (Rev B 2,29). **Açık:** FEA tekrar (kulak–boru birleşimini sadeleştirip).
- Pafta: VCN-v11-210 **Rev C**. Üst braketler (amortisor_ust_braketi) hardpoint'ten üretiliyor, tam araç zinciriyle doğrulanacak.

**Bisiklet coilover'ı güvenli mi? [Hesap + değerlendirme]** DH/enduro coilover'lar (DNM RCP2S) bisiklette sürücü + bisiklet ≈100 kg, kaldıraç oranı 2,5–3,2 ile çalışır: statik amortisör kuvveti ≈2,5–3 kN, iniş darbelerinde 3–5 katı. Bizde statik 1,3 kN, 3 g'de 3,9 kN → **bisikletteki çalışma aralığının içinde**. Formula Student ve Shell takımlarında da MTB amortisörleri yaygın. Dikkat edilecekler: (1) amortisör yalnız eksenel yük görmeli — göz cıvataları eksene dik (B2) ✓, yan yük yok; (2) göz burçları (DU) bakım ister; (3) tam çökmede lastik tampon var, yine de 3 g'de strok payı kontrol edilmeli; (4) yay ön yükü yalnız sürüş yüksekliği için, sertlik için değil. Sonuç: mantıklı ve güvenli; ilk sürüşte burç boşluğu ve çökme ölçülmeli.

### 6.2 MC2 aktüatörü — kendin-kur ünite onaylandı, yerleşim kararı
- **Yerleşim (önerim, CAD'e işlendi):** ünite **enine** — eksen x 110, y 60; MC flanşı z 0, gövde +z (sol), aktüatör −z (sağ). Burunda B001 (x 0) ve B019 (x 175) taban borularının üstünde 6 mm taban plakası (yarım kelepçeli, kaynaksız). Kremayerden (x 271) uzak. Hat yolları yeniden çizildi. `src/fren.py` (MC2), `src/mc2_aktuator.py` (geometri).
- **MC2 ana merkez: Wilwood 260-14957 (MC1 ile aynı)** öneriyorum — ölçüleri belli, MC1 ile ortak yedek, kompakt hazne. Yerli 19,05 mm (Peugeot 106 vb.) daha ucuz ve aktüatöre daha az kuvvet ister (1,35 kN) ama flanş/hazne ölçüleri bilinmiyor ve servo flanşlı; A1 adaptör plakası değiştirilerek sonradan geçilebilir.
- **Çizimler:** VCN-v12-445 montaj (Rev B) + **VCN-v12-445-A1/A2/A3/A5 parça paftaları** (`rapor/plan/cizim/VCN-v12-445_mc2_aktuator_parcalari.pdf`) + VCN-v12-440 **Rev B taban plakası**. Hepsi toplu pakette (34 sayfa).
- **Nasıl yapılır (sıra):** 1) satın alma parçaları gelir → ölçüleri (somun flanşı, BK12 delikleri, motor flanşı) paftalara işlenir; 2) A1, A3 lazer/su jeti + delik; A2 sac açınım + 2 büküm; A5 torna + freze; taban plakası lazer + bloklar; 3) montaj: BK12 → A3, vida + somun + A5, U kap A1–A3 arası, motor + kayış (gerdirme oval deliklerle), MC → A1; 4) tezgâhta test: basınç sensörüyle 0–50 bar, 10 mm yolun süresi (hedef ≤0,25 s), enerji kesilince geri dönüş.

**Satın alma listesi (fiyatlar doğrulanmadı, sipariş yok):**
| Parça | Adet | Kaynak | Not |
|---|---|---|---|
| Wilwood 260-14957 tandem 7/8" | 1 | (MC1 ile aynı sipariş) | ya da yerli 19,05 (DEVIR/18) |
| SFU1605 bilyalı vida 200 mm + somun | 1 | Direnç.net "SFU1605 Vidalı Mil - 200mm" ≈₺582 KDV dahil | boyu 200 yeterli (kullanılan ≈170) |
| BK12 sabit yatak (+ isteğe BF12) | 1 | CNC/3D yazıcı parça satıcıları | Türkiye fiyatı bulunamadı |
| 57BLDC 24 V 200 W (0,64 N·m, tepe 1,9) + sürücü BLD-750 sınıfı | 1 | ATO kit ≈$245 (yurt dışı) | Türkiye karşılığı aranacak |
| HTD-3M kasnak 20T (Ø8 delik) + 40T (Ø10 delik) + kayış 9 mm | 1 set | CNC parça satıcıları | merkez arası 66 mm |
| Lineer potansiyometre 50 mm veya hat basınç sensörü 0–100 bar | 1 | elektronik listede var | geri besleme |
| 6061 levha 10 mm (A1, A3), 6 mm (taban), 5754 sac 3 mm (A2), 2 mm (kapak), 7075 Ø50 (A5) | — | yerel | |

### 6.3 Şaft — Pazartesi ziyareti için
Paket sipariş seviyesinde: ölçüler, toleranslar, malzeme, kontrol listesi ve sorular hazır. Gitmeden: (1) norelem mafsalları (4 + 2 yedek) sipariş/temin — pim delikleri mafsalla birlikte delinecek; (2) orijinal aks milini yanınıza alın (P4); (3) P8 ile göbek flanşı aynı yere ya da aynı mastarla; (4) fiyat + termin + malzeme sertifikası isteyin. Mafsal pimi boyu mafsal gelince kesinleşir (paftada not var).

### 6.4 Sunum klasörü
`export/Vaccino_Sunum_{1..4}.zip` — dördünü indirip aynı yere açın, `Vaccino_Sunum/00_BASLA_BURADAN.html` açılır. Zincir bitince görseller ve çizim paketi yeniden üretilip zip'ler güncellenecek.

### 6.5 Zincir bulguları ve düzeltmeler (19 Ara gece)
İlk V12 zinciri (coilover A + MC2 enine + mafsal 20/42/82) 4 yeni gerçek çakışma buldu [Ölçüm, B-rep], hepsi düzeltildi:
1. **Ön alt salıncak kulak tabanı ↔ coilover gözü 521 mm³:** A'da göz radyal kaydırılınca 6 mm alçalmıştı. Düzeltme: göz yüksekliği sabit (y 41), yalnız z boyunca içeri — **ön SH_L z 375 → 348,4 (26,6 mm), arka 395 → 379,7 (15,3 mm)**; MR aynı (0,297 / 0,341). Kulak noktasında eğilme +%19 → boru SF ≈1,92 [Hesap, oransal]. Köşe taraması yeniden 0 çakışma.
2. **MC2 motoru arka plakanın içinden geçiyordu (19,9 cm³):** Rev C düzen — BK12 ve motor flanşı A3'ün İÇ yüzünde, kasnaklar dışarıda; itme çubuğu yalnız MC dışında; kasnak delikleri; kızak yarığı kulak stroku boyunca. Ünite parça çakışması 0.
3. **Kardan körüğü ↔ Ø42 mafsal (1,47 cm³ ×4):** körük kelepçe iç çapı mafsal göbeğine (Ø42) büyütüldü.
4. Taban plakası dayama bloğu A3 ile çakışıyordu: blok z −120 → −100.
Zincir yeniden koşuluyor; sonuç KRONOLOJİ'de.
