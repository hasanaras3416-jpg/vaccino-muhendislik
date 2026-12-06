# CLAUDE.md — Vaccino mühendislik deposu

Bu depo OİB VACCİNO takımının **Vaccino** aracına ait mühendislik işinin tek kaynağıdır. Araç batarya-elektrikli bir şehir aracıdır ve iki yarışmaya hazırlanıyor: Shell Eco-marathon 2027 (Urban Concept, ADC ve Mileage) ve TEKNOFEST Robotaksi 2027 (Özgün Araç).
Kaptan: Hasan Aras Aslan. Depoda **iki ayrı Claude hesabı dönüşümlü çalışır**. Hesaplar birbirinin sohbetini ve hafızasını görmez; ortak bağlam yalnızca bu depodur.

## Oturum başında
1. `DEVIR/00_BASLA_BURADAN.md` ve `DEVIR/09_CALISMA_TERCIHLERI.md` dosyalarını oku.
2. `DEVIR/08_ACIK_ISLER.md` ile `DEVIR/KRONOLOJI.md` dosyasının son girdilerine bak. Son oturumda ne yapıldığını buradan öğrenirsin.
3. Konunun md dosyasını oku: mekanik için `02`, elektrik için `03`, kabuk için `04`, Robotaksi için `05`, site için `06`. Kod ve CAD işinde `07` dosyasını da oku.
4. `git pull` yap. Diğer hesap senden sonra commit atmış olabilir.

## Oturum sonunda (iki hesabın birlikte çalışması buna bağlı)
- İşi commit et ve push et. Yarım iş varsa da `wip:` önekiyle gönder; konteyner kapanınca commit edilmemiş her şey kaybolur.
- `DEVIR/KRONOLOJI.md` dosyasına tarihli kısa bir girdi ekle: ne istendi, ne yapıldı, ne karar verildi, nerede kalındı.
- Durum değiştiyse `DEVIR/08_ACIK_ISLER.md` ve `DEVIR/00_BASLA_BURADAN.md` içindeki durum tablosunu güncelle.
- Commit kimliği: `git -c user.name="Vaccino" -c user.email="noreply@anthropic.com" commit ...`

## Çalışma kuralları (özet; ayrıntılar `DEVIR/09`)
- Kaptanla **Türkçe** konuş. Ton samimi ve takım arkadaşı gibi olsun.
- Dürüstlük esastır. Ölçümle varsayımı ayır ve raporlarda [Ölçüm], [VARSAYIM], [Beyan] etiketlerini kullan. Yapılmamış bir şeye "oldu" deme.
- Şartnameyi kesin uygula ve madde numarasını göster (`kurallar/`).
- Araçta boşta, işlevsiz ya da bağlantısız parça olmaz.
- Tasarım fikri önce 2B eskizde ya da Blender'da denenir. CAD'e yalnızca onaydan sonra, tek seferde geçilir.
- Koordinat sistemi: X geri, Y yukarı (zemin −164), Z sola; birim mm. Dosya ve parça adları Türkçedir.
- Gizlilik: kişisel e-posta gibi bilgiler raporlara ve dış servislere yazılmaz. Takım üyeleri "üye-1" gibi adlandırılır.

## Klasör haritası
Devir belgelerinde geçen `vaccino/` yolu bu deponun köküdür.

| Klasör | İçerik |
|---|---|
| `DEVIR/` | Devir paketi (00–10, KRONOLOJI), `belgeler/` md kopyaları, `gorseller/` |
| `src/` | CAD, FEM ve kinematik betikleri. Güncel tam araç: `src/arac_v7.py`, kabuk: `src/gt_kabuk_cad.py` |
| `out/` | Hesap çıktıları (json/txt) |
| `export/` | `vaccino_v7/`, `minyatur/`, kesim listesi |
| `tasarim/` | 2B eskizler ve Blender stil modeli (`gt3d/gt_kabuk_v6.py`, render'lar) |
| `robotaksi/` | TYF ve KTR üreticileri ile çıktıları |
| `elektrik/` | Mimari, fren şemaları, hesaplar, Nextion |
| `rapor/` | PDF raporlar ve şekiller |
| `cizim/` | Üretim çizimleri (CNC, DXF, malzeme şartnamesi) |
| `sim/` | URDF, MJCF, parametreler |
| `araclar/` | Rapor, site ve demet üreticileri |
| `kurallar/` | Şartname PDF'leri |
| `girdiler/`, `input/` | Ekipten gelen girdiler (SEM-G4, koltuk, sürücü, göbek modelleri) |
| `RAPOR_*.md` | Alt sistem raporları |

## Depoda olmayanlar
- **`Vaccino_v7_GT_tam.step` (212 MB):** GitHub sınırını aştığı için depoda yok. Kaptanda `Vaccino_v7_GT_STEP.zip` olarak duruyor. Gerekirse `src/arac_v7.py` ile yeniden üretilebilir.
- **`fea/`** (CalculiX katı FEA) ve **`teslim/`** (parça kütüphanesi): `DEVIR/07` bu klasörlerden bahsediyor ama devir zip'lerinde yoktular. Lazım olursa kaptandan iste.

## Araçlar
CAD için `cad` (text-to-cad, build123d) kullanılır. Komutlar, süreler ve **öğrenilen dersler** `DEVIR/07_KOD_VE_IS_AKISI.md` dosyasındadır; CAD işine başlamadan oku. Web sitesi ayrı bir depodadır: `hasanaras3416-jpg/vaccino-showcase`. Orada dal açılır, PR gönderilir, sonra birleştirilir.
