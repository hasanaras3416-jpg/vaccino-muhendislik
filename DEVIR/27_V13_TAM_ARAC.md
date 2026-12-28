# 27 — V13 tam araç montajı (28 Ara 2026)
**Kaptan:** "şimdi V13'ün bütün parçalar eklenmiş haline bakalım." Betikler: `araclar/v13_montaj.py` (A–E), `v13_montaj_denetim.py`, `v13_render.py`. Görüntüler `rapor/v13/`, STEP `export/vaccino_v13/`.

**Yeni şaseye uyarlananlar**
| Parça | Ne değişti |
|---|---|
| Porya Rev H + arka salıncak uçları | Tam araca ilk kez girdi |
| Kremayer | Üreticinin CAD'i (`input/kaz_kremayer_uretici.igs`), 4 cıvatayla `D-L41`e |
| Direksiyon kolonu | Alt kardan (420; 124) → (372; 61,6); kolon 25,6° → 27,6°, simit merkezi sabit, yatak yeniden |
| Taban sacı | Profillerin altına (y −26…−25), kulak kanatları oyuk |
| Bölme sacı | Tek parça, halka dikmelerinin arka yüzünde (x 2165), profillere çentikli; kemer yarığı ve hat deliği |
| Fren hatları | Arka ana hat taban sacının üstünden, kabin içinden; ön enine hat kolonun altından (y 74) |
| Pedal/MC grubu +10, akü +15, motor sürücü kutusu 16 mm geri | Kablolar buna göre |
| Bagaj kabı ön ayağı | x 2300 → 2385 enineye |
| Cıvatalar | Pivot M10×80, amortisör M10×85, toe M10×55, 46h M8 yeni yerinde |
| Kabuk/gösterge ayakları | Yeni borulara göre ağızları kesildi |

**Denetim [Hesap, ağ]** (`out/v13/montaj_denetim.json`): 666 parça. 200 mm³ üstü girişim yalnız koltuk–kemer (temsili koltuk). Kalan 54 çift ≤193 mm³: kabuk yastığı–Dzus, sıkı geçme, ağ hassasiyeti. Boşta görünen 9 parça kabuğa ya da sensör tacına bağlı (kabuk bu denetimde yok); gaz pedalı mil boşluğu 1,0 mm.
**Kütle [Hesap]:** sürücüsüz ≈181 kg (sandviç kabuk) / ≈192 kg (monolitik); sınır 225 (45h). `kutle_v13.json` + alt şase 1,2 + porya 2,6 + cıvata 0,5.
**Yapılmadı:** yeni kolon ve fren hatlarıyla hareket taraması; yeni donanım–kabuk taraması; kabuk kapı çizgisi (46d) hâlâ açık.
**Eksik:** bel ve kasık kemeri bağlantısı (kayış uçları modelde boşta), gerçek koltuk, motor flanş ölçümü.
