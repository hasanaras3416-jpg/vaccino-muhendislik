# 28 — Göbek Rev E ve patlatılmış görünüm (28 Ara 2026)
**Kaptan:** "alt takım ne âlemde, göbek tamam mı; parçaları patlatılmış biçimde, montajını göster." Görseller `rapor/v13/gobek/`. Betikler: `src/gobek_montaj.py`, `araclar/gobek_patlat*.py`, `gobek_flans_fea.py`, `gobek_denetim.py`.

## Kesitte bulunan ve düzeltilen hatalar
| Hata (Rev D ve öncesi) | Sonucu ne olurdu | Rev E |
|---|---|---|
| Arka dış saplama P8'in Ø22 gövdesi flanştan 2 mm uzundu | Aks somunu omuza dayanır, flanş/rulman hiç sıkılmazdı | Gövde flanşın 2 mm içinde, Ø37×3 pul, boy +3 |
| Arka fren pimleri r 23, P8 yakası r 22 | Pimlerin yarısı boşta; taşıyıcı kovanı yarılıyordu | 4 × Ø5, r 21,5; yaka Ø54 (kesme 77 MPa [Hesap, 130 N·m VARSAYIM]) |
| Flanş mili ile disk taşıyıcı yüzü aynı hizada (z 450) | Somun mile dayanabilir, rulman ön yükü belirsiz | Mil 2 mm geride |
| FL-F kama kanalı ucu keskin; MB 6 tırnağı için oluk yok | İşlenemez; kilit pulu takılamaz | Uçlar R5, kama DIN 6885 AB 10×8×22, 6 mm oluk; yüzey basıncı 152 → 197 MPa |
| Segman, kama, saplama, bijon, disk ve kaliper cıvataları modelde yoktu | Listede eksik kalırdı | Hepsi modelde |

## Dayanım [Hesap, FEA; 1,2 g viraj; akma 650 [VARSAYIM, sertifikayla]]
FL-F boyun kökü R6 104 MPa (293 N·m) · FL-R 146 MPa (405 N·m) → akmaya 6,2 / 4,5; yorulma sınırı 306 [VARSAYIM] ile 2,9 / 2,1. FL-R'de rulman ucundaki 637 MPa rijit sabitleme tekilliği; el hesabı orada ~116 MPa nominal, R0,8 çentikle ~220 → yorulma payı ~1,4 (yalnız sürekli 1,2 g'de).
Kollu merkez + jant bağlantısı (ayak başına tek M6) ve pimlerin yorulması yeniden çözülmedi. Çarpma çözülmedi.

## Göbek için kalan
1. ~~Beş pafta~~ ✅ `export/v13_RevD/3_CNC/CIZIM/GOBEK_RevE_paftalari.pdf` (`araclar/gobek_cizim_revE.py`; çap ve boylar betikte modelle karşılaştırılır. Taşıyıcı bölgesi Ø35 h6 [öneri], salgı/yüzey değerleri [öneri]). 2. Jant iç çapı ölçümü (KM). 3. Rulman C/C0 ve segman, KM6 ürün teyidi. 4. ~~Porya hafifletme~~ (yapıldı, aşağıda). 5. Pres payları (Ø72 M7, Ø35 k5) seçilen rulmanla teyit.
## Alt takımın geri kalanı
Salıncaklar: arka uçlar yeni, pafta yok; alt salıncak amortisör kulağı köşesi SF 1,5 (hedef 2); ön alt salıncak–çatal +40 mm'de 0,1 mm. Tahrik: motor flanşı ve diferansiyel kaması ölçümü (P1, P4). Fren: MC2 aktüatörü. Direksiyon: yeni kolonla hareket taraması.

## Porya Rev H1: hafifletme (28 Ara akşam, kaptan: "Poryayı hafiflet")
Göbek dışı Ø96 → Ø88; üst kola ve arka toe gövdesine z+ yönünden cep (taban 5, duvar 6, R5). Çatallar, oturma yüzleri ve delikler aynı. `src/porya_revh.py` (`HAFIF`, `cep`).
| Gövde | Rev H | Rev H1 | En yüksek MPa (akma 503) | SF | Esneme mm |
|---|---|---|---|---|---|
| Ön | 1,117 kg | **0,892** | 88 → 93 (1,2 g viraj) | 5,4 | 0,35 → 0,40 |
| Arka | 1,280 kg | **0,963** | 118 → 123 (1,2 g viraj) | 4,1 | 0,46 → 0,51 |

[Hesap] Araçta **−1,08 kg**; V12 poryasına göre fark +2,6 → +1,5 kg. Çatallarla ön 1,15, arka 1,22 kg. Fren durumlarında ≤51 MPa (fren durumları ve ön 1,2 g viraj, son küçük köşe düzeltmesinden önceki geometriyle çözüldü; ön 3 g + 1,2 g son geometride 91). DFM 0 hata, 3 bağlama; hareketli çakışma 0.
Alt kola cep denendi, bırakıldı: 67 g'a karşı esneme 0,41 → 0,77 mm. Yorulma, çarpma ve cıvata grubu yeniden çözülmedi (yük ve oturma yüzü değişmedi).
