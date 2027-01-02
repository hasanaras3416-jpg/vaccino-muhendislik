"""Vaccino sponsorluk ve iş birliği dosyası (A4 dikey, PDF). HTML üretir, Chromium (Playwright, node) ile basar.
Çıktı: pr/is_dosyasi/Vaccino_Is_Dosyasi_2027.pdf. Çalıştır: python3 araclar/is_dosyasi.py [--onizleme]
v2 (9 Ara 2026): kaptan geri bildirimi; tutarlar kaldırıldı (görüşmede, sözlü), sayfa 7 yalnız SEM-G4, iş birliği süreci kartları,
v3 (2 Ocak 2027): V13 verileri ve görselleri, Rev H2 porya, üretim durumu. Görseller araclar/is_dosyasi_ag.py + v13_alt_takim_render.py (27_*).
atölye fotoğrafları eski Canva dosyasından (pr/is_dosyasi/gorsel/), kabuksuz lansman görseli tasarim/gt3d/kabuksuz_lansman.py."""
import base64, io, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "pr/is_dosyasi"; OUT.mkdir(parents=True, exist_ok=True)

B = dict(eposta="vaccinooib@gmail.com", telefon="0 549 116 16 03", sehir="Bursa", uye="10", kurulus="2026")
SITE = "https://hasanaras3416-jpg.github.io/vaccino-showcase/"

def img(p, maxw=None):
    p = ROOT / p
    if not p.exists(): print("EKSİK GÖRSEL:", p); return ""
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
G = "pr/is_dosyasi/gorsel/"
H = dict(kapak=img(R10 + "koyu/gt_on_34.png", 2200), ust34k=img(R10 + "koyu/gt_ust_34.png", 2000), refk=img(R10 + "koyu/gt_ref_34.png", 2000),
         yank=img("pr/is_dosyasi/yan_kirpik.png", 2000), on34=img(R10 + "gt_on_34.png", 1800),
         arka=img(R10 + "gt_arka.png", 1400), on=img(R10 + "gt_on.png", 1400),
         sase=img("rapor/v13/idare/Vaccino_V13_sase_sade.png", 1400), onkose=img(G + "v13_on_kose.jpg", 1400),
         gobek=img(G + "v13_porya.jpg", 1300), arkatahrik=img(G + "v13_arka_tahrik.jpg", 1300),
         gantt=img(G + "takvim_ocak.png", 2000),
         eskiz=img("DEVIR/gorseller/eskiz_gt_eskiz_v3.png", 1200), v6b=img("DEVIR/gorseller/v6b_on_34.png", 1200),
         cad=img("rapor/v13/V13_3_saydam_yan.jpg", 1200), kabuksuz=img(G + "v13_kabuksuz_koyu.jpg", 2000),
         semg4=img(G + "semg4_on.png", 2000), odul=img(G + "odul.jpg", 900),
         shell=img(G + "shell-logo.png", 400), teknofest=img(G + "teknofest-logo.png", 400), qr=qr(SITE),
         **{"a_" + k: img(G + f"atolye_{k}.jpg", 700) for k in ("kaynak", "plazma", "arac_kaynak", "taslama")})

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
.no { position: absolute; bottom: 9mm; left: 17mm; right: 17mm; display: flex; justify-content: space-between; font: 500 7pt "JetBrains Mono", monospace; color: #9a978f; letter-spacing: .12em; z-index: 5 }
.koyu .no, .no.koyuno { color: #66645e }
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
ul.liste { list-style: none } ul.liste li { font-size: 9.8pt; line-height: 1.5; padding: 1.4mm 0 1.4mm 5mm; position: relative; color: #33363b }
ul.liste li:before { content: ""; position: absolute; left: 0; top: 3.2mm; width: 2mm; height: .6mm; background: var(--gold) }
.koyu ul.liste li { color: #c9c7c0 }
.adim { display: grid; grid-template-columns: 16mm 1fr; gap: 5mm; align-items: start; background: #fff; border: .3mm solid var(--line); border-left: 1.4mm solid var(--gold); border-radius: 2.5mm; padding: 4.5mm 5mm }
.adim .n { font: 700 24pt "Inter Display"; color: var(--gold); line-height: 1 }
.adim .t { font: 600 11.5pt "Inter Display"; margin-bottom: 1mm }
.adim .d { font-size: 9pt; line-height: 1.5; color: #44474d }
"""

def sayfa(icerik, no, baslik, koyu=False, stil="", koyu_no=False):
    return (f'<section class="sayfa{" koyu" if koyu else ""}" style="{stil}">{icerik}<div class="no{" koyuno" if koyu_no else ""}">'
            f'<span>VACCINO · OİB VACCİNO · 2026–2027</span><span>{baslik} · {no:02d}</span></div></section>')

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
 <div style="font:500 7.5pt 'JetBrains Mono';color:var(--gold2);letter-spacing:.15em;text-align:right">TASARIM V13 · OCAK 2027</div>
</div></section>''')

# 2 BİZ KİMİZ
kart2 = [("694", "parça", "Tam aracın dijital modeli: şase, süspansiyon, fren, elektronik ve karbon kabuk"),
         ("SEM-G4", "", "Kendi tasarımımız motor sürücü kartı: 48 V, 1 kW, üç faz"),
         ("≈181", "kg", "Sürücüsüz araç kütlesi, sandviç kabukla (hesap); alüminyum şase 34,6 kg, kural sınırı 225 kg"),
         ("4 × 2", "salıncak", "Dört köşede kendi tasarımımız çift salıncak ve CNC için hazırlanmış 7075 porya")]
kartlar2 = "".join(f'<div class="kart" style="padding:4.5mm"><div class="sayi" style="font-size:{21 if len(a) > 4 else 27}pt">{a}<small> {u}</small></div><div class="etiket">{t}</div></div>' for a, u, t in kart2)
S.append(sayfa(f'''
<div class="ust">01 · Biz kimiz</div><h2>Bir lise takımından<br>beklenmeyeni yaptık.</h2><div class="cizgi"></div>
<div class="grid2" style="gap:9mm">
<div>
<p style="font-size:11.5pt;color:var(--ink)">OİB VACCİNO, {b("sehir")}'da Otomotiv Endüstrisi İhracatçıları Birliği Mesleki ve Teknik Anadolu Lisesi'nde {b("kurulus")}'da kurulan {b("uye")} kişilik bir öğrenci takımıdır.</p>
<p>Vaccino'yu sıfırdan tasarlıyoruz: şaseyi, süspansiyonu, tekerlek göbeğini, motor sürücü kartını ve otonom sürüş sistemini kendimiz geliştiriyoruz. Her kararı bir hesaba, her hesabı şartnameye dayandırıyoruz.</p>
<div style="display:flex;gap:9mm;margin-top:6mm;padding-top:5mm;border-top:.3mm solid var(--line)">
 <div><div class="sayi" style="font-size:20pt">{b("uye")}</div><div class="etiket">takım üyesi</div></div>
 <div><div class="sayi" style="font-size:20pt">{b("kurulus")}</div><div class="etiket">kuruluş yılı</div></div>
 <div><div class="sayi" style="font-size:20pt">{b("sehir")}</div><div class="etiket">Nilüfer</div></div>
</div>
</div>
<div class="grid2" style="gap:4mm">{kartlar2}</div>
</div>
<div class="ust" style="margin-top:9mm;margin-bottom:3mm">Atölyeden</div>
<div class="grid4" style="gap:3mm">
 <img class="foto" src="{H["a_kaynak"]}" style="height:92mm"><img class="foto" src="{H["a_plazma"]}" style="height:92mm">
 <img class="foto" src="{H["a_arac_kaynak"]}" style="height:92mm"><img class="foto" src="{H["a_taslama"]}" style="height:92mm">
</div>
<div class="alt">Kaynak, plazma kesim, taşlama ve montaj: 2025–2026 sezonunda aracımızı kendi atölyemizde, kendi ellerimizle yeniden inşa ettik.</div>
''', 2, "Biz kimiz"))

# 3 YARIŞMALAR
def wrap(logo, etk, ad, cumle, buyuk, buyuk_e, siniflar, renk):
    rozet = "".join(f'<span style="font:600 7pt Inter;padding:1mm 2.4mm;border-radius:5mm;border:.3mm solid rgba(255,255,255,.28)">{x}</span>' for x in siniflar)
    return f'''<div style="border-radius:4mm;padding:6mm;color:#ecebe6;background:radial-gradient(130% 90% at 100% 0%,{renk} 0%,#141518 58%,#0c0d0f 100%)">
 <div style="display:flex;justify-content:space-between;align-items:flex-start">
  <div style="background:#fff;border-radius:2.5mm;padding:2mm;width:26mm;height:19mm;display:flex;align-items:center;justify-content:center"><img src="{logo}" style="max-width:100%;max-height:100%"></div>
  <span class="etk" style="background:rgba(255,255,255,.12);color:#ecebe6">{etk}</span></div>
 <div style="font:700 15pt 'Inter Display';margin-top:6mm;letter-spacing:-.01em;color:#fff">{ad}</div>
 <div style="font-size:8.8pt;line-height:1.5;color:#b9b7b0;margin-top:2mm;height:20mm">{cumle}</div>
 <div class="sayi" style="color:#fff;margin-top:3mm">{buyuk}</div><div class="etiket" style="color:#a9a7a0">{buyuk_e}</div>
 <div style="display:flex;flex-wrap:wrap;gap:1.5mm;margin-top:5mm">{rozet}</div>
</div>'''
S.append(sayfa(f'''
<div class="ust">02 · Sahne</div><h2>İki büyük sahne,<br>tek araç.</h2><div class="cizgi"></div>
<div class="grid2" style="gap:6mm">
{wrap(H["shell"], "ULUSLARARASI", "Shell Eco-marathon 2027", "Dünyanın en köklü öğrenci verimlilik yarışmalarından biri. Avrupa ve Afrika etabı 2026'da Polonya'daki Silesia Ring pistinde koşuldu.", "120+", "takım, 25'i aşkın ülkeden", ["Urban Concept", "Mileage", "Autonomous Driving Challenge"], "#6e5412")}
{wrap(H["teknofest"], "ULUSAL", "TEKNOFEST Robotaksi 2027", "Türkiye'nin en büyük teknoloji festivali. Şerit takibi, trafik ışığı, yaya, engel ve park görevleri; raporlu, çok aşamalı eleme.", "1,03 M", "ziyaretçi · TEKNOFEST İstanbul 2025", ["Özgün Araç", "Otonom sürüş", "Kendi aracımızla"], "#6e1a26")}
</div>
<div style="display:grid;grid-template-columns:60mm 1fr;gap:8mm;margin-top:9mm;align-items:start">
 <img class="foto" src="{H["odul"]}" style="height:92mm;object-position:50% 78%">
 <div><h3>Geçmişimiz</h3>
 <ul class="liste">
 <li>Okulumuz TEKNOFEST 2025'te Robotaksi Binek Otonom Araç Yarışması, Hazır Araç kategorisinde <b>En İyi Takım Ruhu Ödülü</b>'nü aldı.</li>
 <li>2026'da Özgün Araç kategorisinde Teknik Yeterlilik Formu ve Kritik Tasarım Raporu aşamalarını geçtik.</li>
 <li>Test videosu aşamasında elendik. Bu dersi 2027 planının merkezine koyduk: araç üzerinde uzun bir test dönemi ve videonun takvimden üç hafta önce çekilmesi.</li></ul></div>
</div>
<div class="alt" style="position:absolute;bottom:16mm;left:17mm;right:17mm">Kaynaklar: Shell Eco-marathon 2026 katılım bilgisi üniversite basın açıklamaları (ÇVUT Prag, BTU Cottbus, Lublin TÜ); TEKNOFEST 2025 ziyaretçi sayısı DHA ve T3 Vakfı.</div>
''', 3, "Sahne"))

# 4 ARAÇ
S.append(sayfa(f'''
<div class="ust">03 · Araç</div><h2>Vaccino V13</h2><div class="cizgi"></div>
<img class="foto" src="{H["yank"]}" style="height:88mm;object-fit:cover">
<div class="grid4" style="margin-top:7mm">
 <div><div class="sayi">3240<small> mm</small></div><div class="etiket">uzunluk · genişlik 1222 · yükseklik 1210</div></div>
 <div><div class="sayi">181<small> kg</small></div><div class="etiket">sürücüsüz, sandviç kabukla (hesap; kural ≤225)</div></div>
 <div><div class="sayi">48<small> V</small></div><div class="etiket">LiFePO₄ akü, 15s3p, ≈864 Wh</div></div>
 <div><div class="sayi">5,88<small> m</small></div><div class="etiket">dönüş yarıçapı (hesap; kural ≤6 m)</div></div>
</div>
<table style="margin-top:8mm">
<tr><th style="width:30%">Sistem</th><th>Çözüm</th></tr>
<tr><td>Şase</td><td>6061-T6 alüminyum: 30×50 ve 30×30 profil alt şase, Ø30 boru kafes; toplam 34,6 kg</td></tr>
<tr><td>Süspansiyon</td><td>Dört köşe çift salıncak, çelik kollar, özel ölçü coilover; iz 1080 mm, dingil 2000 mm</td></tr>
<tr><td>Tekerlek ve fren</td><td>Michelin 95/80 R16; 7075-T651 porya (Rev H2); dört diskli hidrolik fren, otonom ikinci ana silindir</td></tr>
<tr><td>Tahrik</td><td>48 V 1 kW motor + diferansiyel, takımın kendi motor sürücüsü SEM-G4</td></tr>
<tr><td>Otonom donanım</td><td>NVIDIA Jetson AGX Orin, 3B LiDAR, ZED 2i stereo kamera, GPS-RTK, 3 × STM32 / CAN</td></tr>
<tr><td>Gövde</td><td>Çok parçalı karbon fiber GT kabuk; Konya'da kalıp ve üretim</td></tr>
</table>''', 4, "Araç"))

# 5 TASARIM
S.append(sayfa(f'''
<div class="ust">04 · Tasarım</div><h2>Damla değil,<br>gerçek bir otomobil.</h2><div class="cizgi"></div>
<p style="max-width:150mm">Verimlilik yarışmalarındaki araçların çoğu damla formundadır. Biz farklı bir yol seçtik: uzun kaputlu, geride oturan kabinli, karakterli bir GT. Fikirler önce eskizde ve 3B stüdyo modelinde olgunlaştı, onaydan sonra tek seferde mühendislik modeline geçti.</p>
<div class="grid3" style="margin-top:5mm">
 <div><img class="foto" src="{H["eskiz"]}" style="height:46mm"><div class="alt">1 · Eskiz: oranlar ve karakter çizgileri</div></div>
 <div><img class="foto" src="{H["v6b"]}" style="height:46mm"><div class="alt">2 · 3B stüdyo modeli (Blender)</div></div>
 <div><img class="foto" src="{H["cad"]}" style="height:46mm;background:#e9e9e9"><div class="alt">3 · V13 mühendislik modeli (CAD), kabuk saydam</div></div>
</div>
<div style="position:absolute;left:0;right:0;bottom:0;height:150mm;background:#08090a">
 <img src="{H["kabuksuz"]}" style="position:absolute;left:0;right:0;bottom:0;width:100%;height:132mm;object-fit:cover;object-position:50% 70%">
 <div style="position:absolute;left:0;right:0;top:18mm;height:20mm;background:linear-gradient(180deg,#08090a,rgba(8,9,10,0))"></div>
 <div style="position:absolute;top:9mm;left:17mm;right:17mm;display:flex;justify-content:space-between;align-items:flex-end">
  <div><div class="ust" style="color:var(--gold2);margin-bottom:2mm">Kabuğun altında</div>
  <div class="disp" style="font:700 20pt 'Inter Display';color:#fff;line-height:1.1">Gerçek bir mühendislik ürünü.</div></div>
  <div style="font-size:8.4pt;color:#a9a7a0;max-width:78mm;line-height:1.5;text-align:right">Alüminyum şase, çift salıncak ve coilover, 7075 porya, disk frenler, yarış koltuğu ve 5 noktalı kemer. V13 dijital modeli, kabuk gizli.</div>
 </div>
</div>''', 5, "Tasarım", koyu_no=True))

# 6 MÜHENDİSLİK
S.append(sayfa(f'''
<div class="ust">05 · Mühendislik</div><h2>Her karar<br>bir hesaba dayanır.</h2><div class="cizgi"></div>
<div class="grid2" style="gap:5mm;grid-template-columns:1.5fr 1fr">
 <div><img class="foto" src="{H["sase"]}" style="height:66mm;background:#fff;object-position:30% 50%"><div class="alt">V13 şase: mavi profil alt şase, üstte boru kafes</div></div>
 <div><img class="foto" src="{H["onkose"]}" style="height:66mm;background:#fff;object-position:72% 50%"><div class="alt">Ön köşe: kırmızı salıncaklar, mavi porya (Rev H2), disk fren</div></div>
</div>
<table style="margin-top:7mm">
<tr><th>Doğrulama</th><th>Sonuç</th><th>Kaynak</th></tr>
<tr><td>Şase düğümleri, 3 g çukur + 0,8 g fren</td><td>en yüksek 104 MPa (kaynaklı bölge için aldığımız sınır 105)</td><td>Katı FEA</td></tr>
<tr><td>Burulma rijitliği</td><td>860 N·m/° (hedef ≥600)</td><td>Kiriş FEM</td></tr>
<tr><td>Takla koruması (Madde 26), 700 N</td><td>57 MPa, 2,3 mm esneme · kask boşluğu 97,7 mm (kural ≥50)</td><td>FEM · model ölçümü</td></tr>
<tr><td>Porya Rev H2: viraj, fren, kaldırım ve rot darbesi</td><td>güvenlik katsayısı ≥2,3</td><td>Katı FEA</td></tr>
<tr><td>Salıncaklar, 3 g çukur + 0,8 g fren</td><td>güvenlik katsayısı ≥2,0</td><td>Katı FEA</td></tr>
<tr><td>Hareket taraması: ±40 mm yaylanma × tam direksiyon</td><td>42 konum, şaseyle çakışma yok</td><td>Kinematik + model</td></tr>
<tr><td>Shell Madde 45 ölçü ve kütle sınırları</td><td>modelde hepsi karşılanıyor; kapı açıklığı (46d) üzerinde çalışıyoruz</td><td>Otomatik kontrol</td></tr>
</table>
<p style="margin-top:6mm">Bu sonuçlar bilgisayar hesabıdır; şase ve salıncak, üretimden sonra yük deneyleriyle sınanacak. Raporlarımızda ölçüm, hesap ve varsayımı ayrı etiketlerle yazarız. Henüz doğrulanmamış bir değer, doğrulanmış gibi sunulmaz.</p>
''', 6, "Mühendislik"))

# 7 SEM-G4
S.append(sayfa(f'''
<div class="ust">06 · Elektronik</div><h2>Kendi motor sürücümüz:<br>SEM-G4.</h2><div class="cizgi"></div>
<img class="foto" src="{H["semg4"]}" style="height:118mm;object-fit:contain;background:#0f2a1b">
<div class="alt">SEM-G4 rev 0.2 · kartın ön yüzü (KiCad) · 140 × 100 mm · üç faz güç katı, CAN, I²C, UART ve acil durdurma girişi</div>
<div class="grid4" style="margin-top:7mm">
 <div><div class="sayi">48<small> V</small></div><div class="etiket">1 kW, üç fazlı fırçasız motor sürücü</div></div>
 <div><div class="sayi">1023<small> W</small></div><div class="etiket">azami güç (simülasyon)</div></div>
 <div><div class="sayi">4,9<small> Wh/km</small></div><div class="etiket">20 km/s sabit hızda tüketim (simülasyon)</div></div>
 <div><div class="sayi">%59</div><div class="etiket">frenlemede geri kazanılan enerji (simülasyon)</div></div>
</div>
<div class="grid2" style="margin-top:8mm;gap:8mm">
<div><h3>Neden kendi kartımız?</h3><p>Yarışmanın asıl ölçütü enerji verimliliği. Kendi sürücümüzle verimi ölçebiliyor, her sürüşün enerji ve sıcaklık verisini kaydedebiliyor ve otonom sürüş bilgisayarını doğrudan bağlayabiliyoruz. Hazır bir sürücüde bu verilere ve ayarlara erişim sınırlıdır.</p></div>
<div><h3>Güvenlik ve durum</h3><p>Acil durdurma girişi motoru donanımla keser; kablo koparsa da keser. Aşırı akım, sıcaklık, gerilim ve haberleşme kopması korumaları var. Şema, kart çizimi ve yazılım tamam; 16 sanal sürüş senaryosu geçti. Sıradaki adım prototip üretimi ve masa testi.</p></div>
</div>''', 7, "Elektronik"))

# 8 SÜREÇ
S.append(sayfa(f'''
<div class="ust">07 · Süreç</div><h2>Tasarımdan<br>üretime geçiyoruz.</h2><div class="cizgi"></div>
<p style="max-width:160mm">Projeyi tarihi ve ölçütü belli yedi kalite kapısıyla yönetiyoruz. Bir kapıdan geçmek için kanıt gerekir: test tutanağı, ölçüm ya da kayıt.</p>
<img class="foto" src="{H["gantt"]}" style="height:84mm;object-fit:contain;background:#fff;margin-top:2mm">
<div class="alt">Sezon takvimi, Aralık 2026 – Haziran 2027 (plan). Kapılar: yürür şase 28 Şubat, otonom tam tur 30 Nisan.</div>
<table style="margin-top:5mm">
<tr><th style="width:23%">Alt sistem</th><th style="width:41%">Bugün · Ocak 2027</th><th>Sıradaki adım</th></tr>
<tr><td>Şase</td><td>Kesim paketi hazır: 67 profil, 142 plaka</td><td>Profil alımı ve kesim; okulda lazerle plaka kesimi, TIG kaynak</td></tr>
<tr><td>Porya ve göbek</td><td>Porya Rev H2 üretim için onaylandı</td><td>Önce bir ön porya CNC'de; montaj denemesi</td></tr>
<tr><td>Salıncaklar</td><td>Üretim çizimleri onaylı</td><td>İlk kolun kaynağı ve yük deneyi</td></tr>
<tr><td>Coilover, fren, direksiyon</td><td>Coilover ve direksiyon için teklif, fren için ölçü istendi</td><td>Örnek parça, ölçüm ve sipariş</td></tr>
<tr><td>Motor sürücü SEM-G4</td><td>Şema, kart ve yazılım tamam</td><td>Prototip kart ve masa testi</td></tr>
<tr><td>Karbon kabuk</td><td>Tasarım tamam</td><td>Kalıp ve üretim (Konya)</td></tr>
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
<div class="alt">Üstten görünüşte kaput da ana sponsor alanıdır. Yerleşim önerisidir; kesin alanlar görüşmede birlikte belirlenir ve kabuğun karbon kaplaması üzerine folyo / baskı olarak uygulanır.</div>
<div class="grid3" style="margin-top:8mm">
 <div><h3>Araç dışında</h3><ul class="liste"><li>Takım kıyafetleri ve pilot tulumu</li><li>Pit alanı ve stant</li></ul></div>
 <div><h3>Dijitalde</h3><ul class="liste"><li>Web sitesi sponsor sayfası</li><li>Sosyal medya duyuruları</li><li>Yarış günü içerikleri</li></ul></div>
 <div><h3>Belgelerde</h3><ul class="liste"><li>Teknik raporlar ve sunumlar</li><li>Yarışma raporlarında teşekkür</li><li>Sezon sonu etki raporu</li></ul></div>
</div>
<div class="grid2" style="margin-top:6mm;gap:6mm"><img class="foto" src="{H["on"]}" style="height:58mm"><img class="foto" src="{H["arka"]}" style="height:58mm"></div>
<div class="alt">Ön ve arka: ızgara üstü, ışık bandı altı maske ve arka tampon ek görünürlük alanlarıdır.</div>''', 10, "Görünürlük"))

# 11 İŞ BİRLİĞİ SÜRECİ
adimlar = [("Tanışma", "Kısa bir görüşme. Aracı, dijital modeli ve sezon planını canlı gösteririz; sizin önceliklerinizi dinleriz."),
           ("Birlikte şekillendirme", "Katkının biçimini birlikte belirleriz: malzeme, parça, üretim, hizmet, yazılım ya da nakdi destek. Logonuzun yeri ve görünürlük kanalları bu adımda netleşir."),
           ("Yazılı mutabakat", "Katkı, teslim zamanı ve karşılığında sunduklarımız kısa bir protokolle yazıya geçer. Sürpriz yok."),
           ("Üretim ve test", "Her ay kısa bir ilerleme notu göndeririz: üretimden ve testlerden fotoğraf, video ve ölçüm. Desteğinizin nereye gittiğini görürsünüz."),
           ("Yarış günü", "Logonuz pistte, aracın üzerinde. Yarış gününü sosyal medyada canlı paylaşır, sizi etiketleriz; dilerseniz sizi pitte ağırlarız."),
           ("Sezon sonu", "Etki raporu: sonuçlar, görünürlük ve katkınızın karşılığı. Aracı şirketinize getirip ekibinizle tanıştırabiliriz.")]
adim_html = "".join(f'<div class="adim"><div class="n">{i:02d}</div><div><div class="t">{a}</div><div class="d">{d}</div></div></div>' for i, (a, d) in enumerate(adimlar, 1))
S.append(sayfa(f'''
<div class="ust">10 · İş birliği</div><h2>Birlikte<br>nasıl ilerleriz?</h2><div class="cizgi"></div>
<p style="max-width:158mm">Hazır paketlerle değil, sizi tanıyarak başlıyoruz. Her şirketin önceliği farklı; iş birliğinin biçimini ilk görüşmede birlikte kuruyoruz.</p>
<div style="display:grid;gap:5mm;margin-top:6mm">{adim_html}</div>
''', 11, "İş birliği"))

# 12 İHTİYAÇLAR
ih = [("01", "Şase üretimi", "6061-T6 profil ve levha, TIG kaynak, kaynak mastarı"),
      ("02", "Karbon kabuk", "Kalıp, karbon kumaş, reçine, camlar ve lambalar"),
      ("03", "Süspansiyon ve direksiyon", "4 özel ölçü coilover, kremayer, E355 çelik boru, rotiller"),
      ("04", "Tekerlek, göbek ve fren", "7075-T651 levha, CNC işleme, kaliper ve disk, 16 inç jant ve lastik"),
      ("05", "Enerji ve elektronik", "LiFePO₄ hücreler, BMS, kablo; SEM-G4 kart üretimi"),
      ("06", "Otonom donanım", "Jetson AGX Orin, LiDAR, stereo kamera, GPS-RTK"),
      ("07", "Yarış ve lojistik", "Araç taşıma, ulaşım ve konaklama"),
      ("08", "Yazılım ve araçlar", "CAD ve simülasyon lisansları, bulut")]
ih_html = "".join(f'<div style="background:#fff;border:.3mm solid var(--line);border-radius:2.5mm;padding:4mm 4.5mm;display:flex;gap:4mm;align-items:flex-start"><div style="font:700 10pt \'JetBrains Mono\';color:var(--gold);padding-top:.6mm">{n}</div><div><div style="font:600 10.5pt \'Inter Display\'">{a}</div><div class="etiket" style="font-size:8.3pt">{k}</div></div></div>' for n, a, k in ih)
S.append(sayfa(f'''
<div class="ust">11 · İhtiyaçlar</div><h2>Hangi alanlarda<br>yol arkadaşı arıyoruz?</h2><div class="cizgi"></div>
<div class="grid2" style="gap:3.5mm">{ih_html}</div>
<div class="grid2" style="margin-top:6mm;gap:6mm">
 <img class="foto" src="{H["gobek"]}" style="height:52mm;background:#fff">
 <img class="foto" src="{H["arkatahrik"]}" style="height:52mm;background:#fff">
</div><div class="alt">Porya Rev H2 ve arka tahrik grubu, V13 dijital modeli. Kaliper temsilidir.</div>
<div style="position:absolute;left:0;right:0;bottom:0;height:62mm;background:#0c0d0f;padding:13mm 17mm 0">
 <div style="width:22mm;height:1.2mm;background:var(--gold2);margin-bottom:6mm"></div>
 <div class="disp" style="font:800 25pt 'Inter Display';letter-spacing:-.015em;line-height:1.08;color:#fff;text-transform:uppercase">Sizinle birlikte,<br><span style="color:var(--gold2)">beklenenin ötesine</span> geçeceğiz.</div>
</div>
''', 12, "İhtiyaçlar", koyu_no=True))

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
   {b("eposta")}<br>{b("telefon")}<br>
   <span style="color:var(--gold2)">{SITE.replace("https://", "")}</span></div>
  <div style="text-align:center"><img src="{H["qr"]}" style="width:30mm;height:30mm;border-radius:2mm"><div style="font:500 6.5pt 'JetBrains Mono';color:#8f8d86;margin-top:2mm;letter-spacing:.1em">WEB SİTESİ</div></div>
 </div>
 <div style="font-size:8pt;color:#66645e;margin-top:10mm">OİB VACCİNO · Otomotiv Endüstrisi İhracatçıları Birliği Mesleki ve Teknik Anadolu Lisesi · Nilüfer / {b("sehir")} · {b("kurulus")}</div>
</div></section>''')

html = f'<!DOCTYPE html><html lang="tr"><head><meta charset="utf-8"><title>Vaccino — Sponsorluk ve İş Birliği Dosyası 2026–2027</title><style>{CSS}</style></head><body>{"".join(S)}</body></html>'
(OUT / "Vaccino_Is_Dosyasi_2027.html").write_text(html, encoding="utf-8")
import subprocess
arg = ["node", str(ROOT / "araclar/html_pdf.js"), str(OUT / "Vaccino_Is_Dosyasi_2027.html"), str(OUT / "Vaccino_Is_Dosyasi_2027.pdf")]
if "--onizleme" in sys.argv: arg += [str(OUT), str(len(S))]
subprocess.run(arg, check=True)
print("PDF:", OUT / "Vaccino_Is_Dosyasi_2027.pdf", "sayfa:", len(S))
