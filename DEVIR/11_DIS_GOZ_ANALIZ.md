# 11 — Dış göz analizi (6 Aralık 2026)

> Projeyi ilk kez gören biri gibi baktım. Kaynaklar: bu deponun tamamı (DEVIR 00–10, raporlar, `out/`, `src/`), şartname PDF'leri (`kurallar/`, metne çevrilip tarandı) ve `vaccino-showcase` deposu (PR #9'a kadar).
> Mekanik detay incelemesi daha önce yapılmıştı (`belgeler/Dis_Goz_Inceleme.md`, 2 Ara). Bu belge onu tekrar etmez; **proje bütünü, süreç ve kural uyumu** düzeyinde bakar.

## Genel kanı
Mekanik taraf, bir öğrenci takımı için çok iyi belgelenmiş: FEM doğrulaması, şartname madde numaraları, [VARSAYIM] etiketleri, kararların gerekçesi yazılı. Zayıf taraf mühendislik değil, **bilginin tek yerde toplanması ve takvimdeki kritik yol**. Geçen yıl araç değil test videosu eletti. Bu yıl da en büyük risk aynı yerde.

## Bulgular (önem sırasıyla)

### K1 — KRİTİK: "Tek kaynak" ilkesi daha ilk gün delinmiş — ✅ 6 Ara akşam kapandı (v8, sim_v7, sezon raporu depoda)
[Ölçüm] `vaccino-showcase` PR #9 (6 Ara) şunları gösteriyor, bu depoda **hiçbiri yok**:
- **Kabuk v8** (oval maske, "aslan pençesi" stoplar, VACCINO yazısı; `assets/design/v8_*.jpg`). Bu depoda en son sürüm v7.
- **"sim v7" paketi:** Teker oranları ön 8,5 / arka 11,2 kN/m, direksiyon stoperi ±24,5°, kabuk meshi, sensör çerçeveleri. Bu depodaki `sim/` hâlâ v3.2 geometrisinde ve `08`'e göre yay seçimi "yapılacak".
- Sitede "Güncel v8 STEP" ve "sezon durum raporu" adı geçiyor.
- Yazılım ekibinin işi: Gazebo'da 1:1 Polonya pisti, FAST-LIO2, Lanelet2, GPS kesinti testleri. **Kodun hiçbiri bu depoda değil.**

**Öneri:** v8 betikleri ve görselleri, sim v7 paketi ve yay kararı bu depoya alınmalı. Yazılım kodu ayrı depodaysa en azından adı ve durumu `03`'e yazılmalı. Aksi hâlde iki hesap birbirinin eski sürümü üzerinde çalışır.

### K2 — KRİTİK: İki hesap aynı dalı görmüyor — ✅ kapandı (seçenek a, CLAUDE.md)
[Ölçüm] Her Claude Code oturumu kendi `claude/...` dalında açılıyor ve yalnızca o dala push yapabiliyor. Diğer hesap `main`'den başlar; benim dalıma yazdığım şeyi **görmez**.
**Öneri (kaptan seçecek):**
- (a) İki hesaba da "`main`'e doğrudan push serbest" izni verilir, her oturum `git pull --rebase` + push ile biter. En basiti.
- (b) Her oturum sonunda dal PR ile `main`'e birleştirilir. Daha güvenli ama her seferinde onay ister.

### Y1 — YÜKSEK: Robotaksi test videosu kritik yolda ve henüz plan yok
- Geçen yıl elenme nedeni buydu. Yazılım durum listesinde "otonom rota takibi" ve "engel algılama" hâlâ **sıradaki iş**; konumlama sürüyor.
- Video için fiziksel araç gerekiyorsa, Vaccino'nun kabuk + şase + elektronik üretimi videodan önce bitmek zorunda. Bu hiçbir belgede tarihlenmemiş.
- **Öneri:** Geriye doğru takvim: Robotaksi video teslim tarihi → araç yürür hâlde olmalı tarihi → şase kaynağı, göbek CNC, fren, elektronik sipariş tarihleri. [VARSAYIM] 2026'daki PilotCar PC-2 platformu yedek test aracı olabilir; Özgün Araç kategorisinde videonun özgün araçla çekilmesi zorunlu mu, şartnameden bakılmalı.

### Y2 — YÜKSEK: Kabuk kütlesi büyük olasılıkla az hesaplanmış
- [Beyan] Kütle tablosunda kabuk ≈20 kg.
- [VARSAYIM, kaba hesap] `04`'teki istasyon tablosundan elips kesit yaklaşımıyla dış yüzey ≈6,8 m², camlar düşülünce ≈5,4 m² karbon:
  - 3 mm monolitik karbon (1,55 g/cm³): **≈25 kg**
  - 1,5 mm: ≈13 kg, 1,0 mm: ≈8 kg
  - Üstüne camlar (≈1,4 m², 4–5 mm PC, ≈7–8 kg), uç kapakları, insertler, destek ayakları, menteşe/kilit → toplam **≈35 kg** mertebesi.
- Mileage puanı doğrudan kütleye bağlı. Şasenin kendisi 25,7 kg; kabuğun şaseden ağır olması tasarım dengesini bozar.
- **Öneri:** Büyük paneller 2–3 kat karbon + köpük çekirdek (sandviç), 3 mm yalnızca bağlantı ve menteşe bölgelerinde. Konya'ya bu hedefle gidilmeli (ör. kabuk ≤15 kg). CAD'den gerçek alan ve kütle ölçülmeli (`08` madde 3).

### Y3 — YÜKSEK: Mileage'da otonom donanımın enerjisi
- Madde 56–57: Aksesuar aküsü yok, korna hariç her şey joulemetreden geçer.
- Jetson AGX Orin (15–60 W) + Hesai JT128 + ZED 2i + DC-DC kayıpları + NEMA 34 tutma akımı, Mileage koşusunda motor tüketiminin anlamlı bir kısmı olabilir.
- **Öneri:** Mimariye "Mileage modu" eklenmeli: otonom yığının 19 V ve 12 V beslemesini fiziksel olarak kesen anahtar/sigorta. Step motor sürücüsü enerjisiz, kavrama açık. Ayrıca Mileage'da otonom donanımın araçta kalıp kalmayacağı (kütle) kararlaştırılmalı.

### Y4 — YÜKSEK: Fren mimarisinin kural riski hâlâ açık
- Rev D (MC1 pedal + motorlu MC2 + mekik valf) iyi bir çözüm. Ama `Fren_ve_Elektrik_Mimari_v0.md` iki şart koymuştu: (1) mekik valf **piyasada satılan, belgeli** fren ürünü olmalı (51c), (2) organizatöre **yazılı teknik soru** sorulmalı (brake-by-wire algısı).
- Bunların yapıldığına dair kayıt yok. Teknik muayenede reddedilirse ADC'de otonom fren kalmaz.
- **Öneri:** Soruyu şimdi göndermek; cevabı `kurallar/`'a koymak.

### O1 — ORTA: Aydınlatma ve sürücü çıkışı kabukta tanımlı değil
- Madde 50: Ön far, **ön ve arka yön göstergeleri**, fren lambası, **arka konum lambası**, **dörtlü ikaz**; dış kenarlar araç kenarından ≤300 mm (50g). v7 tanımında far ve ışık bandı var, sinyal ve konum işlevi tanımlı değil. Işık bandı 50i ile bütün işlevleri üstlenebilir ama segmentli tasarlanmalı.
- Madde 30: İki kapıdan da kemer takılıyken <10 s çıkış; kapı **içten ve dıştan tek hareketle, aletsiz** açılmalı (30c). Kapı kolu ve kilit tasarlanmadı; tasarım bu kurala göre yapılmalı.
- Madde 52: Silecek ve bağımsız anahtarı (`08`'de yanlışlıkla Madde 46 yazıyor, doğrusu **52b–c**).

### O2 — ORTA: Elektronikteki "beş dakikalık" eksikler takvimi tutuyor
- Hücre kimyası: Bir voltmetreyle dolu hücre ölçümü (LFP ≈3,3–3,4 V). 15s dizilimin kurala uygunluğu buna bağlı.
- STM32 modeli, BMS modeli, SEM-G4 konnektör listesi. Bunlar olmadan kablo demeti, KTR donanım bölümü (20 puan) ve PCB işleri başlayamıyor.

### D1 — DÜŞÜK: Web sitesi tutarsızlıkları
- `README.md` hâlâ "Hub motor ve merkezi aktarma karşılaştırması" diyor (hub motor PR #6'da kaldırıldı).
- `platform/data/geometry.js` içindeki yerleşim rezervleri eski: "sol/sağ arka motor sürücüsü", "PC / araç bilgisayarı", "Batarya 9×5". Güncel: tek SEM-G4, Jetson AGX Orin, 15s3p.
- 3B araç hâlâ `vaccino_v31.glb` (mekanik); kabuk yalnızca görsel galeride.
- Depo herkese açık. İçinde gerçek CAD'den türetilmiş GLB var (STEP yok). Bilinçli bir kararsa sorun değil.

## Önerilen sıra (önümüzdeki 1–2 hafta)
1. K2 dal kararı → K1 eksik dosyaların depoya alınması (v8, sim v7, yazılım durumu).
2. Fren sorusu organizatöre (Y4) ve hücre voltaj ölçümü (O2): ikisi de bir gün sürmez.
3. Geriye doğru takvim (Y1): Robotaksi video tarihinden geriye üretim kilometre taşları.
4. Kabuk kütle hedefi ve laminat kararı Konya'ya gitmeden (Y2).
5. Mileage modu güç kesme (Y3) elektrik mimarisi v2'ye.
