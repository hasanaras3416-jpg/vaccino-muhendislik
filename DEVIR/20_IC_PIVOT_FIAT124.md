# 20 — İç pivot: Fiat 124 burcu denendi → karar D: GE 10 E (23 Ara 2026, Hesap A)

İstek (kaptan, oturumlar arası): iç pivotlarda elimdeki Fiat 124 (Murat 124) salıncak burçları; dış uç (rotil) GE 10 E kalsın. Detay tasarımı, kütle/sertlik etkisi, 210/220 paftalarına ekleme + arka salıncak paftaları, alt salıncak Rev C FEA. Sipariş yok.

## 1. Bulgu: burç bugünkü sert noktalara sığmıyor [Ölçüm, CAD]
- 16 iç pivotun hepsi şasenin dikey dikmesinin (örn. ön LF: düğüm 49–50, x 395, z 250) **32 mm** dışında (pivot z 282). GE 10 E yuvası Ø30: 15 + 15 = 30 → 2 mm pay.
- Fiat 124 alt salıncak burcu dış kovanı ≈Ø32,6 [VARSAYIM, satıcı ölçüsü]: kovansız bile 0,7 mm; pres kovan Ø42×5 ile dikmeye 6 mm giriyor. CAD denemesi (`araclar/salincak_v12.py`, `out/pivot_v12/kontrol.json`): salıncak–dikme 840–1900 mm³ çakışma; eski yuvayla 0.
- **Karar bekleniyor (kaptan):**
  - A (öneri) pivotları 6 mm dışa (z 282 → 288), kinematik yeniden çözülür (salıncaklar 6 mm kısalır).
  - B 4 mm dışa + ince kovan Ø38×3.
  - C daha küçük burç (Ø25–28).
  - D GE 10 E'de kal.
- Bu yüzden CAD'de varsayılan hâlâ GE 10 E; Fiat düzeni `VACCINO_IC_PIVOT=FIAT124` ile açılan varyant (`src/suspansiyon_cad.py`: `BURC`, `burc_fiat124`, M12 cıvata, kulak aralığı 50).

## 2. Tasarım (seçenek A/B için geçerli) — `rapor/plan/cizim/VCN-v12-470_ic_pivot_fiat124.pdf`
- **Kovan:** E355+N Ø42×5 × 44, iç çap = burç dış çapı − 0,15 (pres), kaynaktan sonra torna/honlama, ovallik ≤0,05.
- **Burç:** dış kovan kovanla hizalı; iç kovan iki kulak arasında sıkışır (boşluksuz, ara burç yok).
- **Şase kulağı:** 6061-T6 5 mm, çift kesme, iç yüzler arası 50 (= iç kovan boyu), delik Ø12,2.
- **Cıvata:** M12×80 10.9, iki pul + nyloc, 80 N·m [VARSAYIM]. **Sürüş yüksekliğinde sıkılır.**

## 3. Ölçülmesi gereken burç ölçüleri (kaptan)
1. Dış kovan çapı (en az 3 yerden, kumpas; ovallik).
2. Dış kovan boyu.
3. İç kovan dış çapı ve boyu (dış kovandan taşma, her iki yan).
4. İç kovan delik çapı (cıvata M12 mi, M10 mu).
5. Kauçuk boyu ve kauçuğun dış kovandan taşıp taşmadığı (flanş/yaka var mı).
6. Burç kütlesi (terazi).
7. İsteğe bağlı, burulma rijitliği: iç kovanı mengeneye sabitle, dış kovana 200 mm kol + 1–2 kg ağırlık; açıyı telefonla ölç (N·m/°).

## 4. Etkiler [Hesap; burç rijitlikleri VARSAYIM]
| Konu | Sonuç |
|---|---|
| Kütle | Pivot başına 0,22 → 0,44 kg; 16 pivotta **+3,5 kg** (burç 0,13 kg VARSAYIM) |
| Burulma → teker sertliği | Burç 0,5–1,5 N·m/° ise köşe başına **+2,5…+7,6 N/mm** (4 burç; kollar 230 / 199 mm). Ön teker oranı 8,5 N/mm → sürüş frekansı 2,2 Hz'den **≈2,5–2,9 Hz**'e çıkabilir. Ölçümle kesinleşir; gerekirse yay ön yükü/yay değişir |
| Sıkma | Sarkık konumda sıkılırsa (50 mm) burçlar köşe başına ≈250 N kaldırır → araç ≈2 cm yükselir. **Sürüş yüksekliğinde (sürücü + akü) sık** |
| Kamber/toe | Radyal rijitlik 3000 N/mm VARSAYIM: 1,2 g virajda pivot ötelenmesi ≈0,2–0,5 mm → kamber ≈0,1°; 1 g frende alt ön pivot ≈0,75 mm → kaster/toe ≈0,1–0,2°. Sürüşte fark edilmez, otonom şerit takibinde ihmal edilebilir |

## 5. Alt salıncak Rev C FEA (mevcut üretim geometrisi, GE 10 E iç yuva) — `out/fea_v12/revc/`
- Ağ sorunu çözüldü: küçük yüzler (≤5 mm²) `BRepAlgoAPI_Defeaturing` ile silindi (`araclar/alt_salincak_fea_v12.py`), netgen 3,6 mm, 22 547 eleman.
- Yük: 3 g + 0,8 g fren, LBJ [1038; 2234; 252] N. Sınırlar: iç pivot delikleri + amortisör kulak delikleri sabit. Amortisör tepkisi 7,6 kN (moment dengesinden beklenen 7,4 kN: MR 0,297 yüzünden).
- Sonuç (E355, akma 355 MPa):
  - Tepe 701 MPa, kulak taban plakası–boru birleşim köşesinde: sabitleme yanında tekillik.
  - Kulaktan 30–40 mm uzakta 266 MPa (**SF 1,34**, kulak plakası ucu / boru geçişi).
  - 40–55 mm uzakta 190 MPa (**SF 1,87**; oransal tahmin 1,92 ile uyumlu).
  - Rotil yuvası 162 MPa (SF 2,2); pivotlar ≤93 MPa.
- **Değerlendirme:** 3 g + fren aşırı durumunda akma yok (SF > 1), ama hedef 2'nin altında; kulak plakası ucunda boruya yük yığılıyor. Öneri: kulak taban plakasını boru boyunca her yana +20 mm uzatmak ya da kulak bölgesine Ø29×2 yarım kovan (takviye) — karar sonrası FEA tekrar. Doğrusal statik ilk geçiş; kaynak/HAZ/yorulma modellenmedi.

## 6. Bekleyen
Sert nokta seçeneği (A/B/C/D) → seçilince: kinematik (A/B), salıncak CAD, VCN-v11-210 Rev D, 220 Rev C, arka VCN-v12-230/240, köşe taraması + V12 zinciri.

## 7. KARAR (23 Ara akşam, kaptan): D — GE 10 E'de kalıyoruz. Fiat 124 burcu ve VCN-v12-470 Rev A iptal.
Yapılanlar (sert noktalar ve kinematik DEĞİŞMEDİ):
- **İç pivot Rev D** (`src/suspansiyon_cad.py`, `rapor/plan/cizim/VCN-v12-470_ic_pivot_GE10E.pdf` Rev B):
  - Yuva Ø30×36 torna parçası, iç Ø19 H7.
  - Ortada SKF GE 10 E pres + iki DIN 472-19 segman. Öneri: bakım gerektirmeyen GE 10 C.
  - İki ara burç Ø14/Ø10,2 × 17,5: iç bilezikten kulak iç yüzüne, eğim payı ≈8°.
  - Kulak 6061 5 mm çift kesme, iç aralık 44.
  - M10×70 10.9 + pul + nyloc, 60 N·m [VARSAYIM]; montajda gres, toz için O-halka önerisi.
  - Eski modelde ara burç yuva yüzüne dayanıyordu (GE yoktu). Düzeltildi.
- **Ön alt salıncak takviyesi:**
  - Amortisör kulak taban plakası boru boyunca 26 → 100 mm, rotile doğru 20 mm kaçık.
  - Bacağa alt yarım kovan Ø29×2 × 100.
  - Arka plaka kenarı 16 mm (0,12 mm'lik teğet kenar giderildi).
- **FEA Rev D** (`out/fea_v12/revc/sonuc_revd_denge/`; amortisör kuvveti moment dengesinden 7,4 kN yük olarak, pivotlar sabit; 3 g + 0,8 g fren):
  - Boru gövdesi 160 MPa → **SF 2,22 ✓**.
  - Rotil yuvası bölgesi 154 MPa → SF 2,3 ✓.
  - Pivotlar ≤82 MPa.
  - Kulak dik plakası–taban plakası iç köşesinde tepe 278 MPa (keskin köşe tekilliği; 3–6 mm ötede 153 MPa → SF 2,3). Paftada a4 köşe dikişi şart notu var.
  - Ara adımlar:
    - Rev C kulak sabit: 266 MPa, SF 1,34.
    - Plaka 60 mm: 218 MPa.
    - Plaka 60 mm + yarım kovan: 203 MPa.
- **Paftalar:**
  - `VCN-v11-210_alt_salincak_on_sol.pdf` Rev D
  - `VCN-v11-220_ust_salincak_on_sol.pdf` Rev C
  - `VCN-v12-230_alt_salincak_arka_sol.pdf` Rev A (A2 1:2)
  - `VCN-v12-240_ust_salincak_arka_sol.pdf` Rev A
  - Kaynak: `araclar/salincak_paftalari_v12.py`, STEP'ler `out/pivot_v12/`.
- **Kütle [Hesap]:**
  - İç pivot başına 0,180 → 0,151 kg (yuva iç çapı büyüdü; GE + uzun ara burçlar eklendi), 16 pivotta −0,46 kg.
  - Ön alt salıncak 1,294 → 1,342 kg (plaka + yarım kovan, yuva boşaltması dahil); ×2 → +0,10 kg.
  - Net ≈ **−0,36 kg** (ihmal edilebilir).
- **Açık:** arka alt salıncak FEA (ön takviyenin arkada gerekip gerekmediği), V12 zinciri (başlatıldı) ve köşe taraması.

## 8. Zincir sonucu (23 Ara gece)
- Zincir #4'te ön iç pivotlar çift sayılmıştı (montaj kodu hatası, 5ee9f35 ile düzeltildi). Zincir #5: 613 parça, B-rep gerçek çakışma yalnız bilinen kemer omuz–B102, boşta 0, kurallar ✓, STEP zip güncel [Ölçüm, CAD].
- Ön köşe taraması (`out/kose_tarama_v12.json`): 110 poz, 0 çakışma.
- **Açık:** arka alt salıncak FEA.

## 9. Arka alt salıncak FEA (24 Ara, oturumlar arası kaptan: "FEA yaptır") — `out/fea_v12/arka/ozet.json`
- Yük [Hesap, VARSAYIM]: 3 g çukur + 0,8 g fren; arka statik aks yükü kullanıldı (frende arka boşalır, ihmal edildi → zarf). LBJ [948; 2145; 246] N, amortisör 5,27 kN (pivot ekseni moment dengesi). Pivot delikleri sabit, S355. Girdi `araclar/arka_alt_salincak_fea_v12.py`.
- **Bulgu: mevcut arka alt salıncak (VCN-v12-230 Rev A) yetersiz.** Amortisör kulağı bacağın 35 mm yanında; 26 mm taban plakası ucunda Ø25×2,5 bacak 700–990 MPa (SF ≈0,36–0,5). El hesabı nominal ≈276 MPa, sonuç tutarlı.
- Varyantlar (`VACCINO_ARKA_TAKVIYE=1..5`, varsayılan tasarım DEĞİŞMEDİ):
  | | Tanım | Boru (MPa) | SF | Hacim cm³ |
  |---|---|---|---|---|
  | mevcut | plaka 26 mm, bacak Ø25×2,5 | 988 | 0,36 | 125 |
  | t1 | öndeki takviye (plaka 100 mm, R5, alt yarım kovan) | 476 | 0,75 | 161 |
  | t2 | t1 + bacak Ø25×3,5 | ≈205 | 1,73 | 180 |
  | t3 | t2 + plaka 8 mm | 172–183 | 1,94 | 193 |
  | **t4** | t3 + plaka bacağı z boyunca tümüyle örter | **127** | **2,8** | 222 |
  | t5 | t4 ama bacak Ø25×2,5 | 185 | 1,92 | 203 |
- **Öneri t4:** boru SF 2,8, kulak 2,3, rotil yuvası 2,3, pivotlar 3,1; tek tepe 216 MPa kulak–plaka iç köşesinde (tekil, 3 mm ötede 155; a4 dikiş). Kütle 1,09 → 1,82 kg/salıncak (iki arka +1,45 kg). Şase borularıyla çakışma 0; arka teker/aks mili denetimi tam araç zincirinde yapılmadı.
- ✅ **25 Ara kaptan (oturumlar arası): "Takviyeyi uygula" → t4 VARSAYILAN** (`VACCINO_ARKA_TAKVIYE` varsayılanı "4"; "0" eski Rev A).
  - VCN-v12-230 **Rev B** çizildi (Ø25×3,5 / Ø20×2, plaka 8×100 rotile doğru 20 mm kaçık, R5, yarım kovan Ø29×2×100 a3; a4 köşe dikişi şart). Çizim paketi 37 sayfa yenilendi.
  - Kütle tablosu: iki arka salıncak +1,45 kg → monolitik toplam 250,1 kg, sürücüsüz 180,1 kg ✓ (45h payı 44,9), frekans ön 2,13 / arka 2,03 Hz [Hesap, `out/kutle_v11.json`].
  - **Bulgu + düzeltme (4a34d4c):** sağ arka köşe z<0'da ayrı kurulduğu için plaka kaçıklığı ters yöndeydi (sağ 202,8 / sol 230,7 cm³, zincir #6 parça hacmi HATA). `sgz` işaretiyle düzeltildi; sağ/sol fark hacmi 0.
  - V12 zinciri #7: 613 parça, B-rep gerçek çakışma yalnız bilinen kemer omuz–B102 (192 mm³ ×2); **arka alt salıncak ↔ arka teker / aks mili / porya çakışması yok** [Ölçüm, mesh + B-rep]; boşta 0; şartname kuralları ✓; parça hacmi ✓ (arka alt salıncak 230,7 / 230,7 cm³). Şase borularıyla 0 çakışma (`out/pivot_v12/kontrol.json`).
  - Köşe taraması: ön köşe aracı (`kose_tarama`) arka değişiklikten etkilenmez; arka köşe için tarama aracı yok, arka kontrol tam araç zinciriyle yapıldı (statik tasarım konumu; hareket aralığı taranmadı [VARSAYIM: plaka y 22–30, aks mili WC yüksekliğinde y≈115]). Sipariş yok.
