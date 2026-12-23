# 20 — İç pivot: Fiat 124 kauçuk-metal burç (23 Ara 2026, Hesap A)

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
