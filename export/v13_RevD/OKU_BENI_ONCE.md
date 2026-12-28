> **DURDURUN (28 Ara 2026): Rev D'nin şase klasörlerini kesmeyin, kaynatmayın.** Kaptan kararıyla Rev E geliyor: kulaklar tek parça, bazı profiller 4 mm etli, kremayer ve motor bağlantısı değişti (`DEVIR/26`).

# VACCINO V13 Rev D – üretim paketi (27 Aralık 2026, gece)
**Rev C dahil önceki bütün zip'ler geçersiz.** Rev C'nin tekerlek yükleri eksik hesaplanmıştı ve dört düğüm (sağda ve solda) sınırın üstündeydi. Parça kodları artık `D-` ile başlar; `C-` yazan parçayı kesmeyin, kaynatmayın.
**Rev C'den fark:** amortisörün arkasındaki iç plaka tek parça (`D-L08` arka, `D-L09` ön); `D-L19`, `D-L20`, `D-L22`, `D-L28` dikme takviyeleri yeni; ön/arka amortisör eninesi 470 → **458 mm** (`D-P18`) ve iç plakaya basar; ortak plakaların köşesi oyuldu (`D-L11`, `D-L12`).

| Klasör | Durum |
|---|---|
| `1_ALT_SASE` | **KESİLEBİLİR.** 28 poz / 65 profil, 40 poz / 149 plaka, 2 kremayer bloğu*, 4 kaynak mastarı |
| `2_UST_SASE` | Boru **alınabilir**; kesim alt şase kaynaklanıp ölçüldükten sonra |
| `3_CNC` | **HENÜZ İŞLETMEYİN.** Fiyat teklifi ve 3B baskı için. Parça parça durum: `3_CNC/OKU_BENI.md` |
| `4_BASKI_3B` | Basılabilir. Ölçekler: `4_BASKI_3B/OKU_BENI.md` |
| `SARTNAME_UYGUNLUK.md` | SEM 2027 ve Robotaksi 2026 madde madde |

\* **Bekletin:** `D-T01` kremayer bloğu (kremayer gövdesi Ø38 [VARSAYIM], ürün ölçülünce) ve kemer parçaları `D-L07`, `D-L21` (koltuk belli olunca yeri kesinleşir; kesilebilir ama kaynatmayın).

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
- **Markalama tablosu** (`D_Markalama_Tablosu.pdf`): her profilde hangi parça uçtan kaç mm'de.

## Kaynak sırası (öneri; kaynakçı onaylasın)
1. Düz tezgâh: dış çerçeve + enineler + kabin X'i **yalnız punta**. Köşegen farkı ≤ 2 mm.
2. Kuleler (dikmeler, üst raylar) punta. Kanat plakaları punta.
3. Kulaklar yuvaya, mastar takılı, Ø10 mil LF ve LR kulaklarından birlikte geçiyor: punta.
4. Ölçüm: sol–sağ pivot, dingil 2000, iz. Tamamsa kaynak: karşılıklı köşeler, kısa dikiş, mastar takılı. Soğumadan sökmeyin.
5. **İç plakalar (`D-L08`, `D-L09`) önce, amortisör enineleri (`D-P18`) sonra:** enine plakanın yüzüne kaynar. Dikme takviyeleri kenar boyunca dikişle.
6. Amortisör kulakları (10 mm, eğik), ayak plakaları, çeki kancası. 10 mm kulaklara 45° kaynak ağzı açın.
7. Tekrar ölçüm. Sonra üst şase boruları kesilir.
8. Taban sacı, kemer kulakları ve braketler en son.
- Kapalı hacimlere 3 mm hava deliği. Alın boşluğu 0–1 mm (modelde en çok 0,8).
- Ana yüke çalışan ilk dikişten önce aynı malzemeden **deneme parçası kaynatıp kırın**: dikiş 2 mm ete tam işlemeli.
- **Alt şaseyi kafessiz yükleyip sürmeyin** (kafessiz 3 g'de 160–300 MPa [Hesap], sınır 105).
