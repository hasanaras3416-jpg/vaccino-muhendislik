# 23 — V13 üst şase (Aşama 2) taslağı ve net kütle (27 Ara 2026)

> ⛔ **27 Ara: genişlik, kabuk ve kafes kararı değişti. Geçerli olan `DEVIR/24` (Rev C, 1010 mm).**

Kaptan: "üst şase eklendiğinde nasıl olacak; ağırlık çok artıyor, net sayıyı görelim; üst şaseyi de 30 mm çapta boru ile yapalım, yine aynı olsun." Kabuk işi (`DEVIR/22`) beklemede.

> ✅ **27 Ara akşam, kaptan: "4 çaprazı çıkar" → uygulandı.** Güncel değerler §Rev B'de; aşağıdaki ilk bölüm 39 borulu taslağın kaydıdır.

## Üst şase — `src/ust_sase_v13.py`, `out/v13/tam_sase_v13.step`, `rapor/v13_tam_sase/`
- 39 boru, Ø30×2 6061-T6, 18,8 m, **8,7 kg** [Hesap, CAD hacmi]. V12 kafesinin üst düğümleri aynen (z ±505), yalnız ayaklar yeni: x 1150 eninesi, x 2150 basamağı, ön geçiş, ön dikme x 760, ön üst ray, arka üst ray.
- Alt şaseyle iç içe girme 0. Süspansiyon, teker, direksiyon ve tahrikle çakışma 0 (±40 mm yaylanma dahil) [Ölçüm, mesh]. Direksiyon kolon yatağı göğüs borusuna oturuyor (V12'deki kaynak yeri).
- **Alt şasenin kesim listesi değişmiyor.**

## Dayanım [Hesap, kiriş FEM; kaynaklı 6061 akma ≈105 MPa VARSAYIM]
| | Alt şase tek | Üst şaseyle |
|---|---|---|
| 3 g + 0,8 g fren, en büyük | 298 MPa (kabin ön köşesi) | 108 (arka amortisör kirişi; aynı yer katı FEA'da 64), kabin köşesi sorunu kalkıyor |
| Üst borularda en büyük (3 g) | – | 69 |
| 700 N tavan (Madde 26d) | – | 58 MPa, sehim 2,4 mm |
| Burulma rijitliği | 224 N·m/° | 641 N·m/° (V12: 706) |

## Net kütle — `araclar/kutle_v13.py`, `out/v13/kutle_v13.json`
| | V12 | V13 | Fark |
|---|---|---|---|
| Şase (borular/profiller) | 25,8 | 21,2 alt + 8,7 üst = 29,9 | +4,1 |
| Kulak, plaka, blok, pivot cıvatası, kaynak | 2,6 | 6,5 | +3,9 |
| **Toplam şase** | **28,4** | **36,4** | **+8,0** |
| Araç sürücüsüz, 3 mm monolitik kabuk | 180,1 | **188,1** | pay (225): 36,9 kg |
| Araç sürücüsüz, sandviç kabuk | 168,9 | **176,9** | pay (225): 48,1 kg |
- Sürücü 70 kg ile 258,1 / 246,9 kg. AM yerden 442 / 427 mm. Tablodaki bazı kalemler [VARSAYIM] (kapı, kablo, elektronik); kabuğun 1230 mm'ye genişlemesi dahil değil.

## Hafifletme seçenekleri (kaptan kararı)
1. Sandviç kabuk: −11,1 kg (12 Ara'da onaylanan A3).
2. Ön göğüs çaprazları (ön ray → göğüs, 2 boru): −0,87 kg. Gerilmeler değişmiyor; raya 11° ile yatan ağız kesimi, kafesin en zor birleşimi.
3. Arka yan çaprazlar (30–33, 32–35): −0,59 kg. 2 + 3 birlikte: en büyük gerilme 108 → 110 MPa, 700 N 58 → 62, burulma 641 → 578.
- Denenip bırakılanlar: göğüs–A direği bağı (700 N'de 107 MPa), dört ön borunun birlikte çıkması (172 MPa).

## Açık
- Üst boru kesim listesi / ağız şablonları, 46h sökülür boru (B066) flanşı, kemer kulakları, kabuk ve sürücü/kask açıklığı yeni ayaklarla; taslak onayından sonra.

## Rev B: 4 çapraz çıkarıldı, kesim paketi hazır (27 Ara akşam)
- **Paket:** `export/v13_ust_sase/` (zip): 36 boru ayrı STEP, liste, yerleşim, **1:1 sarma şablonu**, 46h flanş DXF, montaj. Betik `araclar/v13_ust_kesim.py`. 6 m boru: 3 boy + 1 yedek.
- 36 boru, 15,0 m, **7,1 kg** (flanşlar dahil). Borular arasında ve alt şaseyle iç içe girme 0; süspansiyon/direksiyonla çakışma 0 (kolon yatağının göğüs borusuna kaynak teması hariç) [Ölçüm, `out/v13/tarama_ust.json`].
- Birleşimler sadeleşti: 72 ucun 38'i düz testere kesimi, 34'ü ağız. Köşeler gönye; tavan X'inin bir kolu tam boru.
- **V12'den farklar:** (1) ön cam kenar borusu A direğinin üst parçasına %35 noktasında oturur (V12'de tavan köşesine 12° ile gelip 135 mm ağız istiyordu; şimdi 69 mm). (2) 46h manşonu 15 → 45 mm (flanş arkasına kaynak girebilsin), sökülür boru 336 mm.
- Dayanım [Hesap]: üst borularda en çok 78 MPa (3 g + fren), 700 N'de 61 MPa / 3,8 mm, alt şasede 110 (askı kirişi, katı FEA'da 64), burulma 535 N·m/° (V12: 706).
- **Net kütle:** şase toplamı 34,8 kg (V12: 28,4). Araç sürücüsüz **186,5 kg** (monolitik) / **175,3 kg** (sandviç); sınır 225.
- **Üst borular alt şase kaynaklandıktan ve ayak noktaları ölçüldükten sonra kesilecek.**
- Açık: kemer kulakları ve koltuk bağlantısı yeni tabana, kask/kabuk açıklığı kontrolü (düğümler V12 ile aynı), kaynak yorulması.
