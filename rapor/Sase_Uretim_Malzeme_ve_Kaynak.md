# Şase üretimi: malzeme miktarı ve kaynak yöntemi (A planı, v3.1)

Kaynak: `src/sase_kesim.py` → `out/sase_kesim.json` ve `out/sase_kesim_listesi.csv` (105 borunun her biri için kesim boyu, ağızlı uçlar ve dikiş boyu).

## 1. Malzeme

**Boru:** Ø30×2 EN AW-6061-T6, çekme/dikişsiz boru (EN 754-7).

| Kalem | Değer |
|---|---|
| Fiziksel boru sayısı | 105 |
| Eksen boyu toplamı | 56,9 m |
| Kesim boyu toplamı (ağız geri çekmesi düşülmüş, uç başı +5 mm işleme payı) | 54,7 m |
| En uzun / en kısa parça | 1542 / 130 mm |
| 6 m boy yerleşimi (3 mm testere payı) | 10 boy. 9'u neredeyse tam dolu, 10. boyda 4,37 m artıyor |
| **Sipariş** | **12 boy × 6 m** (2 boy yedek: hatalı kesim, deneme kaynakları, fikstür denemeleri) |
| Net / sipariş kütlesi | 26,0 kg / 34,2 kg (12 boy) |

**Levha (şaseye kaynaklı 37 parça, 21 çeşit):** Toplam 2,7 kg, 6061-T651. Lazer kesimden birden fazla kalınlık geliyor:
- 5 mm: kulaklar, braketler;
- 6 mm: kremayer ayağı, motor asma;
- 10 mm: çekme kancası gözü.

**Sac (kaynaksız, perçinli):** 5754-H22, 1 mm; taban ve bölme toplam 6,7 kg. Pratikte 1 levha 1000×2000 mm.

**B planı farkı:** Üç zincir bükümlü olur. Raylar 3,45 m, halkalar yaklaşık 2,7 m tek parça. Toplamda yaklaşık +0,2 kg, ayrıca büküm hizmeti ve ısıl işlem gerekir. Boy sayısı değişmez.

## 2. Kaynak miktarı

| Kalem | Değer |
|---|---|
| Ağızlı (fishmouth) boru ucu | 210 |
| Boru düğüm dikişi | 19,9 m |
| Kulak/braket dikişi | 4,4 m |
| **Toplam dikiş** | **yaklaşık 24 m** |
| Dolgu teli ER4043 Ø1,6 (TIG çubuğu) | yaklaşık 0,4 kg. Sipariş 1 kg (2,5 kg'lık kutu rahat) |
| Argon (saf, 4.6 ya da üstü) | yaklaşık 4,3 m³. Deneme kaynaklarıyla birlikte bir adet 50 L tüp (yaklaşık 10 m³) |
| Saf ark süresi | yaklaşık 3,5 saat |
| Puntalama, sıra ve ara temizlik dahil işçilik | Deneyimli kaynakçı 15–20 saat. Öğrenen ekip 40–60 saat |

## 3. Kaynak yöntemi

**Tasarım kaynak sonrası ısıl işlem olmadan hesaplandı.** FEM'de kaynak bölgesi akması 103 MPa alındı (ADM, 6061 kaynaklı). Bu yüzden:
- T6'ya yeniden ısıl işlem gerekmez;
- yine de dikişlerin tam nüfuziyetli ve gözeneksiz olması şart.

Isıl işlem, şase çözeltiye alma ve su verme sırasında çarpılacağı için zaten pratik değil.

### TIG (AC) mı MIG mi?

| | **TIG (AC, HF ateşleme)** | **MIG (Al için darbeli + spool/push-pull tabanca)** |
|---|---|---|
| 2 mm et kalınlığı | Isı girdisi pedal ile ayarlanır, delme riski düşük | Delme ve soğuk bindirme riski yüksek. Kısa devre MIG Al'de kullanılmaz |
| Semer/ağız düğümleri (dar, çok borulu kümeler) | En uygunu: torç küçük, çubuk elle beslenir | Tabanca büyük, küme içinde açı bulmak zor |
| Görünüm ve gözenek | Temiz, kontrollü | Gözenek ve tel besleme sorunu (yumuşak Al tel) |
| Hız | Yavaş | 2–3 kat hızlı |
| Gereken beceri | Yüksek. Her kaynakçı için 10–20 saat Al pratiği | Orta, ama ince Al'de iyi sonuç için yine deneyim |
| Ekipman | AC/DC inverter TIG, en az 200 A, AC denge ve frekans ayarı, su soğutmalı torç önerilir | Darbeli (pulse) MIG makinesi + spool gun ya da push-pull. Standart çelik MIG makinesi **olmaz** |

**Öneri: TIG (AC).** İnce cidarlı alüminyum boru kafeste (bisiklet kadroları, FSAE ve SEM şaseleri) standart yöntem bu. MIG ancak okulda darbeli Al MIG ve spool gun varsa, kulak/braket gibi kalın levha kaynaklarında mantıklı.

### Okulda mı, dışarıda mı?

Karar, okuldaki TIG makinesinin **AC** olup olmadığına bağlı. Yalnız DC TIG alüminyum kaynatamaz.

- **Okul (AC TIG varsa):**
  - Ucuz, takvim bizde, ekip öğrenir.
  - Koşul: 1–2 kişi önce deneme parçalarıyla yeterlik göstermeli: aynı borudan 10 T ve 45° düğüm, kesip makro inceleme, çekme/eğme kırma testi.
  - Fikstür masası şart.
- **Dışarıda:**
  - Atölyede alüminyum TIG deneyimi aranır: bisiklet kadrosu, tekne, merdiven, hafif römork. EN ISO 9606-2 sertifikalı kaynakçı tercih edilir.
  - Teklif istenirken: STEP + kesim listesi + fikstür çizimi verilir, 2 deneme düğümü kaynatılıp kırılır.
  - Fiyat genelde düğüm başına ya da saatliktir.
- **Melez (önerilen):**
  - **Boru kesimi ve ağız açma dışarıda CNC boru lazerinde** yapılır: 210 ağızlı uç. Elle panç/delik testeresiyle bu iş tek başına haftalar sürer ve ağız boşluğu kaynak kalitesini doğrudan bozar.
  - Lazer kesimde boruya parça no ve hizalama çentiği kazınır.
  - Kaynak, okulda AC TIG ile ya da yalnız kaynak için dış atölyede yapılır.

### Her iki durumda uygulanacaklar
1. **Temizlik:**
   - Aseton ile yağ alma, ardından yalnız Al için ayrılmış paslanmaz fırça.
   - Kaynak temizlikten en geç birkaç saat sonra yapılmalı: oksit tabakası geri gelir.
2. **Dolgu:** ER4043 (6061'de sıcak çatlamaya karşı en toleranslı). ER5356 da olur, daha mukavemetli ama çatlamaya daha duyarlı.
3. **Sıra:**
   - Fikstürde önce bütün düğümler 2–3 puntayla tutulur.
   - Ölçüm yapılır: süspansiyon noktalarında ±1 mm.
   - Dikişler çapraz ve simetrik sırayla, kısa parçalar hâlinde çekilir. Alüminyum çeliğe göre yaklaşık 2 kat çeker.
4. **Önce kritik düğümler:**
   - salıncak kulakları, halka ayakları (x 2150 tabanı: 3g'de en düşük SF), kemer kulakları;
   - bunlar en deneyimli kaynakçıya verilir ve fotoğrafla belgelenir (teknik muayene).
5. **Kulaklar:** Salıncak/amortisör kulakları kaynakta çarpılır. Pim delikleri kaynaktan **sonra** raybalanır ya da hizalama pimiyle kaynatılır.
6. **Kontrol:**
   - Gözle muayene ve penetrant (renkli sıvı) testi en azından kritik düğümlerde;
   - süspansiyon noktalarının son ölçümü.
