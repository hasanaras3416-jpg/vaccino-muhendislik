# CNC / torna parçaları – durum (27 Aralık 2026)
Her parça yerel koordinatta ayrı STEP; çizimler `CIZIM/` içinde. Çizim ile STEP çelişirse STEP geçerlidir. Tolerans ve malzeme çizimdedir.
CNC uygunluğu `cad step dfm --process cnc` ile denetlendi [Hesap]. **Hiçbiri henüz işletilmesin**: alt takım turunda birlikte kapatılacak.

| Parça | Adet | CNC'ye uygun mu | Ne bekliyor |
|---|---|---|---|
| PO-F ön porya (sol, SAĞ) | 1+1 | **HAYIR.** 23 iç köşe yarıçapsız, 3 yüze düz takım giremiyor | Takım yarıçapına göre yeniden şekillendirme; malzeme kararı (7075 / 7020 / çelik) |
| PO-R arka porya (sol, SAĞ) | 1+1 | **HAYIR.** 3 keskin iç köşe, 9 bıçak ağzı kenar | Aynı |
| FL-F ön göbek flanşı | 2 | **Revizyon ister.** Kama kanalının ucu keskin köşe; parmak freze R5 bırakır | Kanal ucu ya da kama biçimi kararı |
| DT-F ön disk taşıyıcı | 2 | Evet, kanal broş/erozyon ile | FL-F ile birlikte |
| FL-R, DT-R, KM | 2, 2, 4 | Evet (KM: 5 eksen ya da ek bağlama) | Alt takım son kontrolü |
| P4 iç saplama | 2 | Evet | Motor/diferansiyel ölçümü |
| P6, P8 | 2, 2 | Evet; kama **STEP'te yok**, ölçüsü çizimde | P4 ile birlikte |
| **P7 kayar kovan, Rev D** | 2 | Evet; kama kör delikte, broş geçmez (dalma erozyon/vargel) | **Rev C'yi yaptırmayın:** delik boydan boya açıktı, kovan ile mil ucu birleşmiyordu |
| 410 rot iç adaptörü | 2 | Evet (torna) | Rot başı ürünü ele geçince |

Pakette yok: motor asma plakası P1 (4×M8 delik çemberi PCD 62 [VARSAYIM], ölçülmeden kesilmez).
