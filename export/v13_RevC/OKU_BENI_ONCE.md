# VACCINO V13 Rev C – tek geçerli kesim paketi (27 Aralık 2026)
**Eski paketler GEÇERSİZ:** `KESIM_A_kabin1230` ve `V13_UST_SASE_KESIM` ile hiçbir parça kesmeyin. Poz numaraları değişti; bu paketin pozları **C-P / C-L** ve **U** ile başlar.

1. `1_ALT_SASE/`: 27 poz, 65 profil (30x50x2: 3 boy, 30x30x2: 3 boy) + 124 plaka + 2 kremayer bloğu. **Şimdi kesilebilir.**
2. `2_UST_SASE/`: 40 boru Ø30x2 (4 boy; 4.'sünden çok artar) + 4 flanş. **Alt şase kaynaklanıp ölçüldükten sonra kesilir.**
3. Tüm şase tek dosyada: `2_UST_SASE/3_montaj/alt_ve_ust_sase_montaj.step`.

## Birleşimler (hiçbir parça diğerinin içine girmez)
- Boru ↔ boru: kurt ağzı. Boru lazeri STEP'i doğrudan okur; elle kesimde `U_Sablon_1e1.pdf` sarılır.
- Boru ↔ kare profil: borunun ucu profilin düz yüzüne tam oturacak açıda kesilir. Yüz düz olduğu için orada ağız gerekmez; profile delik ya da oyuk AÇILMAZ (profili zayıflatır).
- U02 ve U03 (ön çaprazlar) raya çok yatık gelir; rayın üstündeki 5 mm oturma plakasına kaynar.
- Bilgisayar modelinde en büyük boşluk 0,8 mm'dir. Kaynakta 0–1 mm boşluk hedefleyin.
- Profil ve boruların kapalı kalan iç hacimlerine 3 mm hava deliği bırakın.
