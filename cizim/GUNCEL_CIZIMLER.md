# Güncel çizimler ve görüntüler: dizin (12 Ara 2026)

Her satırda dosya, ne olduğu ve **v10/v11 için geçerli olup olmadığı** var. Tek gerçek kaynak bu depodur. Bir çizim ile STEP çelişirse STEP geçerlidir.

## Tam araç (v11, son STEP)
| Dosya | Açıklama | Durum |
|---|---|---|
| `export/vaccino_v11/Vaccino_v11_STEP.zip` | v11 tam araç, 10 STEP (390 MB açılmış), ön köşe v11 + borulu salıncaklar | **Güncel.** Notlar: `export/vaccino_v11/OKU_BENI.md` |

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
| `rapor/plan/cizim/VCN-v11-210_alt_salincak_v11_on_sol.pdf` | Ön sol alt salıncak, A3 1:3; pivot arası 130, pivot ekseni–rotil 230, rotil X 75 (±0,5) | **Ön yayın:** boru kesiti B3 kararına bağlı, imalata verilmez |
| `rapor/plan/cizim/VCN-v11-220_ust_salincak_v11_on_sol.pdf` | Ön sol üst salıncak; 130 / 198 / 92,8, rotil 24 yukarıda | Ön yayın (aynı not); gizli çizgiler kapalı |

Eski v8 paftaları:
| Dosya | Açıklama | v10/v11 için durum |
|---|---|---|
| `rapor/plan/cizim/VCN-v8-000_genel.pdf` | Genel görünüş, A3, 3 görünüş + ana ölçüler | **Eski, yerine VCN-v11-000:** v10'da kabuk profili değişti (kaput–ön cam). Ana ölçüler ancak yakın: 3240 × 1222 × 1210. |
| `rapor/plan/cizim/VCN-v8-100_sase.pdf` | Şase (6061 Ø30×2 kafes), A3 | Şase v4, v10'da değişmedi. **Geçerli.** 46h kararı (sökülebilir boru) şaseyi değiştirirse güncellenecek |
| `rapor/plan/cizim/VCN-v8-210_alt_salincak_on_sol.pdf` | Ön sol alt salıncak | **GEÇERSİZ (yerine VCN-v11-210):** hatalı modelden çıktığı için yalnız 31×30 mm'lik çatalı gösteriyor (7 Ara'da fark edilmedi). Kullanmayın |
| `rapor/plan/cizim/VCN-v8-220_ust_salincak_on_sol.pdf` | Ön sol üst salıncak | Eski, yerine VCN-v11-220. Boru kesiti B3 kararına bağlı |
| `rapor/plan/cizim/VCN-v8-510_P1_asma_plaka_sag.pdf` | Motor asma plakası (sağ) | **Taslak:** motor delik çemberi (PCD62) ölçülmeden kesilmeyecek |
| `cizim/asma_plaka_sol.dxf`, `asma_plaka_sag.dxf` | Asma plakası lazer kesim DXF | Aynı not (PCD ölçülmeden kesim yok) |
| `cizim/Gobek_CNC_Siparis.pdf`, `gobek_cnc_parcalari.pdf` | Göbek, porya, jant merkezi, disk taşıyıcı CNC paketi | Göbek ve jant merkezi geçerli. **Ön porya v11'de değişti** (çatal). Disk delik çemberi ticari disk seçilince teyit edilecek |
| `cizim/tahrik_parcalari.pdf` | Tahrik parçaları | Motor ölçüsü bekliyor |
| `cizim/Malzeme_Sartnamesi.pdf` | Malzeme şartnamesi | Geçerli |

## v11 (12 Ara): ön köşe, çalışma sürüyor
| Dosya | Açıklama | Durum |
|---|---|---|
| `rapor/on_rotil_v11/on_rotil_v11.pdf` | Ön rotil v11 açıklama sayfası: GE 10 E salıncak ucunda, M10 cıvata kingpin yönünde, porya çatalı | Konsept, kaptan onaylı. Üretim çizimi, rot gözü kararından sonra (`DEVIR/14` B1) |
| `src/on_kose_v11.py`, `src/arac_v11.py` | v11 ön köşe ve tam araç CAD | v11 STEP hazır: `export/vaccino_v11/` |
| `out/mafsal_aci_v11.json` | Tüm mafsalların eğim açısı (yaylanma ±25 × tam dönüş) | Ön rotil 5,8 / 6,8° (sınır 12°) ✓ |
| `out/kose_tarama_v11.json` | Ön köşe birleşik yaylanma × direksiyon çakışma taraması | Tek bulgu: rot başı porya koluna yaslı → ara burç (`DEVIR/14` B1) |

## Pafta üretimi (yeniden çalıştırmak için)
- Genel: `python3 araclar/glb_parcala.py v11.glb KLASOR` → `cad run araclar/cizim_gorunus.py KLASOR GORUNUS` → `python3 araclar/cizim_pafta_v11.py GORUNUS KLASOR/parcalar.json rapor/plan/cizim`. GLB: `cad run src/arac_v11.py` + `cad model export`.
- Salıncaklar: `cad run araclar/teknik_resim_v11.py .../Vaccino_v11_01b_suspansiyon_direksiyon_teker.step`.
