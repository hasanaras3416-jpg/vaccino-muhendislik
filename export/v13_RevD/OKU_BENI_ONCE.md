# VACCINO V13 Rev D – üretim paketi (28 Aralık 2026, üretime verilen sürüm)

> ✅ **1 Ocak 2027 (29 Aralık'taki "yalnız kabin profilleri" uyarısı kalktı):** kaptan kendi alt takımımızla devam kararı verdi. **`1_ALT_SASE` içindeki 67 profilin hepsi kesilir.**
> **Kesilmez:** Ø30 üst şase boruları (alt şase kaynaklanıp ölçüldükten sonra) ve `D-L41` kremayer levhası (direksiyon kutusu ölçüsü bekleniyor). `D-P17` enine_x244 ve `D-P29` motor kızakları kesilir ama yeri kutu ve motor ölçülünce puntalanır.
> `3_CNC` bekler (fren kaliperi, disk ve jant ölçüsü). `5_SALINCAK`: `K1`, `K2` bekler.
**Rev C dahil önceki bütün zip'ler geçersiz.** Rev C'nin tekerlek yükleri eksik hesaplanmıştı ve dört düğüm (sağda ve solda) sınırın üstündeydi. Parça kodları artık `D-` ile başlar; `C-` yazan parçayı kesmeyin, kaynatmayın.
**Rev C'den fark:** amortisörün arkasındaki iç plaka tek parça (`D-L08` arka, `D-L09` ön); `D-L19`, `D-L20`, `D-L22`, `D-L28` dikme takviyeleri yeni; ön/arka amortisör eninesi 470 → **458 mm** (`D-P18`) ve iç plakaya basar; ortak plakaların köşesi oyuldu (`D-L11`, `D-L12`).

| Klasör | Durum |
|---|---|
| `1_ALT_SASE` | **KESİLEBİLİR.** 29 poz / 67 profil, 39 poz / 142 plaka, 4 motor burcu, 4 kaynak mastarı |
| `2_UST_SASE` | Boru **alınabilir**; kesim alt şase kaynaklanıp ölçüldükten sonra |
| `3_CNC` | **HENÜZ İŞLETMEYİN.** Fiyat teklifi ve 3B baskı için. Parça parça durum: `3_CNC/OKU_BENI.md` |
| `4_BASKI_3B` | Basılabilir. Ölçekler: `4_BASKI_3B/OKU_BENI.md` |
| `5_SALINCAK` | **Onaylı (28 Aralık).** Dört salıncak: pafta, 1:1 boru şablonu, DXF. Önce `5_SALINCAK/OKU_BENI.md` |
| `SARTNAME_UYGUNLUK.md` | SEM 2027 ve Robotaksi 2026 madde madde |

## 27 Aralık paketinden fark (o paketten kesilenler geçerli)
**Eski 104 parçanın (28 profil, 36 plaka, 40 boru) ölçüsü ve kodu aynı.** Yalnız şunlar:

| Kod | Ne yapılacak |
|---|---|
| ~~`D-T01`~~ kremayer bloğu | **Yapmayın.** Kremayer kapalı deliğe giremiyordu |
| ~~`D-L07`, `D-L21`~~ kemer kulakları | **Yapmayın.** Yeri koltuk gelince belli olacak |
| ~~`D-L30`~~ motor kulağı, ~~`D-L32`~~ eski toe kulağı | **Yapmayın.** Yerlerine yenisi geldi |
| **`D-L41`** kremayer levhası, 6 mm, 1 adet | Yeni. `enine_x244`'ün **arka** yüzüne kaynar, alt kenarı enineninkiyle aynı hizada |
| ⚠️ **`D-L41` BEKLER** | Delikleri Kaz kremayerine göre. Başkent Freze kutusu alınırsa değişir; kutu elde ölçülmeden kesilmez. `enine_x244` (D-P17) kesilebilir ama yerine kaynatılmaz | 
| **`D-P17`** kremayer eninesi | Parça aynı, **yeri değişti:** ekseni x 290 → **243,6** (46,4 mm öne) |
| **`D-P29`** motor kızağı, 2 adet; **`D-B01`** burç, 4 adet | Yeni. İki üst eninenin **altına** kaynar, eksenleri ortadan ±82 mm. Uçtan 19 mm'de 2 × Ø13 delik; burç içine kaynar |
| **`D-L42`** toe tabanı 2, **`D-L43`** toe kulağı 8 mm, 4 adet | Yeni. Taban dikmeye, kulaklar tabana kaynar; çatal arası 16 mm |

## Kesimciye
- Malzeme 6061-T6. Profil: 30×50×2 (3 boy), 30×30×2 (3 boy), Ø30×2 boru (4 boy + 1 yedek). 6 m boy. Yeni profil `D-P29` aynı boylara sığıyor.
- Plakalar lazer/su jeti, DXF 1:1 mm. Ø10,2 delikler kesimden sonra **raybalanır**; lazer deliği konik çıkar.
- Boy ±0,5 mm, açı ±0,3°. Her parçaya poz numarası yazılsın.
- Malzeme sertifikası (EN 10204 3.1) isteyin. Dayanım hesabı 6061-T6'ya göre.

## Kaynak kolaylığı için konanlar
- **Yuvalar:** alt/üst kanat plakalarının ucunda 6,3 × 3 mm oluk. Pivot kulağı buraya oturur, 44 mm çatal aralığını yuva verir. Kulağın bir dikmenin tam önüne geldiği yerlerde yuva yoktur; orada kulağın köşesinde 3 mm boşluk vardır.
- **Profillere oluk/delik açılmadı.** 2 mm et taşıyıcıdır, oyuk oradan kırdırır.
- **Ayak plakaları (5 mm):** üst şase dikmelerinin altında. Ø30 boru 30 mm profile kenardan kenara gelir, köşe dikişine yer kalmazdı.
- **Pivot mastarı** (`4_kaynak_mastari_S235`, 10 mm çelik, şase parçası değildir): alt ve üst pivot deliğini birlikte tutar. İki yanına 17 mm burç, içinden Ø10 taşlanmış mil.
- **Markalama tablosu** (`D_Markalama_Tablosu.pdf`): her profilde hangi parça uçtan kaç mm'de.

## Kaynak sırası (öneri; kaynakçı onaylasın)
1. Düz tezgâh: dış çerçeve + enineler + kabin X'i **yalnız punta**. Köşegen farkı ≤ 2 mm.
2. Kuleler (dikmeler, üst raylar) punta. Kanat plakaları punta.
3. Kulaklar yuvaya, mastar takılı, Ø10 mil LF ve LR kulaklarından birlikte geçiyor: punta.
4. Ölçüm: sol–sağ pivot, dingil 2000, iz. Tamamsa kaynak: karşılıklı köşeler, kısa dikiş, mastar takılı. Soğumadan sökmeyin.
5. **İç plakalar (`D-L08`, `D-L09`) önce, amortisör enineleri (`D-P18`) sonra:** enine plakanın yüzüne kaynar. Dikme takviyeleri kenar boyunca dikişle.
6. Amortisör kulakları (10 mm, eğik), ayak plakaları, çeki kancası. 10 mm kulaklara 45° kaynak ağzı açın.
7. Tekrar ölçüm. Sonra üst şase boruları kesilir.
8. Kremayer levhası: kremayer (ya da delik şablonu) cıvatalıyken puntalanır, sökülüp kaynatılır. Taban sacı ve braketler en son.
- Kapalı hacimlere 3 mm hava deliği. Alın boşluğu 0–1 mm (modelde en çok 0,8).
- Ana yüke çalışan ilk dikişten önce aynı malzemeden **deneme parçası kaynatıp kırın**: dikiş 2 mm ete tam işlemeli.
- **Alt şaseyi kafessiz yükleyip sürmeyin** (kafessiz 3 g'de 160–300 MPa [Hesap], sınır 105).
