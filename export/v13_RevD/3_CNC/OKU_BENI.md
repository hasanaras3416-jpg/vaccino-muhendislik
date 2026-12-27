# CNC / torna parçaları – durum (27 Aralık 2026)
Her parça yerel koordinatta ayrı STEP; çizimler `CIZIM/` içinde. Çizim ile STEP çelişirse STEP geçerlidir. Tolerans ve malzeme çizimdedir.
CNC uygunluğu `cad step dfm --process cnc` ile denetlendi [Hesap]. **Hiçbiri henüz işletilmesin**: alt takım turunda birlikte kapatılacak.

| Parça | Adet | CNC'ye uygun mu | Ne bekliyor |
|---|---|---|---|
| **PO-HF / PO-HR porya gövdesi, Rev H** (ön / arka; sol + SAĞ) | 1+1 / 1+1 | **Evet**, 3 eksen freze, 3 bağlama, 0 hata | Kaptan son onayı, rulman ve segman ölçüsü |
| **PO-HU üst çatal, PO-HA alt çatal** | 4, 4 | **Evet**, 0 hata. Dört köşede aynı parça | Gövdeyle birlikte |
| FL-F ön göbek flanşı | 2 | **Revizyon ister.** Kama kanalının ucu keskin köşe; parmak freze R5 bırakır | Kanal ucu ya da kama biçimi kararı |
| DT-F ön disk taşıyıcı | 2 | Evet, kanal broş/erozyon ile | FL-F ile birlikte |
| FL-R, DT-R, KM | 2, 2, 4 | Evet (KM: 5 eksen ya da ek bağlama) | Alt takım son kontrolü |
| P4 iç saplama | 2 | Evet | Motor/diferansiyel ölçümü |
| P6, P8 | 2, 2 | Evet; kama **STEP'te yok**, ölçüsü çizimde | P4 ile birlikte |
| **P7 kayar kovan, Rev D** | 2 | Evet; kama kör delikte, broş geçmez (dalma erozyon/vargel) | **Rev C'yi yaptırmayın:** delik boydan boya açıktı, kovan ile mil ucu birleşmiyordu |
| 410 rot iç adaptörü | 2 | Evet (torna) | Rot başı ürünü ele geçince |

Pakette yok: motor asma plakası P1 (4×M8 delik çemberi PCD 62 [VARSAYIM], ölçülmeden kesilmez).

## Porya Rev H (eski PO-F ve PO-R geçersiz)
- Pafta: `CIZIM/PO-H_porya_paftalari.pdf`. Köşe başına: 1 gövde, 1 üst çatal (3 × M8×30 8.8 + pul), 1 alt çatal (4 × M8×25 8.8 + pul), M8 Helicoil 1D. Sıkma yaklaşık 20 N·m [VARSAYIM, cıvata sertifikasıyla teyit], orta kuvvet diş kilidi.
- En yüksek gerilme 118 MPa, 7075-T651 akma 503 → emniyet ≥4 [Hesap: 3 g çukur, 0,8–1 g fren, 1,2 g viraj ve 3 g + 1,2 g yanal birlikte]. Yorulma ve kaldırıma çarpma hesaplanmadı.
- **Arka salıncakların uçları değişti** (öndeki gibi GE 10 E yuvası; boyun Ø15, fren diskine yer için). STEP: depoda `out/v13/porya/`. Eski arka salıncak yapılmaz.
