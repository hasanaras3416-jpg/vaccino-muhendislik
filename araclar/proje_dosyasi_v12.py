"""Vaccino V12 proje dosyası (A4 dikey, PDF) — 20 Ara 2026, okul sunumu ve genel anlatım için.
İş dosyasının (araclar/is_dosyasi.py) görsel dilini kullanır; içerik V12 tasarımının güncel durumudur.
Çıktı: rapor/Vaccino_V12_Proje_Dosyasi.pdf. Çalıştır: python3 araclar/proje_dosyasi_v12.py
Görseller: rapor/v12_mekanik/ (araclar/v12_mekanik_render.py), export/vaccino_v12/goruntu/, rapor/tahrik_hat/, Blender v10 render'ları.
Sayıların kaynağı: DEVIR/17 (V12 testleri), DEVIR/19 (coilover A, MC2, aks mili), out/mesh_kural_v12.json, out/cakisma_brep_v12.json, out/kutle_v11.json."""
import base64, io, json, re, subprocess
from pathlib import Path
from PIL import Image
ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "rapor"; HTML = OUT / "Vaccino_V12_Proje_Dosyasi.html"; PDF = OUT / "Vaccino_V12_Proje_Dosyasi.pdf"
SITE = "https://hasanaras3416-jpg.github.io/vaccino-showcase/"
ZEMIN = (245, 244, 240)

def img(p, maxw=1600, zemin=ZEMIN):
    p = ROOT / p
    if not p.exists(): print("EKSİK GÖRSEL:", p); return ""
    im = Image.open(p); im.thumbnail((maxw, maxw * 2))
    if im.mode in ("RGBA", "LA", "P"):
        im = im.convert("RGBA"); z = Image.new("RGB", im.size, zemin); z.paste(im, mask=im.split()[3]); im = z
    buf = io.BytesIO(); im.convert("RGB").save(buf, "JPEG", quality=86)
    return "data:image/jpeg;base64," + base64.b64encode(buf.getvalue()).decode()
def qr(url):
    import qrcode
    q = qrcode.QRCode(border=1, box_size=10); q.add_data(url); q.make()
    buf = io.BytesIO(); q.make_image(fill_color="#111111", back_color="white").save(buf, "PNG")
    return "data:image/png;base64," + base64.b64encode(buf.getvalue()).decode()

# İş dosyasının CSS'i (tek kaynak) + birkaç ek sınıf
CSS = re.search(r'CSS = """(.*?)"""', (ROOT / "araclar/is_dosyasi.py").read_text(), re.S).group(1) + """
.ok { color:#15803d; font-weight:700 } .acik { color:#b45309; font-weight:700 } .kirmizi { color:#b91c1c; font-weight:700 }
.dar td, .dar th { padding: 1.6mm 1.8mm; font-size: 8.3pt }
.kucuk { font-size: 8.6pt; line-height: 1.45 }
.ser { display:flex; gap:2mm; flex-wrap:wrap; margin-top:2mm }
.etk.olc { background:#dcfce7; color:#166534 } .etk.hes { background:#e0e7ff; color:#3730a3 } .etk.var { background:#fef3c7; color:#92400e } .etk.urn { background:#e0f2fe; color:#075985 }
"""

R10 = "tasarim/gt3d/render/v10/"; MK = "rapor/v12_mekanik/"; V12 = "export/vaccino_v12/goruntu/"
H = dict(kapak=img(R10 + "koyu/gt_on_34.png", 2200, (3, 3, 4)), ust34k=img(R10 + "koyu/gt_ust_34.png", 2000, (12, 13, 15)),
         yan=img("pr/is_dosyasi/yan_kirpik.png", 2000), on34=img(R10 + "gt_on_34.png", 1600), arka34=img(R10 + "gt_arka_34.png", 1400),
         eskiz=img("DEVIR/gorseller/eskiz_gt_eskiz_v3.png", 1000), v6b=img("DEVIR/gorseller/v6b_on_34.png", 1000), cad=img(V12 + "v12_on34.png", 1000),
         k_on=img(MK + "kabuksuz_on34.png", 2000), k_yan=img(MK + "kabuksuz_yan.png", 1800), k_arka=img(MK + "kabuksuz_arka34.png", 1600),
         burun=img(MK + "burun_mc2_kremayer.png", 1600), onkose=img(MK + "on_kose.png", 1400), arkakose=img(MK + "arka_kose.png", 1400),
         tahrik=img("rapor/tahrik_hat/tahrik_hat_1_izometrik.png", 1800), tahrik_kesit=img("rapor/tahrik_hat/tahrik_hat_5_kesit_kose.png", 1400),
         genel=img("rapor/plan/cizim/VCN-v12-000_genel.png", 2000), semg4=img("pr/is_dosyasi/gorsel/semg4_on.png", 1600),
         mimari=img("elektrik/mimari_v1.png", 1800), gantt=img("rapor/plan/sekil/takvim_gantt.png", 1800),
         a1=img("pr/is_dosyasi/gorsel/atolye_kaynak.jpg", 700), a2=img("pr/is_dosyasi/gorsel/atolye_plazma.jpg", 700),
         a3=img("pr/is_dosyasi/gorsel/atolye_arac_kaynak.jpg", 700), a4=img("pr/is_dosyasi/gorsel/atolye_taslama.jpg", 700), qr=qr(SITE))

# Güncel ölçümler (betiklerin çıktısından)
K = json.loads((ROOT / "out/mesh_kural_v12.json").read_text())
BR = json.loads((ROOT / "out/cakisma_brep_v12.json").read_text())
MS = json.loads((ROOT / "out/mesh_kontrol_v12.json").read_text())
MR = json.loads((ROOT / "out/coilover_mr_v12.json").read_text()) if (ROOT / "out/coilover_mr_v12.json").exists() else {}
PARCA = MS["parca_sayisi"]; BOSTA = len(MS["bosta_adaylari"] or []); GERCEK = BR["gercek_cakisma"]
L, G, Y = K["45abc_boyut"]["uzunluk"], K["45abc_boyut"]["genislik_aynalar_haric"], K["45abc_boyut"]["yukseklik"]
def tr(x, n=0): return f"{x:,.{n}f}".replace(",", "X").replace(".", ",").replace("X", ".")

def etk(t):
    s = {"Ölçüm": "olc", "Hesap": "hes", "VARSAYIM": "var", "Ürün": "urn", "Plan": "var", "Beyan": "urn"}.get(t, "")
    return f'<span class="etk {s}">{t}</span>'
def sayfa(icerik, no, baslik, koyu=False, stil="", koyu_no=False):
    return (f'<section class="sayfa{" koyu" if koyu else ""}" style="{stil}">{icerik}<div class="no{" koyuno" if koyu_no else ""}">'
            f'<span>VACCINO V12 · PROJE DOSYASI · ARALIK 2026</span><span>{baslik} · {no:02d}</span></div></section>')
def tablo(satirlar, gen=None, sinif=""):
    bas = "".join(f'<th style="width:{w}%">{h}</th>' if gen else f"<th>{h}</th>" for h, w in zip(satirlar[0], gen or [0] * 9))
    return f'<table class="{sinif}"><tr>{bas}</tr>' + "".join("<tr>" + "".join(f"<td>{c}</td>" for c in r) + "</tr>" for r in satirlar[1:]) + "</table>"
def kartlar(liste, kolon=4, boy=26):
    return f'<div class="grid{kolon}">' + "".join(
        f'<div class="kart" style="padding:4mm"><div class="sayi" style="font-size:{boy if len(a) <= 5 else boy - 7}pt">{a}<small> {u}</small></div><div class="etiket">{t}</div></div>'
        for a, u, t in liste) + "</div>"
OK, ACIK = '<span class="ok">✓</span>', '<span class="acik">açık</span>'

S = []
# 1 KAPAK
S.append(f'''<section class="sayfa koyu" style="padding:0;background:#030304">
<img src="{H["kapak"]}" style="position:absolute;left:0;right:0;bottom:22mm;width:100%;height:170mm;object-fit:cover;object-position:50% 62%">
<div style="position:absolute;left:0;right:0;bottom:22mm;height:170mm;background:linear-gradient(180deg,#030304 0%,rgba(3,3,4,0) 30%,rgba(3,3,4,0) 80%,#030304 100%)"></div>
<div style="position:absolute;top:22mm;left:18mm;right:18mm">
 <div class="ust" style="color:var(--gold2)">Proje Dosyası · Tasarım V12 · Aralık 2026</div>
 <div class="disp" style="font-size:72pt;font-weight:800;letter-spacing:-.045em;line-height:.9;color:#fff">VACCINO</div>
 <div style="width:26mm;height:1.2mm;background:var(--gold2);margin:7mm 0 6mm"></div>
 <div style="font-size:14pt;color:#d6d4cd;max-width:158mm;line-height:1.45">Elektrikli, otonom sürüşe hazır bir GT şehir aracı. Bu dosya aracın bugünkü hâlini anlatır: ne yaptık, neden böyle yaptık, nasıl doğruladık ve sırada ne var.</div>
</div>
<div style="position:absolute;bottom:14mm;left:18mm;right:18mm;display:flex;justify-content:space-between;align-items:flex-end">
 <div><div style="font:700 13pt 'Inter Display';color:#fff">OİB VACCİNO</div><div style="font-size:8.5pt;color:#a9a7a0;margin-top:1mm">Shell Eco-marathon 2027 Urban Concept · TEKNOFEST Robotaksi 2027 Özgün Araç</div></div>
 <div style="font:500 7.5pt 'JetBrains Mono';color:var(--gold2);letter-spacing:.15em;text-align:right">TASARIM V12 · {PARCA} PARÇA<br>20 ARALIK 2026</div>
</div></section>''')

# 2 İÇİNDEKİLER + NASIL OKUNUR
ic = [("01", "Bir bakışta", "Araç, yarışmalar, ana sayılar, alt sistem durumu"), ("02", "Tasarım yolculuğu", "Eskizden V12'ye"),
      ("03", "Kabuğun altında", "Tam mekanik model"), ("04", "Şase", "Alüminyum uzay kafes ve dayanım"),
      ("05", "Süspansiyon ve direksiyon", "Çift salıncak, coilover, kremayer"), ("06", "Fren", "Dört disk, iki ana silindir, otonom fren ünitesi"),
      ("07", "Tahrik", "Motordan tekerleğe güç yolu"), ("08", "Elektrik ve elektronik", "Akü, SEM-G4, otonom donanım"),
      ("09", "Doğrulama", "Hesaplar, analizler, tam araç kontrolleri"), ("10", "Şartname uyumu", "Ölçülen kurallar"),
      ("11", "Üretime hazırlık", "Çizim ve sipariş paketleri"), ("12", "Sezon planı", "Kalite kapıları ve takvim"),
      ("13", "Açık işler ve riskler", "Dürüst durum"), ("14", "Kapanış", "")]
ic_html = "".join(f'<div style="display:flex;gap:5mm;padding:2.4mm 0;border-bottom:.25mm solid var(--line)"><div style="font:700 10pt \'JetBrains Mono\';color:var(--gold);width:9mm">{n}</div><div style="flex:1"><div style="font:600 11pt \'Inter Display\'">{a}</div><div class="etiket" style="margin-top:.5mm">{t}</div></div></div>' for n, a, t in ic)
S.append(sayfa(f'''
<div class="ust">İçindekiler</div><h2>Bu dosyada<br>neler var?</h2><div class="cizgi"></div>
<div class="grid2" style="gap:10mm">
<div>{ic_html}</div>
<div>
 <h3>Nasıl okunur?</h3>
 <p>Her sayfa bir alt sistemi anlatır: önce ne olduğu, sonra neden öyle seçildiği, en sonda nasıl doğrulandığı.</p>
 <p>Takımımızın dürüstlük ilkesi gereği her sayının kaynağını etiketle yazıyoruz:</p>
 <table class="dar" style="margin-top:2mm">
 <tr><td>{etk("Ölçüm")}</td><td>CAD modelinden ya da gerçek parçadan ölçüldü.</td></tr>
 <tr><td>{etk("Hesap")}</td><td>Mühendislik hesabı ya da bilgisayar analizi (FEM, FEA, kinematik). Gerçek testle doğrulanacak.</td></tr>
 <tr><td>{etk("Ürün")}</td><td>Üreticinin katalog değeri.</td></tr>
 <tr><td>{etk("VARSAYIM")}</td><td>Henüz doğrulanmadı; ürün ya da ölçüm gelince kesinleşecek.</td></tr>
 <tr><td>{etk("Plan")}</td><td>Takvimdeki hedef tarih.</td></tr></table>
 <div class="kart" style="margin-top:7mm;background:#0c0d0f;border:0;color:#ecebe6">
  <div class="ust" style="color:var(--gold2);margin-bottom:2mm">Tek cümleyle</div>
  <div style="font:600 12.5pt 'Inter Display';line-height:1.4;color:#fff">Vaccino'nun tasarımı bitti, tam araç bilgisayarda kontrol edildi; şimdi üretime ve gerçek testlere geçiyoruz.</div>
 </div>
</div></div>''', 2, "İçindekiler"))

# 3 BİR BAKIŞTA
S.append(sayfa(f'''
<div class="ust">01 · Bir bakışta</div><h2>Vaccino V12</h2><div class="cizgi"></div>
<img class="foto" src="{H["yan"]}" style="height:70mm;object-fit:cover">
<div style="margin-top:6mm">{kartlar([(tr(L), "mm", f"uzunluk · genişlik {tr(G)} · yükseklik {tr(Y)} (LiDAR dahil) [Ölçüm]"),
    ("168–179", "kg", "sürücüsüz kütle; kabuk sandviç / monolitik (kural ≤225) [Hesap]"),
    ("864", "Wh", "48 V LiFePO₄ akü, 15s3p (kural ≤1000 Wh)"), ("5,88", "m", "dönüş yarıçapı (kural ≤6 m) [Hesap]")])}</div>
<div style="margin-top:4mm">{kartlar([(str(PARCA), "parça", "tam aracın dijital modeli; boşta ya da bağlantısız parça yok [Ölçüm]"),
    ("1080", "mm", "ön iz · dingil mesafesi 2000 mm"), ("2,1", "Hz", "süspansiyon sürüş frekansı, ön ve arka [Hesap]"), ("34", "pafta", "V12 üretim çizim paketi")])}</div>
{tablo([["Alt sistem", "Bugünkü durum", "Sıradaki adım"],
  ["Şase", f"Tasarım bitti; FEM geçti; kaynakçı paftası Rev B hazır {OK}", "Üretim (G2)"],
  ["Süspansiyon / direksiyon", f"Coilover A, Kaz kremayer, köşe taraması 0 çakışma {OK}", "Ön alt salıncak Rev C FEA"],
  ["Fren", f"Ürünler seçildi; otonom fren ünitesi (MC2) çizildi {OK}", "Aktüatör parçalarını almak"],
  ["Tahrik", f"Aks mili sipariş paketi hazır (Bursa) {OK}", "Atölye görüşmesi, mafsal siparişi"],
  ["Kabuk", "V10 tasarım dondu; Konya kalıp devri bekliyor", "A-yüzey ve kalıp"],
  ["Elektrik / otonom", "Mimari v1; SEM-G4 rev 0.2 tasarımı bitti", "Prototip ve masa testi"]], [24, 48, 28], "dar")}
''', 3, "Bir bakışta"))

# 4 TASARIM YOLCULUĞU
S.append(sayfa(f'''
<div class="ust">02 · Tasarım yolculuğu</div><h2>Damla değil,<br>gerçek bir otomobil.</h2><div class="cizgi"></div>
<p style="max-width:160mm">Verimlilik yarışmalarındaki araçların çoğu damla formundadır. Biz uzun kaputlu, geride oturan kabinli bir GT seçtik. Her fikir önce eskizde ve Blender'da denendi; onaydan sonra tek seferde mühendislik modeline (CAD) geçti.</p>
<div class="grid3" style="margin-top:4mm">
 <div><img class="foto" src="{H["eskiz"]}" style="height:44mm"><div class="alt">1 · Eskiz: oranlar ve karakter</div></div>
 <div><img class="foto" src="{H["v6b"]}" style="height:44mm"><div class="alt">2 · 3B stüdyo modeli (Blender)</div></div>
 <div><img class="foto" src="{H["cad"]}" style="height:44mm;background:#e9e9e9"><div class="alt">3 · V12 mühendislik modeli (CAD)</div></div>
</div>
{tablo([["Sürüm", "Ne değişti?"],
 ["v1–v4", "Şase uzay kafesi, çift salıncak süspansiyon, göbek ve tahrik; GT kabuğa uyan kabin kafesi"],
 ["v5–v7", "İz 1080 mm'ye daraltıldı, süspansiyon kinematiği yeniden çözüldü; GT kabuk CAD'e aktarıldı"],
 ["v8–v10", "A direği, silecek, sinyaller, kapı ve bagaj; kabuk tasarımı dondu"],
 ["v11", "Ön rotiller direksiyona izin vermiyordu → ön köşe yeniden tasarlandı; altı mühendislik kararı (bagaj, kemer kulağı, salıncak borusu…)"],
 ["V12", "Seçilen ürünler modele girdi (DNM coilover, Wilwood fren, 7 inç disk, Kaz kremayer); coilover A, otonom fren ünitesi, gerçek kardan mafsalı"]], [16, 84], "dar")}
<div class="grid2" style="margin-top:5mm;gap:5mm"><img class="foto" src="{H["on34"]}" style="height:52mm"><img class="foto" src="{H["arka34"]}" style="height:52mm"></div>
<div class="alt">Kabuk tasarımı (Blender v10 render'ı). Karbon fiber, çok parçalı; kalıp ve üretim Konya'da yapılacak.</div>
''', 4, "Tasarım"))

# 5 KABUĞUN ALTINDA
S.append(sayfa(f'''
<div class="ust">03 · Kabuğun altında</div><h2>{PARCA} parçalık<br>tam araç modeli.</h2><div class="cizgi"></div>
<img class="foto" src="{H["k_on"]}" style="height:112mm;object-fit:cover;object-position:50% 55%">
<div class="alt">V12 tam araç modeli, kabuk gizli [Ölçüm: CAD modelinden render]. Şase, süspansiyon, fren, tahrik, akü, elektronik, koltuk, kemer ve sürücü yerinde.</div>
<img class="foto" src="{H["k_yan"]}" style="height:62mm;object-fit:cover;object-position:50% 60%;margin-top:4mm">
<div class="grid3" style="margin-top:4mm">
 <div><h3>Her parça bağlı</h3><p class="kucuk">Otomatik kontrol, havada duran ya da hiçbir şeye bağlanmayan parça arar. V12'de sonuç: {BOSTA} boşta parça.</p></div>
 <div><h3>İç içe giren yok</h3><p class="kucuk">{PARCA} parçanın tüm çiftleri tarandı; şüpheliler gerçek katı geometriyle doğrulandı. Kalan tek çakışma bilinen ve koltuk seçimine bağlı (sayfa 15).</p></div>
 <div><h3>Tek kaynak</h3><p class="kucuk">Model Python koduyla üretiliyor (build123d). Bir ölçü değişince araç, çizimler ve kontroller yeniden üretilir.</p></div>
</div>''', 5, "Kabuğun altında"))

# 6 ŞASE
S.append(sayfa(f'''
<div class="ust">04 · Şase</div><h2>Hafif ve sağlam:<br>alüminyum uzay kafes.</h2><div class="cizgi"></div>
<img class="foto" src="{H["k_arka"]}" style="height:84mm;object-fit:cover;object-position:50% 55%">
<div style="margin-top:5mm">{kartlar([("25,7", "kg", "şase kütlesi [Hesap]"), ("Ø30×2", "", "6061-T6 alüminyum boru"), ("706", "N·m/°", "burulma rijitliği (hedef ≥600) [Hesap]"), ("1,70", "SF", "700 N takla yükünde güvenlik katsayısı [Hesap]")])}</div>
<div class="grid2" style="margin-top:6mm;gap:7mm">
<div><h3>Neden alüminyum boru kafes?</h3><p class="kucuk">Verimlilik yarışmasında her kilogram enerji demek. 6061-T6 boru hafif, kaynaklanabilir ve kendi atölyemizde işlenebilir. Kafes yapısı yükü borulara eksenel dağıttığı için az malzemeyle rijit bir gövde verir.</p>
<p class="kucuk">Bagaj kuralı (Madde 46h) için arka üst boru <b>sökülebilir</b> yapıldı: flanşlı manşon ve M8 cıvatalar. Sökülü hâlde de dayanım kontrol edildi.</p></div>
<div>{tablo([["Yük durumu", "Sonuç"], ["1 g statik", "SF 3,93 " + etk("Hesap")], ["3 g çukur darbesi", "SF 1,31 " + etk("Hesap")],
  ["700 N takla (Madde 26)", "SF 1,70 " + etk("Hesap")], ["Kask–boru boşluğu", f"{tr(K['26b_kask_boslugu']['en_yakin'][0]['mm'], 1)} mm (kural ≥50) " + etk("Ölçüm")],
  ["46h sökülü, 3 g", "SF 1,32 " + etk("Hesap")]], None, "dar")}
<p class="kucuk" style="margin-top:2mm">3 g'de en zayıf nokta x 2150 alt köşe kaynağı. Kiriş FEM'i 30 yük durumuyla koşuldu; kaynak ve ısıdan etkilenen bölge ayrıca değerlendirilmeli.</p></div>
</div>''', 6, "Şase"))

# 7 SÜSPANSİYON
mr_on = MR.get("on", {}).get("MR_yeni", 0.2971); mr_arka = MR.get("arka", {}).get("MR_yeni", 0.3407)
S.append(sayfa(f'''
<div class="ust">05 · Süspansiyon ve direksiyon</div><h2>Dört köşe<br>çift salıncak.</h2><div class="cizgi"></div>
<div class="grid2" style="gap:5mm">
 <div><img class="foto" src="{H["onkose"]}" style="height:62mm;object-fit:cover"><div class="alt">Ön köşe: CNC porya, 7" disk, coilover, Kaz kremayer rotu</div></div>
 <div><img class="foto" src="{H["arkakose"]}" style="height:62mm;object-fit:cover"><div class="alt">Arka köşe: tahrikli porya, coilover, toe kolu</div></div>
</div>
<div style="margin-top:5mm">{kartlar([("2,1", "Hz", "sürüş frekansı ön 2,13 / arka 2,04 [Hesap]"), ("≤0,23", "°", "bump steer: yaylanırken teker yönü neredeyse sabit [Hesap]"), ("5,88", "m", "dönüş yarıçapı [Hesap]"), ("110", "poz", "yaylanma × direksiyon taraması, 0 çakışma [Ölçüm]")])}</div>
<div class="grid2" style="margin-top:6mm;gap:7mm">
<div><h3>Coilover kararı (seçenek A)</h3>
<p class="kucuk">Dört köşede DNM RCP2S 190×51 coilover ve Türkiye'de bulunabilen 550 lb/in yay {etk("Ürün")}. Bu yay araca göre serttir. Süspansiyonu yumuşatmak için amortisörün alt gözünü salıncak pivotuna yaklaştırdık: kaldıraç oranı (MR) önde {tr(mr_on, 3)}, arkada {tr(mr_arka, 3)} oldu. Teker bu sayede hedef yumuşaklıkta çalışır.</p>
<p class="kucuk"><b>Bisiklet amortisörü güvenli mi?</b> Dağ bisikleti amortisörleri iniş darbelerinde birkaç kN taşır. Bizde statik 1,31 kN, 3 g darbede 3,92 kN {etk("Hesap")}: aynı çalışma aralığında. Şart: yalnız eksenel yük (göz cıvataları eksene dik yapıldı) ve burçların düzenli bakımı.</p></div>
<div><h3>Direksiyon</h3>
<p class="kucuk">Hazır Kaz kremayeri ve kısa porya kolu. Kremayer gerçek boyuna göre iç mafsallar taşındı; 7" diskin tam kilitte rota değmesi V12'de çözüldü (iç mafsal x 290).</p>
{tablo([["Kontrol", "Sonuç"], ["Ön rotil açısı", "5,8 / 6,8° " + OK], ["Rot kuvveti (1,2 g viraj)", "158 N, burkulma SF >100"], ["Ackermann", "%21,9 (sürüşte değerlendirilecek)"], ["Teker açıklığı (48b)", f"en az {tr(K['48b_teker_acikligi']['en_kotu']['en_kucuk_mm'], 1)} mm " + OK]], None, "dar")}</div>
</div>''', 7, "Süspansiyon"))

# 8 FREN
S.append(sayfa(f'''
<div class="ust">06 · Fren</div><h2>İki ana silindir:<br>insan ve otonom.</h2><div class="cizgi"></div>
<img class="foto" src="{H["burun"]}" style="height:88mm;object-fit:cover">
<div class="alt">Burun bölgesi: pedal kutusu, MC1, enine yerleşik otonom fren ünitesi (MC2), Kaz kremayeri.</div>
<div class="grid2" style="margin-top:5mm;gap:7mm">
<div><h3>Sistem</h3><ul class="liste">
<li>Dört tekerde 7" (Ø177,8 mm) disk, Wilwood PS-1 kaliper, piston 1,12" ×4 {etk("Ürün")}</li>
<li>İki Wilwood 260-14957 ana silindir: MC1 sürücü pedalıyla, MC2 otonom sistemle</li>
<li>Arka devrede ayarlı oransal valf (Wilwood 260-8419): arka tekerin önce kilitlenmesini önler</li>
<li>0,8 g frenlemede ayak kuvveti ≈292 N {etk("Hesap")}</li></ul></div>
<div><h3>Otonom fren ünitesi (MC2)</h3>
<p class="kucuk">Hazır kit bulunamadı; kendimiz kuruyoruz. 57 mm fırçasız motor kayışla (HTD-3M, 2:1) SFU1605 bilyalı vidayı döndürür, vida somunu ana silindirin pistonunu iter. Alüminyum kap 4 parça; montaj ve parça paftaları çizildi (VCN-v12-445, 440).</p>
{tablo([["Değer", ""], ["Sürekli itme", "≈1,45 kN " + etk("Hesap")], ["Tepe itme", "≈4,3 kN " + etk("Hesap")], ["Gereken (0,8 g)", "≈1,61 kN " + etk("Hesap")], ["Hız", "≈125 mm/s " + etk("Hesap")]], None, "dar")}
<p class="kucuk" style="margin-top:2mm">Ölçüler ürünler gelince teyit edilecek {etk("VARSAYIM")}. Mekik valfin kurala uygunluğu için organizatöre soru hazır.</p></div>
</div>''', 8, "Fren"))

# 9 TAHRİK
S.append(sayfa(f'''
<div class="ust">07 · Tahrik</div><h2>Motordan tekerleğe<br>güç yolu.</h2><div class="cizgi"></div>
<img class="foto" src="{H["tahrik"]}" style="height:96mm;object-fit:contain;background:#fff">
<div class="alt">Arka tahrik hattı: motor + diferansiyel → iç kardan → kayar kamalı ara mil → dış kardan → göbek flanşı → teker.</div>
<div class="grid2" style="margin-top:5mm;gap:7mm">
<div><ul class="liste">
<li>48 V 1 kW motor ve diferansiyel, takımın kendi sürücüsü SEM-G4 ile</li>
<li>Her yanda iki DIN 808 iğneli kardan mafsalı (Ø20 delik, Ø42 × 82 mm) {etk("Ürün")}</li>
<li>Kayar kamalı ara mil: süspansiyon yaylanırken mil boyu değişebilir</li>
<li>Mil açısı en çok 4,2° {etk("Hesap")}; göbek saplama kayma güvenliği 4,2</li>
<li>Ön disk taşıyıcı 42CrMo4 çeliği ve DIN 6885 kama: kama yüzey basıncı hesabından sonra güçlendirildi</li></ul></div>
<div><img class="foto" src="{H["tahrik_kesit"]}" style="height:56mm;object-fit:contain;background:#fff">
<div class="kart" style="margin-top:4mm;padding:4mm"><h3 style="font-size:11pt">Sipariş paketi hazır</h3><p class="kucuk" style="margin:0">Aks mili için 10 sayfalık paket: çizimler, malzeme, ısıl işlem, kontrol listesi ve atölyeye sorular; STEP dosyaları PDF'in içinde. Bursa'da atölye görüşmesi planlandı.</p></div></div>
</div>''', 9, "Tahrik"))

# 10 ELEKTRİK
S.append(sayfa(f'''
<div class="ust">08 · Elektrik ve elektronik</div><h2>Kendi motor sürücümüz<br>ve otonom beyin.</h2><div class="cizgi"></div>
<div class="grid2" style="gap:5mm">
 <div><img class="foto" src="{H["semg4"]}" style="height:66mm;object-fit:contain;background:#0f2a1b"><div class="alt">SEM-G4 rev 0.2 · takımın tasarladığı 48 V, 1 kW üç faz motor sürücü</div></div>
 <div><img class="foto" src="{H["mimari"]}" style="height:66mm;object-fit:contain;background:#fff"><div class="alt">Elektrik mimarisi v1</div></div>
</div>
<div class="grid3" style="margin-top:6mm;gap:6mm">
<div><h3>Enerji</h3><ul class="liste kucuk">
<li>15s3p LiFePO₄, ≈864 Wh, en çok ≈54,75 V</li><li>BMS paketin içinde; dışarıya tek + / tek −</li><li>Akü → sigorta → acil durdurma kontaktörü → joulemetre → 48 V bara</li><li>Ayrı aksesuar aküsü yok</li></ul>
<p class="kucuk">Hücre kimyası ölçümle teyit edilecek {etk("VARSAYIM")}.</p></div>
<div><h3>SEM-G4</h3><ul class="liste kucuk">
<li>Azami güç 1023 W, 20 km/s'te 4,9 Wh/km {etk("Hesap")}</li><li>Frenlemede enerjinin %59'u geri kazanılıyor (simülasyon)</li><li>Acil durdurma girişi motoru donanımla keser</li><li>Sıradaki adım: prototip ve masa testi</li></ul></div>
<div><h3>Otonom donanım</h3><ul class="liste kucuk">
<li>NVIDIA Jetson AGX Orin</li><li>Hesai JT128 LiDAR, ZED 2i stereo kamera, GPS-RTK</li><li>3 × STM32 CAN hattında: gaz, fren (MC2), direksiyon</li><li>7" Nextion gösterge paneli</li></ul></div>
</div>''', 10, "Elektronik"))

# 11 DOĞRULAMA
S.append(sayfa(f'''
<div class="ust">09 · Doğrulama</div><h2>Her karar<br>bir hesaba dayanır.</h2><div class="cizgi"></div>
<p style="max-width:165mm">V12'de bütün testler yeni geometriyle yeniden koşuldu. Son kontrol zinciri 19 Aralık'ta bitti; sonuçlar aşağıda. FEA'lar doğrusal statik ilk kontroldür: kaynak, yorulma ve temas modellenmedi; gerçek testlerin yerini tutmaz.</p>
{tablo([["Kontrol", "Sonuç", "Durum"],
 ["Şase kiriş FEM, 30 yük durumu", "1 g SF 3,93 · 3 g SF 1,31 · takla SF 1,70", OK],
 ["Porya (Rev G) katı FEA", "tepe 148,8 MPa, SF 3,38; çatal SF ≈4,6", OK],
 ["Alt salıncak yükleri", "SF 3,69; alt rotil 2,26 kN (3 g + 0,8 g fren)", OK],
 ["Ön alt salıncak Rev C (coilover A)", "boru SF ≈1,92 orantıyla; FEA ağı kurulamadı", ACIK],
 ["MC2 beşik braketi FEA", "1840 N'da SF 4,7; kaynak bölgesiyle ≈1,9", OK],
 ["Kütle ve ağırlık merkezi", "sürücüsüz 167,9 / 179,0 kg (kural ≤225)", OK],
 ["Mafsal açıları (tüm rotil ve rot başları)", "hepsi ürün sınırı içinde", OK],
 ["Köşe taraması (110 poz)", "0 çakışma; disk–rot ≈3,4 mm", OK],
 ["Fren hatları", "en yakın boruya 2,6 mm", OK],
 [f"Tam araç çakışma ({PARCA} parça)", f"{MS['cakisma_sayisi']} şüpheli çift → katı doğrulamada {GERCEK} gerçek (bilinen kemer kulağı)", ACIK],
 ["Boşta / bağlantısız parça", f"{BOSTA}", OK],
 ["Şartname geometri kuralları", "hepsi geçti (sayfa 12)", OK]], [38, 50, 12], "dar")}
<div class="grid3" style="margin-top:6mm">
 <div class="kart"><div class="sayi" style="font-size:22pt">4</div><div class="etiket">yeni hata son zincirde yakalandı ve düzeltildi: coilover gözü, MC2 motoru, kardan körüğü, taban bloğu</div></div>
 <div class="kart"><div class="sayi" style="font-size:22pt">3</div><div class="etiket">tur tam araç kontrolü V12 için koşuldu (her biri ≈1,5 saat)</div></div>
 <div class="kart"><div class="sayi" style="font-size:22pt">0</div><div class="etiket">bilinmeyen çakışma kaldı</div></div>
</div>''', 11, "Doğrulama"))

# 12 ŞARTNAME
def kk(a): return OK if K[a].get("gecti") else ACIK
gor = K["28a_gorus"]
S.append(sayfa(f'''
<div class="ust">10 · Şartname uyumu</div><h2>Kuralları<br>modelden ölçüyoruz.</h2><div class="cizgi"></div>
<p style="max-width:165mm">Shell Eco-marathon 2027 şartnamesinin geometri kuralları otomatik betiklerle doğrudan 3B modelden ölçülür. Model değişince kontrol yeniden koşar.</p>
{tablo([["Madde", "Kural", "Ölçülen", ""],
 ["45a–c", "Uzunluk 2200–3500 · genişlik ≤1300 · yükseklik ≤1300 mm", f"{tr(L)} × {tr(G)} × {tr(Y)} mm", kk("45abc_boyut")],
 ["45d–e", "İz ≥1000 mm; dingil mesafesi", "iz 1080 · dingil 2000 mm", kk("45d_iz_45e_dingil")],
 ["45g", "Yerden yükseklik", f"{tr(K['45g_yerden_yukseklik']['mm'])} mm", kk("45g_yerden_yukseklik")],
 ["45f", "Sürücü bölmesi yükseklik ve omuz genişliği", f"{tr(K['45f_surucu_bolmesi']['yukseklik'])} mm · {tr(K['45f_surucu_bolmesi']['omuz_genislik'])} mm", kk("45f_surucu_bolmesi")],
 ["45h", "Sürücüsüz kütle ≤225 kg", "167,9–179,0 kg " + etk("Hesap"), OK],
 ["26b", "Kask ile yapı arası ≥50 mm", f"{tr(K['26b_kask_boslugu']['en_yakin'][0]['mm'], 1)} mm", kk("26b_kask_boslugu")],
 ["46b", "Tekerlekler üstten ve önden/arkadan örtülü", "açık nokta 0", kk("46b_ortme")],
 ["46d", "Kapı açıklığı şablonu", f"şasiye pay {tr(K['46d_kapi_sablonu']['sonuc']['sase_payi_mm'], 1)} mm", kk("46d_kapi_sablonu")],
 ["46h", "Bagaj 500×400×200, yukarı çıkarılabilir", "yolda parça yok (sökülebilir boru ile)", kk("46h_bagaj")],
 ["46j", "Çeki kancası kabuk içinde", f"kanca x {tr(K['46j_ceki_kancasi']['kanca_on_x'])}, kabuk ucu x {tr(K['46j_ceki_kancasi']['kabuk_on_ucu_x'], 1)}", kk("46j_ceki_kancasi")],
 ["48b", "Tekerlek açıklığı, tam dönüş + yaylanma", f"en az {tr(K['48b_teker_acikligi']['en_kotu']['en_kucuk_mm'], 1)} mm", kk("48b_teker_acikligi")],
 ["50g", "Lambalar görünür", "far, ışık bandı, sinyaller", kk("50g_lambalar")],
 ["28a", "Sürücü görüşü", f"A direkleri her yanda ≈15° gölge (35–49°); kural baş hareketine izin verir", "ölçüldü"]], [9, 41, 38, 12], "dar")}
<p class="kucuk" style="margin-top:4mm">Fren ve elektrik kuralları (Madde 37 acil durdurma döngüsü, 51 fren, 57 akü) mimaride karşılandı; fiziksel testleri G3–G7 kapılarında yapılacak.</p>
''', 12, "Şartname"))

# 13 ÜRETİM
S.append(sayfa(f'''
<div class="ust">11 · Üretime hazırlık</div><h2>Çizimden<br>atölyeye.</h2><div class="cizgi"></div>
<img class="foto" src="{H["genel"]}" style="height:96mm;object-fit:contain;background:#fff">
<div class="alt">VCN-v12-000 genel görünüş paftası. Toplu çizim paketi 34 sayfa: şase, salıncaklar, porya, rot, kremayer braketi, MC2 ünitesi, tahrik.</div>
{tablo([["Paket", "İçerik", "Durum"],
 ["V12 çizim paketi", "34 pafta, toplu PDF + STEP", OK + " hazır"],
 ["Şase (VCN-v8-100 Rev B)", "kaynakçıya verilecek 3 sayfa, kaynak sırası", OK + " hazır"],
 ["Göbek / porya CNC paketi", "porya, göbek flanşı, disk taşıyıcı", OK + " hazır"],
 ["Aks mili sipariş paketi", "10 sayfa, STEP ekli; Bursa atölye listesi", OK + " hazır"],
 ["MC2 aktüatör ünitesi", "montaj + 4 parça paftası, satın alma listesi", OK + " hazır"],
 ["Malzeme şartnamesi", "parça → malzeme → ısıl işlem", OK + " hazır"],
 ["Kabuk (Konya)", "A-yüzey, kalıp, flanşlar", ACIK],
 ["Siparişler", "hiçbir sipariş verilmedi; fiyat ve stoklar doğrulanmadı", ACIK]], [30, 50, 20], "dar")}
<div class="grid4" style="gap:3mm;margin-top:5mm">
 <img class="foto" src="{H["a1"]}" style="height:34mm"><img class="foto" src="{H["a2"]}" style="height:34mm"><img class="foto" src="{H["a3"]}" style="height:34mm"><img class="foto" src="{H["a4"]}" style="height:34mm">
</div><div class="alt">Atölyemizden: kaynak, plazma kesim, montaj ve taşlama (2025–2026 sezonu).</div>
''', 13, "Üretim"))

# 14 SEZON PLANI
S.append(sayfa(f'''
<div class="ust">12 · Sezon planı</div><h2>Yedi kalite kapısı.</h2><div class="cizgi"></div>
<p style="max-width:165mm">Bir kapıdan geçmek için kanıt gerekir: test tutanağı, ölçüm ya da kayıt. Geçen yıl Robotaksi'de test videosu aşamasında elendik; bu yüzden takvimin merkezinde uzun bir test dönemi ve erken çekilen video var.</p>
<img class="foto" src="{H["gantt"]}" style="height:84mm;object-fit:contain;background:#fff;margin-top:3mm">
<div class="alt">Sezon takvimi, Aralık 2026 – Haziran 2027 {etk("Plan")}</div>
{tablo([["Kapı", "Tarih", "Ölçüt", "Durum"],
 ["G1 Tasarım dondurma", "21 Ara", "CAD çakışma 0, yay seçimi, çizim seti", "V12 ile büyük ölçüde ✓"],
 ["G2 Üretim başlar", "4 Oca", "Atölye seçimi, malzeme, uzun teslimli siparişler", "sıradaki"],
 ["G3 Yürür şase", "28 Şub", "Süspansiyon, fren, direksiyon, tahrik takılı; ölçü ±1,5 mm", "—"],
 ["G4 İlk sürüş", "14 Mar", "Güç zinciri + acil durdurma testi, manuel sürüş", "—"],
 ["G5 Kabuk takılı", "31 Mar", "Kabuk, camlar, lambalar, silecek, kapı, bagaj", "—"],
 ["G6 Otonom tam tur", "30 Nis", "3 ardışık müdahalesiz tur, 20/20 durma", "—"],
 ["G7 Muayene provası", "10 May", "Bölüm 11 kontrol listesi, tartı, %20 eğimde fren", "—"]], [24, 11, 47, 18], "dar")}
''', 14, "Sezon planı"))

# 15 AÇIK İŞLER
S.append(sayfa(f'''
<div class="ust">13 · Açık işler ve riskler</div><h2>Bitmeyeni<br>bitmiş saymıyoruz.</h2><div class="cizgi"></div>
<div class="grid2" style="gap:7mm">
<div><h3>Mühendislikte açık</h3><ul class="liste kucuk">
<li><b>Ön alt salıncak Rev C FEA:</b> coilover A'dan sonra borudaki eğilme %19 arttı; güvenlik katsayısı orantıyla ≈1,92. Analiz ağı kurulamadı, doğrulanacak.</li>
<li><b>Kemer omuz kulağı ↔ B102 borusu:</b> 192 mm³ çakışma. Koltuk ürünü seçilince kulak konumu birlikte çözülecek.</li>
<li><b>MC2 ünitesi:</b> motor flanşı, vida ve yatak ölçüleri ürün gelince teyit edilecek.</li>
<li><b>Motor / diferansiyel yan yüz delik dairesi (PCD):</b> ölçülecek (62 mm varsayıldı).</li>
<li><b>Mafsal göbek delik derinliği, SIKAC rot başı 13° açı, Kaz gövde çapı:</b> ürünle teyit.</li>
<li><b>Oransal valf eğrisi:</b> pistte ayarlanıp kilitlenecek.</li></ul></div>
<div><h3>Süreçte açık</h3><ul class="liste kucuk">
<li><b>Siparişler:</b> hiçbiri verilmedi; fiyat ve stoklar arama sonucudur.</li>
<li><b>Organizatör sorusu:</b> otonom fren için mekik valf (Madde 51c) yazılı teyidi.</li>
<li><b>Akü:</b> hücre kimyası ölçümü; BMS modeli 15s ile uyumlu mu.</li>
<li><b>Elektronik:</b> STM32 modeli, SEM-G4 konnektör listesi.</li>
<li><b>Kabuk:</b> Konya devri (A-yüzey, kalıp sırası).</li>
<li><b>Robotaksi:</b> test planı ve video; TYF/KTR taslakları hazır.</li></ul></div>
</div>
<h3 style="margin-top:6mm">Riskler</h3>
{tablo([["Risk", "Etkisi", "Önlem"],
 ["Şase üretiminin gecikmesi", "Yürür şase (G3) ve tüm test dönemi kayar", "Paftalar hazır; atölye seçimi Ocak başı"],
 ["Otonom fren ünitesi beklenenden zayıf çıkar", "Otonom durma testi (G6)", "Tepe itme gerekenin ≈2,3 katı; masa testi erken"],
 ["Kabuk kütlesi 46 kg'a çıkar (monolitik)", "Kütle 179 kg, verim düşer", "Sandviç laminat (≈33 kg) Konya ile"],
 ["Test videosunun gecikmesi", "Geçen yılki elenme nedeni", "Video, şablon tarihinden üç hafta önce"]], [32, 34, 34], "dar")}
''', 15, "Açık işler"))

# 16 KAPANIŞ
S.append(f'''<section class="sayfa koyu" style="padding:0">
<img src="{H["ust34k"]}" style="position:absolute;inset:0;width:100%;height:62%;object-fit:cover">
<div style="position:absolute;left:0;right:0;top:48%;height:14%;background:linear-gradient(180deg,rgba(12,13,15,0),#0c0d0f)"></div>
<div style="position:absolute;left:18mm;right:18mm;top:63%">
 <div class="ust" style="color:var(--gold2)">14 · Kapanış</div>
 <div class="disp" style="font-size:31pt;font-weight:700;color:#fff;line-height:1.05">Tasarım bitti.<br>Sıra pistte.</div>
 <div style="display:flex;justify-content:space-between;align-items:flex-end;margin-top:9mm;gap:10mm">
  <div style="font-size:10pt;line-height:1.7;color:#d6d4cd;max-width:120mm">Vaccino'yu sıfırdan, kendimiz tasarladık: şaseyi, süspansiyonu, göbeği, motor sürücüsünü ve otonom sistemi. Ocak'ta üretime, Şubat sonunda yürür şaseye, Nisan'da otonom tam tura hazırlanıyoruz.<br><br>
   <b style="color:#fff">OİB VACCİNO</b> · Takım kaptanı Hasan Aras Aslan<br><span style="color:var(--gold2)">{SITE.replace("https://", "")}</span></div>
  <div style="text-align:center"><img src="{H["qr"]}" style="width:30mm;height:30mm;border-radius:2mm"><div style="font:500 6.5pt 'JetBrains Mono';color:#8f8d86;margin-top:2mm;letter-spacing:.1em">WEB SİTESİ</div></div>
 </div>
 <div style="font-size:8pt;color:#66645e;margin-top:9mm">OİB VACCİNO · Otomotiv Endüstrisi İhracatçıları Birliği Mesleki ve Teknik Anadolu Lisesi · Shell Eco-marathon 2027 · TEKNOFEST Robotaksi 2027</div>
</div></section>''')

html = f'<!DOCTYPE html><html lang="tr"><head><meta charset="utf-8"><title>Vaccino V12 — Proje Dosyası</title><style>{CSS}</style></head><body>{"".join(S)}</body></html>'
HTML.write_text(html, encoding="utf-8")
subprocess.run(["node", str(ROOT / "araclar/html_pdf.js"), str(HTML), str(PDF)], check=True)
HTML.unlink()
print("PDF:", PDF, "sayfa:", len(S))
