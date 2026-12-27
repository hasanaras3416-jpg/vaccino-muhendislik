# VACCINO V13 Rev C – üretim paketi (27 Aralık 2026, akşam)
**Önceki bütün zip'ler geçersiz**, aynı günün önceki Rev C zip'i dahil. Plaka numaraları değişti: ayak plakaları, yuvalar, çeki kancası ve kemer kulakları eklendi. Yalnız bu paketten kesin.

| Klasör | Durum |
|---|---|
| `1_ALT_SASE` | **KESİLEBİLİR.** 27 poz / 65 profil, 36 poz / 139 plaka, 2 kremayer bloğu*, 4 kaynak mastarı |
| `2_UST_SASE` | Boru **alınabilir**; kesim alt şase kaynaklanıp ölçüldükten sonra |
| `3_CNC` | **HENÜZ İŞLETMEYİN.** Fiyat teklifi ve 3B baskı için. Parça parça durum: `3_CNC/OKU_BENI.md` |
| `4_BASKI_3B` | Basılabilir. Ölçekler: `4_BASKI_3B/OKU_BENI.md` |
| `SARTNAME_UYGUNLUK.md` | SEM 2027 ve Robotaksi 2026 madde madde |

\* **Bekletin:** `C-T01` kremayer bloğu (kremayer gövdesi Ø38 [VARSAYIM], ürün ölçülünce) ve kemer parçaları `C-L07`, `C-L19` (koltuk belli olunca yeri kesinleşir; kesilebilir ama kaynatmayın).

## Kesimciye
- Malzeme 6061-T6. Profil: 30×50×2 (3 boy), 30×30×2 (3 boy), Ø30×2 boru (4 boy + 1 yedek). 6 m boy.
- Plakalar lazer/su jeti, DXF 1:1 mm. Ø10,2 delikler kesimden sonra **raybalanır**; lazer deliği konik çıkar.
- Boy ±0,5 mm, açı ±0,3°. Her parçaya poz numarası yazılsın.
- Malzeme sertifikası (EN 10204 3.1) isteyin. Dayanım hesabı 6061-T6'ya göre.

## Kaynak kolaylığı için konanlar
- **Yuvalar:** alt/üst kanat plakalarının ucunda 6,3 × 3 mm oluk. Pivot kulağı buraya oturur, 44 mm çatal aralığını yuva verir. Kulağın bir dikmenin tam önüne geldiği yerlerde yuva yoktur; orada kulağın köşesinde 3 mm boşluk vardır.
- **Profillere oluk/delik açılmadı.** 2 mm et taşıyıcıdır, oyuk oradan kırdırır.
- **Ayak plakaları (5 mm):** üst şase dikmelerinin altında. Ø30 boru 30 mm profile kenardan kenara gelir, köşe dikişine yer kalmazdı.
- **Pivot mastarı** (`4_kaynak_mastari_S235`, 10 mm çelik, şase parçası değildir): alt ve üst pivot deliğini birlikte tutar. İki yanına 17 mm burç, içinden Ø10 taşlanmış mil.
- **Markalama tablosu** (`C_Markalama_Tablosu.pdf`): her profilde hangi parça uçtan kaç mm'de.

## Kaynak sırası (öneri; kaynakçı onaylasın)
1. Düz tezgâh: dış çerçeve + enineler + kabin X'i **yalnız punta**. Köşegen farkı ≤ 2 mm.
2. Kuleler (dikmeler, üst raylar) punta. Kanat plakaları punta.
3. Kulaklar yuvaya, mastar takılı, Ø10 mil LF ve LR kulaklarından birlikte geçiyor: punta.
4. Ölçüm: sol–sağ pivot, dingil 2000, iz. Tamamsa kaynak: karşılıklı köşeler, kısa dikiş, mastar takılı. Soğumadan sökmeyin.
5. Amortisör kulakları (10 mm, eğik), ayak plakaları, çeki kancası. 10 mm kulaklara 45° kaynak ağzı açın.
6. Tekrar ölçüm. Sonra üst şase boruları kesilir.
7. Taban sacı, kemer kulakları ve braketler en son.
- Kapalı hacimlere 3 mm hava deliği. Alın boşluğu 0–1 mm (modelde en çok 0,8).
- Ana yüke çalışan ilk dikişten önce aynı malzemeden **deneme parçası kaynatıp kırın**: dikiş 2 mm ete tam işlemeli.
- **Alt şaseyi kafessiz yükleyip sürmeyin** (kafessiz 3 g'de ~298 MPa [Hesap]).
