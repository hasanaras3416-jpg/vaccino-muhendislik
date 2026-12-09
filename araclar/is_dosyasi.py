"""Vaccino sponsorluk ve iş birliği dosyası (A4 dikey, PDF). HTML üretir, Chromium (Playwright) ile basar.
Çıktı: pr/is_dosyasi/Vaccino_Is_Dosyasi_2027.pdf (+ .html). Çalıştır: python3 araclar/is_dosyasi.py
Bütün sayılar depodaki hesap/CAD çıktılarından ya da kaynaklı dış bilgilerden gelir; doldurulacak alanlar sarı vurgulu (BOSLUK)."""
import base64, io, json, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "pr/is_dosyasi"; OUT.mkdir(parents=True, exist_ok=True)

# ---------- doldurulacak alanlar (kaptan verince burada değişir)
B = dict(
    eposta="[takım e-postası]", telefon="[telefon]", instagram="[@instagram]", linkedin="[LinkedIn]",
    sehir="[şehir]", uye="[≈20]", kurulus="[kuruluş yılı]",
    paket_ana="[tutar]", paket_platin="[tutar]", paket_altin="[tutar]", paket_gumus="[tutar]",
    toplam_butce="[sezon bütçesi]",
)
SITE = "https://hasanaras3416-jpg.github.io/vaccino-showcase/"

def img(p, maxw=None):
    p = ROOT / p
    if not p.exists(): return ""
    if maxw:
        from PIL import Image
        im = Image.open(p); im.thumbnail((maxw, maxw * 2)); buf = io.BytesIO()
        im.convert("RGB").save(buf, "JPEG", quality=88); return "data:image/jpeg;base64," + base64.b64encode(buf.getvalue()).decode()
    return "data:image/png;base64," + base64.b64encode(p.read_bytes()).decode()
def qr(url):
    import qrcode
    q = qrcode.QRCode(border=1, box_size=10); q.add_data(url); q.make()
    buf = io.BytesIO(); q.make_image(fill_color="#111111", back_color="white").save(buf, "PNG")
    return "data:image/png;base64," + base64.b64encode(buf.getvalue()).decode()
def b(k): return f'<span class="bosluk">{B[k]}</span>' if B[k].startswith("[") else B[k]

R10 = "tasarim/gt3d/render/v10/"
H = dict(kapak=img(R10 + "koyu/gt_on_34.png", 2200), ust34k=img(R10 + "koyu/gt_ust_34.png", 2000), refk=img(R10 + "koyu/gt_ref_34.png", 2000),
         yank=img("pr/is_dosyasi/yan_kirpik.png", 2000), on34=img(R10 + "gt_on_34.png", 1800), yan=img(R10 + "gt_yan.png", 2000),
         arka34=img(R10 + "gt_arka_34.png", 1600), arka=img(R10 + "gt_arka.png", 1400), ust34=img(R10 + "gt_ust_34.png", 1600),
         on=img(R10 + "gt_on.png", 1400),
         sase=img("rapor/plan/foto/sase.png", 1200), onkose=img("rapor/plan/foto/on_kose_tekerli.png", 1000),
         gobek=img("rapor/plan/foto/gobek.png", 900), kokpit=img("rapor/plan/foto/kokpit.png", 1000),
         elektronik=img("rapor/plan/foto/elektronik.png", 1000), arkatahrik=img("rapor/plan/foto/arka_tahrik.png", 1000),
         mimari=img("rapor/plan/sekil/mimari.png", 1600), sensor=img("rapor/plan/sekil/sensor-yerlesimi.png", 1400),
         ikiz=img("rapor/plan/sekil/dijital-ikiz.png", 1400), gantt=img("rapor/plan/sekil/takvim_gantt.png", 1800),
         eskiz=img("DEVIR/gorseller/eskiz_gt_eskiz_v3.png", 1200), v6b=img("DEVIR/gorseller/v6b_on_34.png", 1200),
         cad=img("export/vaccino_v10/goruntu/v10_on34.png", 1200), logo=img("rapor/logo_vaccino.jpg", 400), qr=qr(SITE))

CSS = """
@page { size: A4; margin: 0 }
* { box-sizing: border-box; margin: 0; padding: 0 }
:root { --ink:#111214; --mute:#5d6168; --gold:#b49a5e; --gold2:#cbb98b; --amber:#d97706; --paper:#f5f4f0; --line:#dcd9d1 }
body { font-family: Inter, sans-serif; color: var(--ink); -webkit-print-color-adjust: exact; print-color-adjust: exact }
.sayfa { width: 210mm; height: 297mm; position: relative; overflow: hidden; page-break-after: always; background: var(--paper); padding: 18mm 17mm 16mm }
.koyu { background: #0c0d0f; color: #ecebe6 }
.koyu .mute, .koyu p { color: #a9a7a0 }
h1, h2, h3, .disp { font-family: "Inter Display", Inter, sans-serif; letter-spacing: -0.02em }
h2 { font-size: 30pt; font-weight: 700; line-height: 1.05; margin-bottom: 6mm }
h3 { font-size: 13pt; font-weight: 600; margin-bottom: 2mm }
p { font-size: 10.2pt; line-height: 1.55; color: #33363b; margin-bottom: 3mm }
.ust { font: 600 7.5pt "JetBrains Mono", monospace; letter-spacing: .18em; text-transform: uppercase; color: var(--gold); margin-bottom: 4mm }
.no { position: absolute; bottom: 9mm; left: 17mm; right: 17mm; display: flex; justify-content: space-between; font: 500 7pt "JetBrains Mono", monospace; color: #9a978f; letter-spacing: .12em }
.koyu .no { color: #66645e }
.cizgi { width: 22mm; height: 1.2mm; background: var(--gold); margin: 0 0 6mm }
.bosluk { background: #fde68a; color: #7c2d12; padding: 0 1.2mm; border-radius: 1mm; font-weight: 600 }
.grid2 { display: grid; grid-template-columns: 1fr 1fr; gap: 7mm }
.grid3 { display: grid; grid-template-columns: repeat(3, 1fr); gap: 5mm }
.grid4 { display: grid; grid-template-columns: repeat(4, 1fr); gap: 4mm }
.sayi { font: 700 30pt "Inter Display"; letter-spacing: -0.03em; line-height: 1 }
.sayi small { font-size: 12pt; font-weight: 600 }
.etiket { font-size: 8pt; color: var(--mute); margin-top: 1.5mm; line-height: 1.35 }
.koyu .etiket { color: #8f8d86 }
.kart { background: #fff; border: 0.3mm solid var(--line); border-radius: 2.5mm; padding: 5mm }
.koyu .kart { background: #16171a; border-color: #2a2b2f }
.foto { width: 100%; border-radius: 2.5mm; display: block; object-fit: cover }
.alt { font: 500 7.2pt Inter; color: var(--mute); margin-top: 1.5mm }
table { width: 100%; border-collapse: collapse; font-size: 8.8pt }
td, th { padding: 2.2mm 2mm; border-bottom: 0.25mm solid var(--line); text-align: left; vertical-align: top }
th { font: 600 7pt "JetBrains Mono"; letter-spacing: .1em; text-transform: uppercase; color: var(--mute) }
.etk { display: inline-block; font: 600 6.5pt "JetBrains Mono"; letter-spacing: .08em; padding: .6mm 1.6mm; border-radius: 1mm; background: #ece8dd; color: #6b5a2e }
.tick { color: var(--gold); font-weight: 700 }
ul.liste { list-style: none } ul.liste li { font-size: 9.8pt; line-height: 1.5; padding: 1.4mm 0 1.4mm 5mm; position: relative; color: #33363b }
ul.liste li:before { content: ""; position: absolute; left: 0; top: 3.2mm; width: 2mm; height: .6mm; background: var(--gold) }
.koyu ul.liste li { color: #c9c7c0 }
"""

def sayfa(icerik, no, baslik, koyu=False, stil=""):
    return f'<section class="sayfa{" koyu" if koyu else ""}" style="{stil}">{icerik}<div class="no"><span>VACCINO · OİB VACCİNO · 2026–2027</span><span>{baslik} · {no:02d}</span></div></section>'

S = []
# 1 KAPAK
S.append(f'''<section class="sayfa koyu" style="padding:0;background:#030304">
<img src="{H["kapak"]}" style="position:absolute;left:0;right:0;bottom:22mm;width:100%;height:170mm;object-fit:cover;object-position:50% 62%">
<div style="position:absolute;left:0;right:0;bottom:22mm;height:170mm;background:linear-gradient(180deg,#030304 0%,rgba(3,3,4,0) 30%,rgba(3,3,4,0) 80%,#030304 100%)"></div>
<div style="position:absolute;top:22mm;left:18mm;right:18mm">
 <div class="ust" style="color:var(--gold2)">Sponsorluk ve İş Birliği Dosyası · 2026–2027</div>
 <div class="disp" style="font-size:72pt;font-weight:800;letter-spacing:-.045em;line-height:.9;color:#fff">VACCINO</div>
 <div style="width:26mm;height:1.2mm;background:var(--gold2);margin:7mm 0 6mm"></div>
 <div style="font-size:14pt;color:#d6d4cd;max-width:155mm;line-height:1.45">Türkiye'den çıkan, otonom sürüşe hazır, elektrikli bir GT şehir aracı. Lise öğrencileri tarafından, bir otomotiv mühendislik ekibinin titizliğiyle tasarlandı.</div>
</div>
<div style="position:absolute;bottom:14mm;left:18mm;right:18mm;display:flex;justify-content:space-between;align-items:flex-end">
 <div><div style="font:700 13pt 'Inter Display';color:#fff">OİB VACCİNO</div><div style="font-size:8.5pt;color:#a9a7a0;margin-top:1mm">Shell Eco-marathon 2027 · TEKNOFEST Robotaksi 2027</div></div>
 <div style="font:500 7.5pt 'JetBrains Mono';color:var(--gold2);letter-spacing:.15em;text-align:right">TASARIM v10 · ARALIK 2026</div>
</div></section>''')

# 2 BİR LİSE TAKIMINDAN FAZLASI
S.append(sayfa(f'''
<div class="ust">01 · Biz kimiz</div><h2>Bir lise takımından<br>fazlası.</h2><div class="cizgi"></div>
<div class="grid2" style="gap:10mm">
<div>
<p style="font-size:11.5pt;color:var(--ink)">Sponsor adaylarından en sık şunu duyduk: <i>“Önce planınızı yapın, sonra konuşalım.”</i> Bu dosya o planın kendisi.</p>
<p>OİB VACCİNO, Otomotiv Endüstrisi İhracatçıları Birliği Mesleki ve Teknik Anadolu Lisesi öğrencilerinden kurulu, mekanik, elektrik-elektronik, yazılım ve PR birimleri olan disiplinler arası bir takımdır. Vaccino'yu sıfırdan tasarlıyoruz: şaseyi, süspansiyonu, tekerlek göbeğini, motor sürücü kartını ve otonom yazılımı kendimiz geliştiriyoruz.</p>
<p>Fark yaratan şey süreç: aracın her parçası tek bir dijital modelde birbirine bağlı; her tasarım kararı hesapla, her hesap şartname maddesiyle eşleşiyor. Bir sorunu sahada değil, ekranda buluyoruz.</p>
</div>
<div>
 <div class="kart" style="margin-bottom:5mm"><div class="sayi">543</div><div class="etiket">parçalı tam araç dijital modeli: şase, süspansiyon, fren, elektronik, karbon kabuk; tek STEP dosyası</div></div>
 <div class="grid2" style="gap:5mm">
  <div class="kart"><div class="sayi">3,9</div><div class="etiket">şasenin 1 g güvenlik katsayısı (sonlu elemanlar, bağımsız çözücüyle doğrulandı)</div></div>
  <div class="kart"><div class="sayi">12</div><div class="etiket">şartname kontrolü 3B modelden otomatik ölçülüyor</div></div>
  <div class="kart"><div class="sayi">1</div><div class="etiket">kendi tasarımımız motor sürücü kartı: SEM-G4</div></div>
  <div class="kart"><div class="sayi">2</div><div class="etiket">yarışma: uluslararası Shell Eco-marathon ve TEKNOFEST</div></div>
 </div>
</div></div>
<img class="foto" src="{H["on34"]}" style="height:88mm;margin-top:8mm">
''', 2, "Biz kimiz"))

# 3 YARIŞMALAR
S.append(sayfa(f'''
<div class="ust">02 · Sahne</div><h2>İki büyük sahne,<br>tek araç.</h2><div class="cizgi"></div>
<div class="grid2" style="gap:8mm">
<div class="kart">
 <div class="etk">ULUSLARARASI</div><h3 style="margin-top:3mm">Shell Eco-marathon 2027</h3>
 <p>Dünyanın en köklü öğrenci verimlilik yarışmalarından biri. Avrupa ve Afrika etabı 2026'da Polonya'daki Silesia Ring pistinde, 25'i aşkın ülkeden 120'yi aşkın üniversite ve lise takımıyla koşuldu.</p>
 <ul class="liste"><li><b>Urban Concept</b> sınıfı: kapılı, farlı, silecekli gerçek bir şehir aracı</li><li><b>Mileage:</b> en az enerjiyle en uzun yol</li><li><b>Autonomous Driving Challenge:</b> aynı aracın sürücüsüz görevleri</li></ul>
</div>
<div class="kart">
 <div class="etk">ULUSAL</div><h3 style="margin-top:3mm">TEKNOFEST Robotaksi 2027</h3>
 <p>Türkiye'nin en büyük teknoloji festivali. TEKNOFEST İstanbul 2025, 1 milyon 32 bin ziyaretçiyi ağırladı; yarışmalara 1 milyonu aşkın başvuru yapıldı.</p>
 <ul class="liste"><li><b>Özgün Araç</b> kategorisi: kendi tasarladığımız araçla</li><li>Şerit takibi, trafik ışığı ve tabela, yaya ve engel, park görevleri</li><li>Raporlar ve test videosuyla çok aşamalı eleme</li></ul>
</div></div>
<div class="grid2" style="gap:8mm;margin-top:8mm">
<div><h3>Geçmişimiz</h3>
<ul class="liste"><li>Okulumuz TEKNOFEST 2025 Robotaksi Hazır Araç kategorisinde <b>En İyi Takım Ödülü</b>'nü aldı.</li>
<li>2026'da Özgün Araç kategorisinde Teknik Yeterlilik Formu ve Kritik Tasarım Raporu aşamalarını geçtik.</li>
<li>Test videosu aşamasında elendik. Bu dersi 2027 planının merkezine koyduk: araç üzerinde uzun bir test dönemi ve videonun takvimden üç hafta önce çekilmesi.</li></ul></div>
<div><img class="foto" src="{H["arka34"]}" style="height:70mm"><div class="alt">Vaccino v10 · arka üç çeyrek · amber pençe sinyaller ve tam genişlik ışık bandı</div></div>
</div>
<div class="alt" style="position:absolute;bottom:16mm;left:17mm;right:17mm">Kaynaklar: Shell Eco-marathon 2026 katılım bilgisi üniversite basın açıklamaları (ÇVUT Prag, BTU Cottbus, Lublin TÜ); TEKNOFEST 2025 ziyaretçi sayısı DHA ve T3 Vakfı.</div>
''', 3, "Sahne"))

# 4 ARAÇ
S.append(sayfa(f'''
<div class="ust">03 · Araç</div><h2>Vaccino v10</h2><div class="cizgi"></div>
<img class="foto" src="{H["yank"]}" style="height:88mm;object-fit:cover">
<div class="grid4" style="margin-top:7mm">
 <div><div class="sayi">3240<small> mm</small></div><div class="etiket">uzunluk · genişlik 1222 · yükseklik 1210</div></div>
 <div><div class="sayi">154<small> kg</small></div><div class="etiket">sürücüsüz hedef kütle (hesap)</div></div>
 <div><div class="sayi">48<small> V</small></div><div class="etiket">LiFePO₄ akü, 15s3p, ≈864 Wh</div></div>
 <div><div class="sayi">5,65<small> m</small></div><div class="etiket">dönüş yarıçapı (kural ≤6 m)</div></div>
</div>
<table style="margin-top:8mm">
<tr><th style="width:30%">Sistem</th><th>Çözüm</th></tr>
<tr><td>Şase</td><td>6061-T6 alüminyum boru uzay kafes (Ø30×2), 25,7 kg; 700 N takla yükünde güvenlik katsayısı 1,70</td></tr>
<tr><td>Süspansiyon</td><td>Dört köşe çift salıncak, coilover; bump steer ≈0°; iz 1080 mm, dingil 2000 mm</td></tr>
<tr><td>Tekerlek ve fren</td><td>Michelin 95/80 R16; CNC 7075-T6 porya; dört diskli hidrolik fren, otonom ikinci ana silindir</td></tr>
<tr><td>Tahrik</td><td>48 V 1 kW motor + diferansiyel, takımın kendi motor sürücüsü SEM-G4</td></tr>
<tr><td>Otonom donanım</td><td>NVIDIA Jetson AGX Orin, Hesai JT128 LiDAR, ZED 2i stereo kamera, GPS-RTK, 3 × STM32 / CAN</td></tr>
<tr><td>Gövde</td><td>Çok parçalı karbon fiber GT kabuk; Konya'da kalıp ve üretim</td></tr>
</table>''', 4, "Araç"))

# 5 TASARIM HİKÂYESİ
S.append(sayfa(f'''
<div class="ust">04 · Tasarım</div><h2>Damla değil,<br>gerçek bir otomobil.</h2><div class="cizgi"></div>
<p style="max-width:150mm">Verimlilik yarışmalarındaki araçların çoğu damla formundadır. Biz farklı bir yol seçtik: uzun kaputlu, geride oturan kabinli, karakterli bir GT. Fikirler önce eskizde ve 3B stüdyo modelinde olgunlaştı, onaydan sonra tek seferde mühendislik modeline geçti.</p>
<div class="grid3" style="margin-top:6mm">
 <div><img class="foto" src="{H["eskiz"]}" style="height:52mm"><div class="alt">1 · Eskiz: oranlar ve karakter çizgileri</div></div>
 <div><img class="foto" src="{H["v6b"]}" style="height:52mm"><div class="alt">2 · 3B stüdyo modeli (Blender)</div></div>
 <div><img class="foto" src="{H["cad"]}" style="height:52mm;background:#e9e9e9"><div class="alt">3 · Mühendislik modeli (CAD), tüm sistemlerle</div></div>
</div>
<div class="grid2" style="margin-top:8mm;gap:8mm">
<div><h3>Tasarım dili</h3><ul class="liste">
<li>Jaguar esinli geniş ızgara, beş altın çıta</li><li>Dışa açılan “pençe” farlar, amber sinyal şeridiyle</li>
<li>Fastback çatı, ducktail ve tam genişlik ışık bandı</li><li>Dörder bıçaklı “aslan pençesi” sinyaller</li><li>Mat karbon gövde, şampanya altın detaylar</li></ul></div>
<div><img class="foto" src="{H["arka"]}" style="height:62mm"><div class="alt">Arka: oval maske, ışık bandı, gömme plaka ve acil durdurma butonu</div></div>
</div>
<img class="foto" src="{H["refk"]}" style="height:50mm;margin-top:6mm;object-position:50% 60%"><div class="alt">Koyu stüdyo · v10 · karbon gövde, A direkleri ve sensör tacı</div>''', 5, "Tasarım"))

# 6 MÜHENDİSLİK
S.append(sayfa(f'''
<div class="ust">05 · Mühendislik</div><h2>Her karar<br>bir hesaba dayanır.</h2><div class="cizgi"></div>
<div class="grid2" style="gap:6mm">
 <div><img class="foto" src="{H["sase"]}" style="height:74mm;background:#fff"><div class="alt">Alüminyum uzay kafes şase</div></div>
 <div><img class="foto" src="{H["onkose"]}" style="height:74mm;background:#fff"><div class="alt">Çift salıncaklı ön köşe, CNC porya ve disk fren</div></div>
</div>
<table style="margin-top:7mm">
<tr><th>Doğrulama</th><th>Sonuç</th><th>Kaynak</th></tr>
<tr><td>Şase 1 g / 3 g çukur güvenlik katsayısı</td><td>3,93 / 1,31</td><td>Kiriş FEM, PyNite ile doğrulandı</td></tr>
<tr><td>Burulma rijitliği</td><td>706 N·m/° (hedef ≥600)</td><td>FEM</td></tr>
<tr><td>Takla koruması (Madde 26), kask boşluğu</td><td>700 N'da SF 1,70 · kask–boru 96 mm (kural ≥50)</td><td>FEM · geometri ölçümü</td></tr>
<tr><td>Göbek ve porya</td><td>SF ≥ 2,2</td><td>Katı FEA</td></tr>
<tr><td>Tekerlek açıklığı, tam dönüş + 25 mm yaylanma</td><td>en az 14,5 mm</td><td>Kinematik süpürme</td></tr>
<tr><td>Tam araç çakışma ve bağlantı kontrolü</td><td>539 parça, boşta parça yok</td><td>Mesh + B-rep tarama</td></tr>
<tr><td>Şartname geometri kontrolleri</td><td>12 kontrol; 11'i geçiyor, 1'i (bagaj yerleşimi) karar aşamasında</td><td>Otomatik kontrol betikleri</td></tr>
</table>
<p style="margin-top:6mm">Dürüstlük ilkemiz: raporlarımızda ölçüm, hesap ve varsayımı ayrı etiketlerle yazarız. Henüz doğrulanmamış bir değer, doğrulanmış gibi sunulmaz.</p>
''', 6, "Mühendislik"))

# 7 ELEKTRONİK + OTONOM
S.append(sayfa(f'''
<div class="ust">06 · Elektronik ve otonom</div><h2>Kendi kartımız,<br>kendi yazılımımız.</h2><div class="cizgi"></div>
<div class="grid2" style="gap:8mm">
<div><h3>SEM-G4 motor sürücü</h3><p>Shell Eco-marathon kurallarına uygun motor sürücü kartını takım olarak sıfırdan tasarladık. Hazır sürücü yerine kendi kartımız: verim, teşhis ve kontrol bizde.</p>
<h3 style="margin-top:4mm">Güvenlik zinciri</h3><p>İç ve dış acil durdurma, normalde açık kontaktör ve sürücünün iki elle tuttuğu emniyet düzenekleri doğrudan donanımla çalışır; araya yazılım girmez.</p></div>
<div><img class="foto" src="{H["elektronik"]}" style="height:62mm;background:#fff"><div class="alt">Akü, BMS, sürücü kartı ve güç dağıtımı yerleşimi</div></div>
</div>
<img class="foto" src="{H["mimari"]}" style="height:68mm;object-fit:contain;background:#fff;margin-top:6mm">
<div class="alt">Otonom yazılım mimarisi: ROS 2 · FAST-LIO2 haritalama · Lanelet2 yol haritası · planlama ve kontrol</div>
<div class="grid3" style="margin-top:5mm">
 <div class="kart"><h3>Dijital ikiz</h3><div class="etiket">Yarışma pisti Gazebo'da 1:1; araç ve tüm sensörler simülasyonda</div></div>
 <div class="kart"><h3>Haritalama</h3><div class="etiket">LiDAR nokta bulutu haritası ve otomatik şerit haritası hazır</div></div>
 <div class="kart"><h3>Sıradaki</h3><div class="etiket">Konumlama, rota takibi, engel algılama, durma görevleri</div></div>
</div>''', 7, "Elektronik ve otonom"))

# 8 NASIL ÇALIŞIYORUZ
S.append(sayfa(f'''
<div class="ust">07 · Süreç</div><h2>Bir sezon planı,<br>yedi kalite kapısı.</h2><div class="cizgi"></div>
<p style="max-width:160mm">Projeyi tarihleri ve ölçütleri belli kapılarla yönetiyoruz. Bir kapıdan geçmek için kanıt gerekir: test tutanağı, ölçüm ya da kayıt. Dokuz riski sahibi ve tetik ölçütüyle izliyoruz.</p>
<img class="foto" src="{H["gantt"]}" style="height:92mm;object-fit:contain;background:#fff;margin-top:4mm">
<div class="alt">Sezon takvimi, Aralık 2026 – Haziran 2027 [plan]</div>
<table style="margin-top:6mm">
<tr><th style="width:18%">Kapı</th><th>Ölçüt</th></tr>
<tr><td>G3 Yürür şase</td><td>Şase fiziksel testleri; süspansiyon, fren ve direksiyon çalışır · 28 Şubat</td></tr>
<tr><td>G6 Otonom tam tur</td><td>Üç ardışık müdahalesiz tur, 20/20 doğru durma, acil durdurma testi · 30 Nisan</td></tr>
<tr><td>Video</td><td>Robotaksi test videosu, şablon tarihinden üç hafta önce</td></tr>
</table>''', 8, "Süreç"))

# 9 NEDEN DESTEK
S.append(sayfa(f'''
<div class="ust">08 · Neden Vaccino</div><h2>Desteğiniz<br>neye dönüşür?</h2><div class="cizgi"></div>
<div class="grid2" style="gap:7mm">
 <div class="kart"><h3>Görünürlük</h3><p>Logonuz uluslararası bir yarışmada ve milyonu aşkın ziyaretçili bir festivalde, Türkiye'de tasarlanmış bir GT aracın üzerinde. Web sitemizde, raporlarımızda, sosyal medyada ve takım kıyafetlerinde.</p></div>
 <div class="kart"><h3>Yetenek</h3><p>CAD, FEM, gömülü sistem ve otonom yazılımla gerçek bir araç geliştiren öğrencilerle erken tanışma; staj ve proje iş birlikleri.</p></div>
 <div class="kart"><h3>Ürününüz sahada</h3><p>Ayni destek verdiğiniz malzeme, parça ya da yazılım; şartnamesi sıkı bir yarışma aracında, ölçülen koşullarda çalışır. Sonuçlarını raporlarımızda paylaşırız.</p></div>
 <div class="kart"><h3>Eğitim ve toplum</h3><p>Mesleki ve teknik eğitimde ulaşılabilecek mühendislik seviyesinin somut bir örneği. Okullarda ve etkinliklerde birlikte anlatabileceğimiz bir hikâye.</p></div>
</div>
<div class="kart" style="margin-top:7mm;background:#0c0d0f;border:0;color:#ecebe6;display:flex;gap:8mm;align-items:center">
 <div class="sayi" style="color:var(--gold2);white-space:nowrap;flex:none">1,03 M</div><div style="font-size:10pt;line-height:1.5;color:#c9c7c0">TEKNOFEST İstanbul 2025 ziyaretçisi. Shell Eco-marathon Avrupa ve Afrika etabında 25'i aşkın ülkeden 120'yi aşkın takım.</div>
</div>
<img class="foto" src="{H["refk"]}" style="height:82mm;margin-top:7mm;object-position:50% 58%">''', 9, "Neden Vaccino"))

# 10 LOGO YERLEŞİMİ
alanlar = [("Ana sponsor · kapı paneli", 41.9, 50.7, 26.7, 15.9), ("Ön çamurluk", 28.6, 52.1, 11.4, 16.5), ("Arka kalça", 71.0, 42.1, 17.6, 9.9),
           ("Sensör tacı", 53.4, 11.9, 9.5, 7.6), ("Marşpiyel şeridi", 31.5, 70.8, 38.1, 4.4)]
kutular = "".join(f'<div style="position:absolute;left:{x}%;top:{y}%;width:{w}%;height:{h}%;border:.5mm dashed var(--amber);background:rgba(217,119,6,.12);border-radius:1.5mm"><span style="position:absolute;top:-5mm;left:0;font:600 6.5pt \'JetBrains Mono\';color:#7c2d12;background:#fef3c7;padding:.4mm 1.4mm;border-radius:1mm;white-space:nowrap;letter-spacing:.04em">{a}</span></div>' for a, x, y, w, h in alanlar)
S.append(sayfa(f'''
<div class="ust">09 · Görünürlük</div><h2>Logonuz nerede<br>görünür?</h2><div class="cizgi"></div>
<div style="position:relative"><img class="foto" src="{H["yank"]}" style="width:100%;height:auto">{kutular}</div>
<div class="alt">Üstten görünüşte kaput da ana sponsor alanıdır. Yerleşim önerisidir; kesin alanlar paketlere göre belirlenir ve kabuğun karbon kaplaması üzerine folyo / baskı olarak uygulanır.</div>
<div class="grid3" style="margin-top:8mm">
 <div><h3>Araç dışında</h3><ul class="liste"><li>Takım kıyafetleri ve pilot tulumu</li><li>Pit alanı ve stant</li></ul></div>
 <div><h3>Dijitalde</h3><ul class="liste"><li>Web sitesi sponsor sayfası</li><li>Sosyal medya duyuruları</li><li>Yarış günü içerikleri</li></ul></div>
 <div><h3>Belgelerde</h3><ul class="liste"><li>Teknik raporlar ve sunumlar</li><li>Yarışma raporlarında teşekkür</li><li>Sezon sonu etki raporu</li></ul></div>
</div>
<div class="grid2" style="margin-top:6mm;gap:6mm"><img class="foto" src="{H["on"]}" style="height:58mm"><img class="foto" src="{H["arka"]}" style="height:58mm"></div>
<div class="alt">Ön ve arka: ızgara üstü, ışık bandı altı maske ve arka tampon ek görünürlük alanlarıdır.</div>''', 10, "Görünürlük"))

# 11 PAKETLER
paket = [("Ana Sponsor", b("paket_ana"), "Araç adında ya da kaput ana alanında logo · tüm kanallarda birinci sıra · sezon sonu sunumu · ürün/etkinlik iş birliği"),
         ("Platin", b("paket_platin"), "Kapı panelinde büyük logo · kıyafet göğüs logosu · web ve raporlarda öncelikli yer"),
         ("Altın", b("paket_altin"), "Arka çamurlukta logo · kıyafet kol logosu · web ve sosyal medya"),
         ("Gümüş", b("paket_gumus"), "Marşpiyel şeridinde logo · web sitesi ve rapor teşekkür"),
         ("Teknoloji ortağı (ayni)", "Ürün / hizmet", "Malzeme, parça, üretim, yazılım ya da test desteği · ürününüz araçta, sonuçları raporda · değerine göre denk paket")]
satir = "".join(f'<tr><td style="width:24%"><b>{a}</b></td><td style="width:18%">{t}</td><td>{d}</td></tr>' for a, t, d in paket)
S.append(sayfa(f'''
<div class="ust">10 · İş birliği paketleri</div><h2>Birlikte<br>nasıl çalışabiliriz?</h2><div class="cizgi"></div>
<table><tr><th>Paket</th><th>Katkı</th><th>Karşılığında</th></tr>{satir}</table>
<p style="margin-top:6mm">Paketler başlangıç önerisidir; ihtiyaçlarınıza göre birlikte şekillendiririz. Ayni destekler (malzeme, üretim, hizmet) nakdi destekle eşdeğer kabul edilir.</p>
<div class="kart" style="margin-top:4mm"><h3>Sezon bütçe hedefi: {b("toplam_butce")}</h3><div class="etiket">Bütçe kalem bazında izlenir ve sponsorlarımıza sezon sonunda harcama özeti sunulur.</div></div>
<h3 style="margin-top:9mm">Birlikte nasıl ilerleriz?</h3>
<div class="grid4" style="grid-template-columns:repeat(5,1fr);gap:3mm;margin-top:3mm">
<div class="kart" style="padding:4mm"><div class="sayi" style="font-size:18pt;color:var(--gold)">1</div><div style="font:600 9pt Inter;margin-top:2mm">Tanışma</div><div class="etiket">Kısa bir görüşme; aracı ve planı canlı gösteririz</div></div><div class="kart" style="padding:4mm"><div class="sayi" style="font-size:18pt;color:var(--gold)">2</div><div style="font:600 9pt Inter;margin-top:2mm">Eşleştirme</div><div class="etiket">İhtiyacınıza uyan paket ve görünürlük alanı</div></div><div class="kart" style="padding:4mm"><div class="sayi" style="font-size:18pt;color:var(--gold)">3</div><div style="font:600 9pt Inter;margin-top:2mm">Protokol</div><div class="etiket">Katkı, teslim ve görünürlük yazılı olarak</div></div><div class="kart" style="padding:4mm"><div class="sayi" style="font-size:18pt;color:var(--gold)">4</div><div style="font:600 9pt Inter;margin-top:2mm">Sezon boyunca</div><div class="etiket">Aylık ilerleme notu, üretim ve test görüntüleri</div></div><div class="kart" style="padding:4mm"><div class="sayi" style="font-size:18pt;color:var(--gold)">5</div><div style="font:600 9pt Inter;margin-top:2mm">Sezon sonu</div><div class="etiket">Etki raporu: sonuçlar, görünürlük, harcama özeti</div></div>
</div>
''', 11, "Paketler"))

# 12 İHTİYAÇLAR
ih = [("Şase üretimi", "Alüminyum boru, kesim, TIG kaynak, braketler", "Ayni / nakdi"),
      ("Karbon kabuk", "Kalıp, karbon kumaş, reçine, köpük çekirdek, camlar, lambalar", "Ayni / nakdi"),
      ("Süspansiyon ve direksiyon", "Coilover ×4, rotiller, kremayer", "Ayni / nakdi"),
      ("Tekerlek, göbek, fren", "Michelin lastikler, CNC porya ve jant merkezi, hidrolik fren seti", "Ayni / nakdi"),
      ("Enerji ve elektronik", "LiFePO₄ hücreler, BMS, kontaktör, kablo, DC-DC; SEM-G4 kartları", "Ayni / nakdi"),
      ("Otonom donanım", "NVIDIA Jetson AGX Orin, Hesai JT128 LiDAR, ZED 2i, GPS-RTK", "Ayni / nakdi"),
      ("Yarış ve lojistik", "Kayıt, araç taşıma, ulaşım ve konaklama", "Nakdi"),
      ("Yazılım ve araçlar", "CAD/simülasyon lisansları, yapay zekâ araçları, bulut", "Ayni")]
satir = "".join(f'<tr><td style="width:26%"><b>{a}</b></td><td>{k}</td><td style="width:16%"><span class="etk">{t}</span></td></tr>' for a, k, t in ih)
S.append(sayfa(f'''
<div class="ust">11 · İhtiyaçlar</div><h2>Hangi alanda<br>destek arıyoruz?</h2><div class="cizgi"></div>
<table><tr><th>Alan</th><th>Kapsam</th><th>Destek türü</th></tr>{satir}</table>
<div class="grid2" style="margin-top:7mm;gap:6mm">
 <img class="foto" src="{H["gobek"]}" style="height:58mm;background:#fff">
 <img class="foto" src="{H["arkatahrik"]}" style="height:58mm;background:#fff">
</div><div class="alt">Örnekler: CNC tekerlek göbeği ve arka tahrik grubu. Dijital modeller ve üretim çizimleri hazırdır.</div>
<div class="kart" style="margin-top:8mm;background:#0c0d0f;border:0;color:#ecebe6">
 <div class="ust" style="color:var(--gold2);margin-bottom:2mm">Neden şimdi?</div>
 <div style="font-size:10.5pt;line-height:1.55;color:#d6d4cd">Planımızda üretim 4 Ocak 2027'de başlıyor (G2) ve araç 28 Şubat'ta kendi tekerlekleri üzerinde olmalı (G3). Jetson, LiDAR, coilover ve lastikler gibi uzun teslimli kalemler üretim başlamadan sipariş edilmeli. Aralık ve Ocak'ta verilecek destek, sezonun takvimini doğrudan belirler.</div>
</div>
''', 12, "İhtiyaçlar"))

# 13 İLETİŞİM
S.append(f'''<section class="sayfa koyu" style="padding:0">
<img src="{H["ust34k"]}" style="position:absolute;inset:0;width:100%;height:62%;object-fit:cover">
<div style="position:absolute;left:0;right:0;top:48%;height:14%;background:linear-gradient(180deg,rgba(12,13,15,0),#0c0d0f)"></div>
<div style="position:absolute;left:18mm;right:18mm;top:64%">
 <div class="ust" style="color:var(--gold2)">12 · İletişim</div>
 <div class="disp" style="font-size:32pt;font-weight:700;color:#fff;line-height:1.05">Bu aracı<br>birlikte yarıştıralım.</div>
 <div style="display:flex;justify-content:space-between;align-items:flex-end;margin-top:9mm">
  <div style="font-size:10pt;line-height:1.9;color:#d6d4cd">
   <b style="color:#fff">Hasan Aras Aslan</b> · Takım Kaptanı<br>
   {b("eposta")} · {b("telefon")}<br>{b("instagram")} · {b("linkedin")}<br>
   <span style="color:var(--gold2)">{SITE.replace("https://", "")}</span></div>
  <div style="text-align:center"><img src="{H["qr"]}" style="width:30mm;height:30mm;border-radius:2mm"><div style="font:500 6.5pt 'JetBrains Mono';color:#8f8d86;margin-top:2mm;letter-spacing:.1em">WEB SİTESİ</div></div>
 </div>
 <div style="font-size:8pt;color:#66645e;margin-top:10mm">OİB VACCİNO · Otomotiv Endüstrisi İhracatçıları Birliği Mesleki ve Teknik Anadolu Lisesi</div>
</div></section>''')

html = f'<!DOCTYPE html><html lang="tr"><head><meta charset="utf-8"><title>Vaccino — Sponsorluk ve İş Birliği Dosyası 2026–2027</title><style>{CSS}</style></head><body>{"".join(S)}</body></html>'
(OUT / "Vaccino_Is_Dosyasi_2027.html").write_text(html, encoding="utf-8")
import subprocess
arg = ["node", str(ROOT / "araclar/html_pdf.js"), str(OUT / "Vaccino_Is_Dosyasi_2027.html"), str(OUT / "Vaccino_Is_Dosyasi_2027.pdf")]
if "--onizleme" in sys.argv: arg += [str(OUT), str(len(S))]
subprocess.run(arg, check=True)
print("PDF:", OUT / "Vaccino_Is_Dosyasi_2027.pdf", "sayfa:", len(S), "boş alan:", [k for k, v in B.items() if v.startswith("[")])
