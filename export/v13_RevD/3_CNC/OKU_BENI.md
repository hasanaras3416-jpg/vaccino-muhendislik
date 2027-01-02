# CNC / torna parçaları – durum (27 Aralık 2026)
Her parça yerel koordinatta ayrı STEP; çizimler `CIZIM/` içinde. Çizim ile STEP çelişirse STEP geçerlidir. Tolerans ve malzeme çizimdedir.
CNC uygunluğu `cad step dfm --process cnc` ile denetlendi [Hesap]. **Yalnız porya (PO-HF, PO-HR, PO-HU, PO-HA) onaylıdır; önce 1 ön sol gövde + 1 üst + 1 alt çatal işlenir ve denenir. Diğerleri işletilmesin.**

| Parça | Adet | CNC'ye uygun mu | Ne bekliyor |
|---|---|---|---|
| **PO-HF / PO-HR porya gövdesi, Rev H2** (ön / arka; sol + SAĞ) | 1+1 / 1+1 | **Evet**, 3 eksen freze, 3 bağlama, 0 hata | Onaylı; işlemeden önce eldeki rulman ölçülür. Önce 1 ön gövde |
| **PO-HU üst çatal, PO-HA alt çatal** | 4, 4 | **Evet**, 0 hata. Dört köşede aynı parça | Gövdeyle birlikte |
| **FL-F ön göbek flanşı, Rev E** | 2 | **Evet**, 0 hata (kama kanalı ucu artık R5) | Rulman ürün teyidi (Ø35 k5) |
| **DT-F ön disk taşıyıcı, Rev E** | 2 | Evet, kama kanalı broş/erozyon ile | FL-F ile birlikte |
| **FL-R, DT-R, Rev E; KM** | 2, 2, 4 | Evet (KM: jant iç çapı ölçülmeden işlenmez) | Jant ölçüsü; FL-R kaması P8 ile birlikte |
| P4 iç saplama | 2 | Evet | Motor/diferansiyel ölçümü |
| P6, **P8 (Rev E)** | 2, 2 | Evet; kama **STEP'te yok**, ölçüsü çizimde | P4 ile birlikte |
| **P7 kayar kovan, Rev D** | 2 | Evet; kama kör delikte, broş geçmez (dalma erozyon/vargel) | **Rev C'yi yaptırmayın:** delik boydan boya açıktı, kovan ile mil ucu birleşmiyordu |
| 410 rot iç adaptörü | 2 | Evet (torna) | Rot başı ürünü ele geçince |

Pakette yok: motor asma plakası P1 (4×M8 delik çemberi PCD 62 [VARSAYIM], ölçülmeden kesilmez).

## Porya Rev H2 (KAPTAN ONAYLI, 2 Ocak 2027; H1 gövde STEP'leri geçersiz)
- **Kaliperi beklemez:** gövdede sabit arayüz var: 2 × M8 (x ±56, y ±36) ve piston penceresi R27 (merkez x ±72). Kaliper, okulda lazerle kesilecek çelik brakete bağlanır; kaliper değişirse yalnız braket değişir. Piston gövdesi en çok ≈Ø50 olmalı.
- Segman kanalı Ø75 H12. Arka toe kolunda cep yok. Ön gövde 0,861, arka 1,041 kg. DFM 0 hata, 3 bağlama.
- İşlemeden önce eldeki iki rulmanın dış çapı, iç çapı ve genişliği mikrometreyle ölçülür.
- DT-F/R tornada yapılabilir ama **disk delikleri ve pilot, disk elde ölçülünce** işlenir; disk Ø170, V13 konumundan 2 mm içeri.
- Ham malzeme 7075-T651, 60 mm levha: ön 2 × 280×190, arka 2 × 280×230; çatallar 4 × 50×90×50 ve 4 × 70×85×50.

## Porya Rev H1 (ESKİ, 28 Aralık, hafifletildi; 27 Aralık STEP'leri ve PO-F, PO-R geçersiz)
- Pafta: `CIZIM/PO-H_porya_paftalari.pdf`. Köşe başına: 1 gövde, 1 üst çatal (3 × M8×30 8.8 + pul), 1 alt çatal (4 × M8×25 8.8 + pul), M8 Helicoil 1D. Sıkma yaklaşık 20 N·m [VARSAYIM, cıvata sertifikasıyla teyit], orta kuvvet diş kilidi.
- En yüksek gerilme 123 MPa, 7075-T651 akma 503 → emniyet ≥4 [Hesap: 3 g çukur, 0,8–1 g fren, 1,2 g viraj ve 3 g + 1,2 g yanal birlikte]. Yorulma ve kaldırıma çarpma hesaplanmadı.
- **Salıncaklar Rev F:** `5_SALINCAK` klasörü. Eski ön ve arka salıncaklar yapılmaz.

## Göbek Rev E (28 Aralık)
- Paftalar: `CIZIM/GOBEK_RevE_paftalari.pdf` (FL-F, FL-R, DT-F, DT-R, P8). Eski sayfalar paketten çıkarıldı. KM ayrı: `KM_kollu_merkez.pdf`.
- **Çift işlenecekler:** FL-R iç kaması ile P8 dış kaması; DT-R ile P8'in 4 × Ø5 pim delikleri (aynı şablon). Aynı atölyeye verin.
- Kama dişleri ve vida dişleri STEP'te yoktur, ölçüsü paftadadır.
- Eski sürümden fark: kanal uçları R5 + MB 6 oluğu; mil taşıyıcı yüzünden 2 mm geride; pimler 4 × Ø5 PCD 43; P8 yaka Ø54, Ø22 gövde flanştan 2 mm kısa, aks somunu altına Ø37×3 pul.
