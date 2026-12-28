# Şartname uygunluğu – V13 Rev D (28 Aralık 2026)
✅ modelde ölçüldü ya da hesaplandı · 🟡 tasarımda var ama ürün, imalat ya da deneme bekliyor · ❌ düzeltilmeli.
**Araç henüz yok; bu tablo modelin uygunluğudur.** Son sözü teknik muayene söyler. Kaynak: `out/mesh_kural_v13.json` ve FEM çıktıları.

## Shell Eco-marathon 2027, Urban Concept (Bölüm I)
| Madde | İstenen | V13 Rev D | |
|---|---|---|---|
| 26b | Kask çevresinde ≥50 mm | 97,7 mm (en yakın: bölme sacı) | ✅ |
| 26c | Devrilme çubuğu omuzdan geniş | Ana halka 1010 mm dıştan | ✅ |
| 26d | 700 N her yönde | En çok 57 MPa, 2,3 mm (kiriş); çatı düğümü katı FEA 68 MPa | ✅ |
| 27 | Rijit, sızdırmaz, yanmaz bölme | x 2150'de. Sac, halka dikmesi ve üst raylardan geçiyor → arka yüze alınıp çentiklenecek | 🟡 |
| 28a | ±90° görüş | A direkleri 35–49° arasını kapatıyor; baş hareketiyle görülür | 🟡 |
| 28c, 50, 52 | Ayna, lamba, silecek | Lamba yükseklikleri modelde uygun; ürün yok | 🟡 |
| 29 | 5 noktalı kemer, ana yapıya | **Eksik:** omuz borusu var; iki bel ve bir kasık bağlantısı henüz yok, koltukla birlikte konacak. Yarıştan önce zorunlu | 🟡 |
| 30a | <10 s çıkış | Ancak denemeyle | 🟡 |
| 37 | Acil durdurma, ölü adam | Şemada var | 🟡 |
| 45a/b/c | 1000–1300 / 1200–1300 / 2200–3500 | 1210 / 1222 / 3239,6 mm | ✅ |
| 45d/e | Ön iz ≥1000, arka ≥800, dingil ≥1200 | 1080 / 1080 / 2000 mm | ✅ |
| 45f | Bölme ≥880, omuz ≥700 | 926,9 / 1178,7 mm. Taban sacı profil altına inince yükseklik ~10 mm artar | ✅ |
| 45g | Yerden ≥100 | 114 mm (yaylanma/yük payı ayrıca denenecek) | ✅ |
| 45h | ≤225 kg sürücüsüz | ≈188 (monolitik kabuk) / ≈177 (sandviç) [Hesap] | ✅ |
| 46b | Üstten ve önden örtülü | Açık parça yok | ✅ |
| **46d** | Kapıdan 500×800, R50 şablon | **Şase payı 52 mm (yatay). Kabuğun kapı kesim çizgisi ile pay ≈0–5 mm** → çizgi genişletilecek | ❌ kabuk |
| 46h | Bagaj 500×400×200 | Sığıyor; sökülür boru çıkarılarak | ✅ |
| 46j | Çeki kancası, göz ≥30 | Ø32 göz, 6 mm levha, gövde altında. Araç ağırlığıyla çekme denemesi yapılacak | 🟡 |
| 47 | Dönüş ≤6 m | 5,88 / 5,66 m (V12 kinematiği, değişmedi) [Hesap] | ✅ |
| 48b | Teker hiçbir yere değmez | En dar 15,0 mm (ön sol, tam direksiyon, −25 mm) | ✅ |
| 48a, 49c | Jant 14–18", lastik ≥80 mm | Seçilen ürünlere göre uygun; elde ölçülecek | 🟡 |
| 51 | Dört disk, el freni | Tasarımda var; fren testi yapılmadı, mekik valf için organizatör cevabı yok | 🟡 |

**Düzeltme:** V12 raporundaki "kapı şablonu payı 73,4 mm" yanlıştı. Denetim boruların yalnız köşe noktalarına bakıyordu; boru yüzeyi örneklenince gerçek değer çıktı.

## TEKNOFEST Robotaksi, Özgün Araç
2027 şartnamesi henüz yok. Aşağısı **2026 v1.2 (13.03.2026)** iledir; yenisi çıkınca tekrarlanacak.
| İstenen | V13 Rev D | |
|---|---|---|
| Genişlik 120–180 cm | 122,2 | ✅ |
| Yükseklik ≥100 ve <1,25 × genişlik | 121,0 < 152,8 | ✅ |
| Aynı şartnamede "150–225 cm" yükseklik ifadesi de geçiyor | 121 cm bununla uyuşmaz. Muayene tablosu yalnız üstteki koşulu istiyor → **organizatöre yazılı sorulmalı** | ❗ |
| Uzunluk 200–425 cm | 324,0 | ✅ |
| Ön iz >100, arka >80, dingil >130 cm | 108 / 108 / 200 | ✅ |
| Yerden >45 mm | 114 | ✅ |
| Kabuk tekere değmez, sürücü önü görür | Uygun | ✅ |
| Dıştan erişilir acil stop, 2 m içinde durma, UMS-2, fren ve sinyal lambası | Tasarımda; deneme yok | 🟡 |
| Dengelemeli BMS, tabana sabit akü kutusu, sigorta | BMS akünün içinde; kutu yeni tabana göre 15 mm yükseltilecek | 🟡 |
| Yük taşıyan yerde silikon/yapıştırıcı yok | Şase kaynaklı ve cıvatalı | ✅ |
