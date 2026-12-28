# 29 – Salıncaklar Rev F (28 Aralık 2026)
Kaptan: "Salıncaklara geç". Kaynak: `src/salincak_v13.py` (parça parça kurulum), paket `export/v13_RevD/5_SALINCAK`, görsel `rapor/v13/Vaccino_V13_salincaklar.png`.

## Bulgu: eski FEA iyimserdi
Eski çözümler iç pivotu ankastre alıyordu; GE 10 E serbest döner. `araclar/salincak_mafsal_fea.py` iç pivotları ve rotili küresel mafsal olarak çözer (ccx RIGID BODY). Aynı yöntemle [Hesap, 3 g + 0,8 g fren]:

| Kol | Eski | Rev F | kg (eski → yeni) |
|---|---|---|---|
| Ön alt | 243 MPa, 1,46 | 136 MPa, 2,61 | 1,34 → 1,74 |
| Arka alt | 246 MPa, 1,44 | 176 MPa, 2,01 | 1,80 → 1,97 |
| Ön üst | – | 29 MPa, 12 | 0,64 → 0,64 |
| Arka üst | – | 15 MPa, 23 | 0,67 → 0,66 |

Araç +1,1 kg; porya hafifletmesiyle başa baş. `DEVIR/20` ve `25`'teki alt salıncak emniyetleri (2,2–2,8; 1,5) bu tabloyla değişti.

## Değişenler
Ana bacakta boydan kovan Ø30×2,5; arkada bağ borusu Ø25×3,5 ve kulak altına payanda (amortisör bacağın 28 mm önünde, burulma yapıyor); kulak 6 mm, geniş taban, uçta dönen a4 dikiş; taban plakası 8 mm iki parça; torna uç tapaları (boyun Ø15); yuvalarda segman kanalı; amortisör alt cıvatası M10×55 imbus.
Ön alt kol–çatal boşluğu ±40 mm'de 0,1 → 1,6 mm. Tarama (`araclar/porya_tarama.py`, `salincak_ag.py`) 0 çakışma. Tam araç B grubu yeniden kuruldu, denetimde salıncaklı girişim yok (694 parça).

## Açık
- ✅ Kaptan onayı 28 Aralık ("Salıncakları onayla"). Onaydan sonra eklenen kaynak ayrıntısı: kovanın pivot ucu 3 mm kısa, tek a5 dikiş. Kalan: E355 sertifikası; kaynakçıyla kulak dikişi ve mastar.
- Arka alt tam 2,0'da: pay yok. Yorulma ve kaldırım çarpması hesaplanmadı.
- Alt kol–fren diski ±25'te 1,3 (ön) / 1,8 (arka); −40'ta 0,13 / 0,43, ama amortisör 190 mm'de tam açılınca teker yaklaşık −38 (ön), −33 (arka) mm'de durur. Montajda ölçülecek.
- `rapor/v13` tam araç ve göbek görselleri eski salıncakla çizilmiştir.
