# 37 – Porya Rev H2: kaliperi beklemeyen porya (1 Ocak 2027 gece)
**Kaptan:** parçalar gelene kadar zaman kaybederiz; teknik çizim isteyelim ya da ona göre yapalım. **Kaptan Rev H2'yi onayladı (2 Ocak 2027).** Koşul: eldeki rulman ölçülecek, önce tek ön porya.
Betikler: `src/porya_revh.py`, `araclar/porya_yuk_revh.py`, `porya_fea.py`, `disk_bosluk.py`, `porya_braket_eskiz.py`. Eskiz `rapor/v13/gobek/Vaccino_porya_H2_braket_eskizi.png`.

| Değişen | H1 | H2 |
|---|---|---|
| Kaliper bağlantısı | Wilwood delikleri (58; ±31,75) | sabit arayüz 2 × M8 (56; ±36) + R27 pencere (merkez 72); araya lazer kesim çelik braket |
| Segman kanalı | Ø75,5 | Ø75 H12 (DIN 472) |
| Arka toe kolu | cepli | cepsiz (2,1 kN'da 309 → 120 MPa) |
| Gövde kütlesi ön / arka | 0,892 / 0,963 | 0,861 / 1,041 kg |

**Disk boşluğu [Hesap, mesh, ±40 mm × tam direksiyon, Ø170 × 4 [VARSAYIM kalınlık]]:** disk 2 mm içeri (tekere bakan yüz z 492,3) → alt çatal 2,33; alt salıncak ön 2,20, arka 4,20. Bugünkü yerinde 0,33. Kaliper zarfı (temsili ölçü + 2 mm) gövdeye 1,97.

**Dayanım [Hesap, FEA, 7075-T651 akma 503], en yüksek MPa, ağ 3 mm:**
| Durum | Ön | Arka |
|---|---|---|
| 1,2 g viraj | 92 | 126 |
| 3 g + 1,2 g yanal | 101 | 126 |
| 1 g fren | 54 | 46 |
| Kaldırım: teker merkezinde 3 × yük geri + 3 × yük yukarı [VARSAYIM] | 76 | 45 |
| Rot/toe kolunda 2,1 kN [VARSAYIM] | 217 | 120 |
En düşük emniyet 2,3 (ön rot kolu). Ağ 2,5 mm'de viraj 105 / 139: tepe Ø88 göbek dibindeki keskin köşede ve ağ inceldikçe büyüyor; paftaya R2 kondu, modelde keskin (muhafazakâr). Çatallar ≤117 MPa. M8 kayma emniyeti en az 2,0 (arka üst, kaldırım; önyük 15 kN [VARSAYIM]).
Yorulma [kaba el hesabı]: viraj 0 → 139 MPa, yorulma sınırı 95 [VARSAYIM, 159 × 0,6], Goodman 1,2. Sürekli 1,2 g'de sınırda yeterli; gerçek kullanım daha düşük. Şiddetli kaza darbesi hesaplanmadı.

**Mailler (gönderildi):** yantur@yantur.com.tr ve teknikservis@yukimotor.com: kaliper/disk ölçüsü ve üretici belgesi (51c). Yantur stok: sağ 9, sol 5 [Beyan, sayfa].
