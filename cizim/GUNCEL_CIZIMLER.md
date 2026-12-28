# Güncel çizimler ve görüntüler: dizin (16 Ara 2026, V12)

Her satırda dosya, ne olduğu ve **v10/v11 için geçerli olup olmadığı** var. Tek gerçek kaynak bu depodur. Bir çizim ile STEP çelişirse STEP geçerlidir.

## V13 Rev D şase (27 Ara 2026, en güncel)
| Dosya | Açıklama | Durum |
|---|---|---|
| `export/v13_RevD/1_ALT_SASE/D_Olculu_Kesim_Paftasi.pdf`, `D_Markalama_Tablosu.pdf` | Alt şase kesim paftası, markalama | **Güncel, kesilebilir** |
| `export/v13_RevD/2_UST_SASE/` | Üst şase listeleri ve 1:1 şablon | Güncel; alt şase kaynağından sonra |
| `cizim/tahrik_parcalari.pdf` | **Rev D:** P7 kör delik. Rev C geçersiz | Güncel, işletme onayı yok |
| `cizim/gobek_cnc_parcalari.pdf` | Göbek/porya | Poryalar ve FL-F revizyon bekliyor (`DEVIR/25`) |

## V12 (16 Ara 2026, en güncel)
| Dosya | Açıklama | Durum |
|---|---|---|
| `cizim/VACCINO_V12_Cizim_Paketi.pdf` | **Toplu teknik resim paketi** (21 sayfa, kapak + içindekiler + açık kalanlar, yer imli) | **Güncel.** Aşağıdaki paftaların hepsi içinde |
| `export/vaccino_v12/Vaccino_v12_STEP.zip` | V12 tam araç, 10 STEP, 595 parça | **Güncel.** Notlar: `export/vaccino_v12/OKU_BENI.md` |
| `export/vaccino_v12/goruntu/v12_*.png` | V12 CAD görüntüleri | Güncel |
| `rapor/plan/cizim/VCN-v12-000_genel.pdf` | Genel görünüş, kabuksuz (yan/üst/ön), A3 1:15 | Güncel (VCN-v11-000 yerine) |
| `rapor/plan/cizim/VCN-v11-420_rot_cubugu.pdf` | Ön rot çubuğu Ø14, **Rev C** boy 271,8 | Güncel |
| `rapor/plan/cizim/VCN-v12-430_kremayer_braketi.pdf` | Kremayer braketi sol (sağ ayna), x 290, Ø38 kelepçe, 6061-T6, A2 1:1 | Güncel, Kaz gövde Ø [VARSAYIM] |
| `rapor/plan/cizim/VCN-v12-440_mc2_besik_braketi.pdf` | Motorlu MC2 beşik braketi | Güncel, aktüatör açık |
| `rapor/plan/cizim/VCN-v12-450_kemer_kulagi_bel_sol.pdf`, `..._451_kemer_kulagi_bacak.pdf` | Kemer kulakları (A2) | Koltuk kararına bağlı |
| `rapor/plan/cizim/VCN-v12-460_rot_ara_burcu.pdf` | Rot başı konik ara burcu (B1), 42CrMo4 | Güncel |
| `rapor/plan/cizim/VCN-v12-500_arka_tahrik_montaji.pdf` | Arka tahrik montajı (sol; sağ ayna), A0 1:2, balonlu parça listesi, mafsal merkezleri 306, açı ≤4,46°, dalma −1,63…+0,69 | Güncel (19 Ara) |
| `rapor/plan/cizim/VCN-v12-505_kardan_mafsal.pdf` | Kardan mafsal DIN 808 tekli iğneli 20/42/82 (norelem 23406-20082), satın alma + işleme notları | Güncel (19 Ara) |
| `cizim/tahrik_parcalari.pdf` | Tahrik parçaları P1, P4, P6, P7, P8 **Rev C** (mafsal 20/42/82; P6 +35 ve P8 ucu araç izine göre) | Güncel (19 Ara) |
| `cizim/gobek_cnc_parcalari.pdf` | Göbek CNC paketi: porya ön **Rev G** (rot cebi x 290), disk taşıyıcı Rev C (7") | Güncel |

## Tam araç (v11, son STEP)
| Dosya | Açıklama | Durum |
|---|---|---|
| `export/vaccino_v11/Vaccino_v11_STEP.zip` | v11 tam araç, 10 STEP, 578 parça. A1–B3 kararları işlenmiş (46h sökülebilir boru + bagaj kabı, kemer kulakları, rot gözü + ara burç, coilover gözleri, Ø25×3,5 ön alt salıncak) | Önceki (V12'den önce). Yerine `export/vaccino_v12/` |

## Tam araç (v10, önceki STEP)
| Dosya | Açıklama | Durum |
|---|---|---|
| `export/vaccino_v10/Vaccino_v10_TAM_STEP.zip` | v10 tam araç tek STEP (543 ürün, 397 MB açılmış) | **Hatalı parça var:** ön alt salıncaklarda yalnız çatal var, borular yok. Arka salıncak çatalları salıncağa bağlı değil (CAD boolean hatası, 12 Ara'da düzeltildi). Yerine `export/vaccino_v11/` kullanın |
| `export/vaccino_v10/Vaccino_v10_STEP_1_mekanik.zip`, `..._2_kabuk.zip` | Aynı araç, alt sistemlere bölünmüş | Kabuk dosyaları geçerli; **mekanik zip'te aynı salıncak hatası var.** Yerine v11 |
| `export/vaccino_v10/OKU_BENI.md` | STEP notları (ofset yüzler, kırpma toleransı) | — |
| `export/vaccino_v10/goruntu/v10_*.png` | v10 CAD görüntüleri: ön, arka, yan, üst, 3/4 açılar, ön cam ve kanatçık detayları | v10 geçerli (en güncel dış görünüş) |
| `tasarim/gt3d/render/v10/karsilastirma_yan_v9_v10.png` | v9–v10 yan profil karşılaştırması (kaput–ön cam geçişi) | Bilgi amaçlı |

## Teknik paftalar (ölçülendirilmiş)
12 Ara'da v11 CAD'inden yeniden üretilenler:
| Dosya | Açıklama | Durum |
|---|---|---|
| `rapor/plan/cizim/VCN-v11-000_genel.pdf` (+ `.png`) | Genel görünüş, A3 1:15, yan/üst/ön + dingil, iz, toplam ölçüler (kabuksuz) | **Güncel** (v11 CAD'inden, borulu salıncaklarla) |
| `rapor/plan/cizim/VCN-v11-210_alt_salincak_v11_on_sol.pdf` | Ön sol alt salıncak, A3 1:3; pivot arası 130, pivot ekseni–rotil 230, rotil X 75 (±0,5); Ø25×3,5 bacaklar, R5 kulak tabanı, kulak ekseni coilover'a dik (4,4°); kaynak a≥3 / a4, Ø10,2 H9 raybalama; FEA SF notu | **Rev B, imalat için** (12 Ara akşam) |
| `rapor/plan/cizim/VCN-v11-220_ust_salincak_v11_on_sol.pdf` | Ön sol üst salıncak; 130 / 198 / 92,8, rotil 24 yukarıda; Ø20×2 | **Rev B, imalat için**; gizli çizgiler kapalı |

Eski v8 paftaları:
| Dosya | Açıklama | v10/v11 için durum |
|---|---|---|
| `rapor/plan/cizim/VCN-v8-000_genel.pdf` | Genel görünüş, A3, 3 görünüş + ana ölçüler | **Eski, yerine VCN-v11-000:** v10'da kabuk profili değişti (kaput–ön cam). Ana ölçüler ancak yakın: 3240 × 1222 × 1210. |
| `rapor/plan/cizim/VCN-v8-100_sase.pdf` | Şase (6061 Ø30×2 kafes), A3, **3 sayfa**: genel görünüş (v11 CAD) + 46h sökülebilir boru + sabit manşon/flanş | **Rev B (15 Ara), kaynakçıya verilebilir:** B066 kaynaklanmaz; manşon 15 + Ø64×6 flanş, boru 396, 4× M8×30 10.9, kaynak sırası (takılı halde puntalama), flanş düzlemselliği 0,1, eşleşmeli delik. Kesim: `kesim_listesi_v32.csv` + `kesim_46h_ek.csv`. Üretici: `araclar/cizim_gorunus.py` (CIZIM_SET=sase) + `cizim_pafta_v11.py` + `sase_46h_cizim.py` |
| `rapor/plan/cizim/VCN-v11-420_rot_cubugu.pdf` | Ön rot çubuğu Ø14, M10 SOL / M10 SAĞ, SW12 ayar ağzı, A3 1:2 | **Rev A (15 Ara).** Boy 269,3 (dış uç payı SIKAC ölçüsü [VARSAYIM], ürünle kesinleşir) |
| `rapor/plan/cizim/VCN-v11-410_rot_ic_adaptor.pdf` | Rot iç uç adaptörü 1/4-28 UNF ↔ M10×1,25 SOL, A3 2:1, torna | **Rev A (15 Ara).** 42CrMo4 +QT SW17 × 44; Kaz çatalı + 1/4" rot başı ile rot arasında; 15 Ara'dan beri ön köşe CAD'inde (TRi Kaz'a göre, DEVIR/15 §3) |
| `rapor/plan/cizim/VCN-v8-210_alt_salincak_on_sol.pdf` | Ön sol alt salıncak | **GEÇERSİZ (yerine VCN-v11-210):** hatalı modelden çıktığı için yalnız 31×30 mm'lik çatalı gösteriyor (7 Ara'da fark edilmedi). Kullanmayın |
| `rapor/plan/cizim/VCN-v8-220_ust_salincak_on_sol.pdf` | Ön sol üst salıncak | Eski, yerine VCN-v11-220 Rev B |
| `rapor/plan/cizim/VCN-v8-510_P1_asma_plaka_sag.pdf` | Motor asma plakası (sağ) | **Taslak:** motor delik çemberi (PCD62) ölçülmeden kesilmeyecek |
| `cizim/asma_plaka_sol.dxf`, `asma_plaka_sag.dxf` | Asma plakası lazer kesim DXF | Aynı not (PCD ölçülmeden kesim yok) |
| `cizim/Gobek_CNC_Siparis.pdf`, `gobek_cnc_parcalari.pdf` (ESKİ; geçerli olan `export/v13_RevD/3_CNC/CIZIM/GOBEK_RevE_paftalari.pdf` ve `KM_kollu_merkez.pdf`) | Göbek, porya, jant merkezi, disk taşıyıcı CNC paketi | **Ön porya Rev E (15 Ara):** rot cebi Kaz iç mafsalının rot doğrultularına göre (dış ölçüler, kol 113,9, kaliper kulağı aynı); Rev D (14 Ara) PS-1 kaliper kulağı, disk 4,8; arka porya Rev D. **Rev C (13 Ara):** ön porya v11 (rotil çatalları, B1 rot çatalı, Kaz kremayeri için direksiyon kolu 113,9 mm), arka porya B1 toe çatalı; toleranslarda ± işareti düzeltildi. Göbek ve jant merkezi geçerli. Disk delik çemberi ticari disk seçilince teyit edilecek |
| `cizim/tahrik_parcalari.pdf` | Tahrik parçaları | Motor ölçüsü bekliyor |
| `cizim/Malzeme_Sartnamesi.pdf` | Malzeme şartnamesi | Geçerli |

## v11 (12 Ara): ön köşe, çalışma sürüyor
| Dosya | Açıklama | Durum |
|---|---|---|
| `rapor/on_rotil_v11/on_rotil_v11.pdf` | Ön rotil v11 açıklama sayfası: GE 10 E salıncak ucunda, M10 cıvata kingpin yönünde, porya çatalı | Konsept, kaptan onaylı. B1 (rot gözü TRo'da, ara burç) 12 Ara akşam uygulandı; bu sayfa B1 öncesini gösterir |
| `src/on_kose_v11.py`, `src/arac_v11.py` | v11 ön köşe ve tam araç CAD | v11 STEP hazır: `export/vaccino_v11/` |
| `out/mafsal_aci_v11.json` | Tüm mafsalların eğim açısı (yaylanma ±25 × tam dönüş) | Ön rotil 5,8 / 6,8° ✓; bump steer ≈0 (B1); coilover gözleri ≤1,4° (B2) |
| `out/kose_tarama_v11.json` | Ön köşe birleşik yaylanma × direksiyon çakışma taraması | B1 sonrası: yalnız ara burç ↔ rot 1,1 mm³ (model artığı) |

## Pafta üretimi (yeniden çalıştırmak için)
- Genel: `python3 araclar/glb_parcala.py v11.glb KLASOR` → `cad run araclar/cizim_gorunus.py KLASOR GORUNUS` → `python3 araclar/cizim_pafta_v11.py GORUNUS KLASOR/parcalar.json rapor/plan/cizim`. GLB: `cad run src/arac_v11.py` + `cad model export`.
- Salıncaklar: `cad run araclar/teknik_resim_v11.py .../Vaccino_v11_01b_suspansiyon_direksiyon_teker.step`.
