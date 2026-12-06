"""vaccino-showcase/platform/data/project.json → Vaccino v3.1 gerçek mühendislik verisiyle güncelleme.
Kaynak: bu depodaki hesap çıktıları (out/*.json) ve export/site/site_parcalar.json (GLB grup merkezleri, site çerçevesi).
Kural: yalnız hesaplanmış/tasarlanmış değerler; fiziksel test yapılmadıysa açıkça "hesap" / "simülasyon" denir.
Çalıştır: python3 araclar/site_veri_guncelle.py ../vaccino-showcase/platform/data/project.json"""
import json, sys
from pathlib import Path
R = Path(__file__).resolve().parent.parent
yol = Path(sys.argv[1]); d = json.loads(yol.read_text())
SP = json.loads((R / "export/site/site_parcalar.json").read_text())
KK = json.loads((R / "out/konfig_karsilastirma.json").read_text())["B paketi"]
FH = json.loads((R / "out/elektrik_fren_hesap.json").read_text()) if (R / "out/elektrik_fren_hesap.json").exists() else {}
def mrk(g, dy=0.0, dz=0.0):
    c = SP[g]["merkez"]; return [round(c[0], 3), round(c[1] + dy, 3), round(c[2] + dz, 3)]
def kose(g): return [round(v, 3) for v in SP[g]["merkez"]]

# ölçüler (site çerçevesi, m → mm)
GV = [g for g in SP if not g.startswith("wheel_") and g not in ("camera", "pc", "power")]       # gövde grupları (temsili kutular hariç)
mn = [min(SP[g]["min"][i] for g in GV) for i in range(3)]; mx = [max(SP[g]["max"][i] for g in GV) for i in range(3)]
R_T, W_T = 0.279, 0.069                                                                        # lastik yarıçapı, yarı genişliği (m)
mn = [min(mn[0], -1.0 - R_T), 0.0, min(mn[2], -0.505 - W_T)]; mx = [max(mx[0], 1.0 + R_T), mx[1], max(mx[2], 0.505 + W_T)]
d["revision"] = "R02"; d["date"] = "2026-12-03"; d["source"] = "Vaccino v3.1 CAD (takım mekanik/elektronik depoları)"
d["parameters"]["chassis"] = dict(lengthMm=round((mx[0] - mn[0]) * 1000), widthMm=round((mx[2] - mn[2]) * 1000), heightMm=round((mx[1] - mn[1]) * 1000))
d["parameters"]["battery"].update(nominalV=48, capacityAh=18, series=15, parallel=3, cellFullV=3.65)

P = {p["id"]: p for p in d["parts"]}
def yaz(i, **k): P[i].update(k)

yaz("frame", label="Şase", status="V3.1 · KAYNAKLI AL BORU KAFES", point=mrk("frame", .25, .30),
    simple="Aracın bütün parçalarını taşıyan, 105 borudan kaynaklı alüminyum kafes.",
    desc="Ø30×2 mm EN AW-6061-T6 borulardan TIG kaynaklı uzay kafes. Ön ve ana halka, çatı X takviyesi, kemer borusu ve dört köşe süspansiyon kulakları şaseyle birlikte tasarlandı.",
    facts=[f"Dingil açıklığı 2000 mm, iz ön/arka 1010 mm, 16\" teker. Şase boruları yaklaşık {KK['kutle_kg']:.1f} kg (54,7 m boru, 105 parça).",
           f"Kiriş modeli FEM (hesap): burulma rijitliği {KK['burulma_Nm_derece']} N·m/°, 3g çukur yükünde en düşük güvenlik katsayısı {KK['SF_3g']} (kaynak bölgesi akması 103 MPa ile).",
           f"Madde 26d 700 N devrilme yüklerinde en düşük güvenlik katsayısı {KK['SF_700N_min']} (çatı yan rayı ortası); çekme kancası yükünde {KK['cekme_SF']}.",
           "Değerler bilgisayar hesabıdır; kaynaklı şasede fiziksel test henüz yapılmadı."])
yaz("suspension", label="Süspansiyon", status="DÖRT KÖŞE ÇİFT SALINCAK", point=kose("wheel_fl")[:1] + [0.40, 0.36],
    simple="Dört tekerleğin her biri iki salıncak ve bir yaylı amortisörle şaseye bağlanır.",
    desc="Ön ve arkada eşit olmayan boylu çift salıncak, DNM coilover (190×51 mm), ön rot ve arka toe kolu. Salıncaklar E355 dikişsiz çelik borudan, şase kulakları 6061 levhadan.",
    facts=["Ön: kaster 4°, KPI 7,15°, scrub 6,2 mm. Yay oranları ön 250 / arka 350 lb/in.",
           "±25 mm teker hareketinde kamber değişimi −0,87…+0,75°, bump steer en fazla 0,0006° (kinematik hesap).",
           "Direksiyon tam kilitte en küçük boşluk 32,9 mm (çarpışma taraması). Fiziksel hareket testi bekliyor."])
yaz("motor", label="Diferansiyelli motor", status="48 V · 1000 W · TEK GÖVDE", point=mrk("motor", .05),
    simple="Motor, redüksiyon ve diferansiyel tek gövdede; iki arka tekerleği birlikte çevirir.",
    desc="48 V, 1000 W fırçasız diferansiyelli motor. Dişli kutusu ve diferansiyel motor gövdesiyle birleşik; iki asma plakayla şaseye bağlanır.",
    facts=["Motor ölçüleri satıcı çiziminden (a/b/c/e/f) alındı; iç dişli ayrıntısı temsilidir.",
           "Boşta 1,5 A, frenli yükte en fazla 20 A ölçüldü (hazır sürücüyle, takım ölçümü).",
           "Önceki kayış-kasnak ve ayırıcı konsepti bu seçimle kaldırıldı."])
yaz("diff", label="Yarım akslar", status="İKİ MAFSALLI · BOY TELAFİLİ", point=mrk("diff", .02),
    simple="Diferansiyelden çıkan iki aks, mafsallarla arka tekerleklere uzanır.",
    desc="Her yanda iç ve dış mafsallı ara mil, kayar kovanla boy telafisi, körükler ve Ø28 kamalı göbek bağlantısı.",
    facts=["Süspansiyon hareketinde mafsal açıları ve aks boyu animasyonla kontrol edildi (en büyük sapma 0,29 mm).",
           "Mil, kovan ve göbek parçaları için üretim çizimleri hazır."])
yaz("battery", label="Batarya", status="15S3P LFP · 864 Wh", point=mrk("battery", .06),
    simple="45 LFP hücreden oluşan, saydam kutulu ve çelik tepsili 48 V paket.",
    desc="15 seri × 3 paralel, 32700 LiFePO₄ hücre (3,2 V, 6 Ah): 48 V nominal, 54,75 V tam dolu, 18 Ah, 864 Wh. BMS paketin içinde, ana sigorta artı kutbuna 300 mm'den yakın.",
    facts=["Kural 57: ≤60 V, ≤1000 Wh, tek pakette tek (+) ve (−), BMS içerde, saydam kutu ve çelik tepsi.",
           "Paket yaklaşık 9,8 kg (tepsi dahil). Hücre datasheet'i tedarikçiden teyit edilecek."])
yaz("drive", label="Motor sürücüsü SEM-G4", status="TAKIM TASARIMI · ÜRETİME HAZIR", point=mrk("drive", .04),
    simple="Takımın kendi tasarladığı 48 V / 1 kW üç fazlı motor sürücü kartı.",
    desc="STM32G474 ile hall destekli FOC, 20 kHz PWM, 6× 100 V MOSFET, donanım acil durdurma zinciri. Araç kartıyla UART (COBS + CRC16) ve CAN.",
    facts=["Simülasyonda 16 sürüş senaryosu ve 41 kontrol geçti; pulse-and-glide 2 km'de 7,15 Wh/km (170 kg varsayımıyla).",
           "140 × 100 mm, 4 katman kart; bölme sacının arkasında 150 × 110 × 40 mm kutuda.",
           "Kart henüz fiziksel olarak üretilmedi; bütün testler simülasyon."])
yaz("steering", label="Direksiyon", status="KREMAYER · OTONOM STEP MOTOR", point=mrk("steering", .05),
    simple="Sürücü simidi kremayeri çevirir; otonom modda bir step motor aynı hattı sürer.",
    desc="Tek kardan mafsallı kolon, çabuk sökme göbeği, kolon yatağı ve iki kelepçeli kremayer ayağı. Otonom modda step motor bir kavrama üzerinden kolonu döndürür.",
    facts=["Ackermann geometrisi ve kremayer hareketi kinematik olarak kontrol edildi.",
           "Elektrikli direksiyon arızada güvenli tarafa geçmeli (Madde 32d); kavrama ayrımı bu nedenle."])
yaz("brake", label="Fren", status="4 DİSK · İKİ DEVRE · MOTORLU İKİNCİ MERKEZ", point=mrk("brake", .05),
    simple="Pedal ve otonom fren motoru, mekik valflerle birleşen iki hidrolik devreyle dört diski sıkar.",
    desc="Pedal 4:1 oranla birinci ana merkezi, elektrik motoru ikinci ana merkezi iter. Mekik valfler hangisi yüksekse onu ön ve arka devreye geçirir. Dört Ø160 disk (≥3 mm) ve park freni.",
    facts=["0,8 g duruş için ön 53 bar / arka 36 bar; pedal kuvveti yaklaşık 260 N (hesap).",
           "Fren kumandası pedala rijit bağlı kalır (Madde 51); motorlu merkez otonom mod içindir.",
           "Mekik valf düzeni organizatöre yazılı olarak sorulacak."])
yaz("hmi", label="Gösterge paneli", status="1× 7\" NEXTION · SİMİT ÜSTÜ GÖRÜŞ", point=mrk("hmi", .02),
    simple="Sürücü hızı, enerjiyi ve sistem durumunu simidin üst açıklığından görür.",
    desc="7\" Nextion ekran (800×480) güneşlikli muhafazada, ön halka dikmelerine kelepçeli Ø20 kirişte. Yan kanatlarda korna, sayfa ve mod butonları.",
    facts=["Ekranın aktif alanı simidin üst açıklığından %100 görünüyor (geometrik görüş hesabı).",
           "Sayfalar: Sürüş, Enerji, Sistem, Otonom. Veriler araç kartından UART ile; ekran içerikleri taslaktır."])
yaz("seat", label="Koltuk ve 5 noktalı kemer", status="YARIŞ KOLTUĞU · FIA 8853", point=mrk("seat", .05),
    simple="Sürücüyü tutan kabuk koltuk ve beş noktadan bağlanan kemer.",
    desc="Sırtı yatık kabuk koltuk, köpük dolgu, 2\" kayışlı 5 noktalı kemer ve şaseye kaynaklı kemer kulakları.",
    facts=["Kemer bağlantıları Madde 29'a göre konumlandırıldı; omuz kayışları kemer borusundan döner.",
           "Kemer kulaklarının mukavemet el hesabı açık iş olarak duruyor."])
yaz("pc", label="Otonom bilgisayar", status="JETSON AGX ORIN 64 GB", point=mrk("pc", .05),
    simple="Kamera ve LiDAR verisini işleyip sürüş komutu üreten bilgisayar.",
    desc="NVIDIA Jetson AGX Orin 64 GB (alternatif: RTX 5060 + i7). Araç kartına HOST_CMD ile gaz, fren ve direksiyon isteği gönderir; sürücü pedalı her zaman önceliklidir.",
    facts=["Konum ve soğutma kutusu temsilidir; kesin yerleşim elektronik raporla belirlenecek."])
yaz("camera", label="Kamera ve LiDAR", status="ZED 2i + HESAI JT128", point=mrk("camera", .05),
    simple="Aracın çevresini gören stereo kamera ve 3B LiDAR.",
    desc="ZED 2i stereo kamera ve Hesai JT128 LiDAR çatı bölgesinde. Organizatör kutusu ve uzaktan acil durdurma Bölüm IV'e göre bağlanır.",
    facts=["Görüş alanı dış kabukla birlikte kontrol edilecek; montaj braketleri taslak."])
yaz("power", label="Güç dağıtımı ve güvenlik", status="BMS · SİGORTA · KONTAKTÖR · JOULEMETRE", point=mrk("power", .05),
    simple="Bataryadan motora ve yardımcı sistemlere giden enerjiyi koruyan ve ölçen bileşenler.",
    desc="Ana sigorta, mantıksız kontaktör devresi (Madde 37e), acil durdurma, joulemetre ve 48→12 V DC-DC. Ek yardımcı batarya yok (Madde 57b-ii).",
    facts=["Bütün enerji joulemetreden geçer (Madde 56d).", "Kablo demeti ve sigorta tablosu elektronik raporda."])

# kayış ve ayırıcı: tarihçe
for i in ("belt",):
    if i in P: P[i].update(status="TARİHÇE · KALDIRILDI", simple="Önceki merkezi aktarma konseptinde kayış-kasnak vardı.", desc="Diferansiyelli motor seçimiyle kayış ve kasnaklar kaldırıldı.", facts=["Görsel karşılaştırma için tutuluyor; güncel araçta yoktur."])
if "clutch" in P:
    P["clutch"].update(status="TARİHÇE · KALDIRILDI", simple="Önceki konseptte motor ile kasnak arasında ayırıcı düşünülmüştü.", desc="Güncel araçta ayırıcı yok; süzülmede motor diferansiyelle birlikte döner. Süzülme kaybı SEM-G4 ile ölçülecek.", facts=["Ayırıcı ihtiyacı süzülme testinden sonra yeniden değerlendirilecek."])
for i, kz in (("right-axle", "wheel_rr"), ("left-axle", "wheel_rl")):
    if i in P:
        c = kose(kz); P[i].update(status="İKİ MAFSALLI ARA MİL", point=[c[0], 0.27, round(c[2] * 0.55, 3)],
                                  desc="Diferansiyel çıkışından göbeğe: iç mafsal, ara mil ve kayar kovan, dış mafsal, Ø28 kamalı göbek mili.",
                                  facts=["Süspansiyon hareketinde aks boyu ve mafsal açıları animasyonla kontrol edildi."])
if "hub-motor" in P: P["hub-motor"]["status"] = "TARİHÇE · ÖNCEKİ ADAY"
if "hub-battery" in P: P["hub-battery"]["status"] = "TARİHÇE · ÖNCEKİ ADAY"
if "free-wheel" in P: P["free-wheel"]["status"] = "TARİHÇE · ÖNCEKİ ADAY"
if "shell" in P: P["shell"]["facts"] = ["Dış kabuk tasarımı henüz yapılmadı; bu katman eski bir görsel konsepttir ve gerçek şase ölçüleriyle uyumlandırılmadı."] + P["shell"]["facts"][1:]

# aktarma karşılaştırması
dt = d["presentation"]["drivetrain"]
dt["status"] = "KARAR VERİLDİ · DİFERANSİYELLİ MOTOR"
dt["transitionNote"] = "Hub motor seçeneği tarihçe olarak gösterilir. Güncel araç diferansiyelli motor ve iki mafsallı yarım akslar kullanır."
c = dt["variants"]["central"]
c["label"] = "Diferansiyelli motor"
c["parts"] = [p for p in ("motor", "diff", "right-axle", "left-axle", "battery") if p in P]
c["summary"] = "48 V 1000 W diferansiyelli motor, iki mafsallı yarım akslarla iki arka tekerleği tahrik eder. Güncel CAD ve üretim çizimleri bu düzene göre."
c["advantages"] = ["Tork iki arka tekerleğe diferansiyelle dağılır.", "Kayış, kasnak ve gergi elemanı yok.", "Motor yaylanmayan kütleye eklenmez.", "Batarya arka bölmede, motorun hemen arkasında."]
c["considerations"] = ["Süzülmede motor ve dişliler tekerlekle döner (ayırıcı yok); kayıp testle ölçülecek.", "Mafsal açıları ve aks boyu süspansiyon hareketiyle birlikte izlenmeli.", "Motor iç verim haritası satıcıdan alınamadı; SEM-G4 ölçümüyle çıkarılacak."]
c["comparison"].update(motor="Arka aks hizasında, şaseye iki asma plakayla bağlı.", wheels="İki arka teker.", method="Motor + birleşik redüksiyon + açık diferansiyel + iki yarım aks.",
                       differential="Motor gövdesiyle birleşik.", complexity="Kayış ve ayırıcı kaldırıldı; iki mafsallı aks var.", mass="Motor ve batarya arka aksa yakın; yaylanmayan kütle artmaz.",
                       service="Motor iki plakadan sökülür; akslar göbekten kamalı.", efficiency="Süzülme kaybı ve motor verimi SEM-G4 ile ölçülecek.",
                       dynamics="Simetrik çekiş; viraj içi/dışı hız farkını diferansiyel karşılar.", status="Güncel CAD; çakışma ve hareket kontrolleri yapıldı, fiziksel test bekliyor.")
h = dt["variants"]["hub"]; h["label"] = "Hub motor (tarihçe)"
h["summary"] = "Önceki aday: tek hub motor sağ arka tekerleği tahrik ediyordu. Diferansiyelli motor seçildi; bu görünüm karşılaştırma için tutuluyor."

# sistem akışları
for s in d["presentation"]["systems"]["mechanical"]:
    if s["id"] == "transmission":
        s.update(summary="Diferansiyelli motorun torkunu iki mafsallı yarım akslarla arka tekerleklere aktarmasını incele.", parts=["motor", "diff"],
                 flow=["Motor", "Birleşik redüksiyon", "Diferansiyel", "Yarım akslar", "Arka tekerlekler"])
    if s["id"] == "braking":
        s.update(summary="Pedal ve otonom fren motorunun iki hidrolik devreyi dört diske nasıl ilettiğini incele.",
                 flow=["Pedal (4:1)", "Ana merkez 1 · motorlu ana merkez 2", "Mekik valfler", "Ön ve arka devre", "Dört disk"])
    if s["id"] == "chassis":
        s["flow"] = ["Kaynaklı Al kafes", "Süspansiyon kulakları", "Koltuk ve kemer", "Gösterge paneli"]
for s in d["presentation"]["systems"]["electrical"]:
    if s["id"] == "control":
        s.update(summary="SEM-G4 sürücüsünün araç kartından gelen gaz komutunu motora nasıl aktardığını incele.",
                 flow=["Pedal / otonom bilgisayar", "Araç kartı STM32F103", "SEM-G4 (STM32G474, FOC)", "Güç katı", "Motor"])
    if s["id"] == "battery":
        s["flow"] = ["15s3p LFP", "BMS", "Sigorta · kontaktör · joulemetre", "SEM-G4 ve DC-DC"]
    if s["id"] == "auxiliary":
        s["flow"] = ["48→12 V DC-DC", "Jetson AGX Orin", "ZED 2i · JT128", "7\" Nextion"]

# kararlar ve testler
d["decisions"] = [
    dict(team="Mekanik", title="Kaynaklı alüminyum boru kafes", status="Tasarım tamamlandı", reason="Ø30×2 6061-T6, 105 boru, dört köşe süspansiyon kulakları. FEM ile kural yükleri kontrol edildi.", next="Kaynak yöntemi (AC TIG) ve fikstür; deneme düğümleriyle kaynakçı yeterliği."),
    dict(team="Mekanik", title="Diferansiyelli motor + iki mafsallı aks", status="Karar verildi", reason="Kayışsız, simetrik çekiş; motor yaylanmayan kütleye eklenmez.", next="Süzülme kaybının ölçülmesi; ayırıcı ihtiyacının yeniden değerlendirilmesi."),
    dict(team="Mekanik", title="Dört köşe çift salıncak", status="Tasarım tamamlandı", reason="Kamber ve bump steer kontrolü, ortak parça kullanımı.", next="Fiziksel hareket ve boşluk kontrolü."),
    dict(team="Mekanik", title="İki devreli fren + motorlu ikinci ana merkez", status="Tasarım tamamlandı", reason="Pedal rijit bağlı kalır, otonom fren ayrı ana merkezle; mekik valflerle birleşir.", next="Mekik valf düzeni için organizatörden yazılı onay."),
    dict(team="Elektrik", title="15s3p LFP batarya", status="Tasarım tamamlandı", reason="48 V nominal, 864 Wh; kural 57 sınırlarının içinde.", next="Hücre datasheet'i ve BMS seçimi."),
    dict(team="Elektrik", title="SEM-G4 motor sürücü", status="Üretime hazır", reason="Verim ölçümü ve otonom bilgisayara doğrudan bağlantı için takım tasarımı.", next="5 prototip, akım sınırlı tezgâh testi."),
    dict(team="Elektrik", title="7\" Nextion gösterge", status="Taslak", reason="Sürücü tek ekrandan hız, enerji ve sistem durumunu izler.", next="Ekran modeli ve araç kartı yazılımı."),
    dict(team="Yazılım", title="Jetson AGX Orin + ZED 2i + Hesai JT128", status="Tasarım yönü", reason="Bölüm IV otonom görevleri için algılama ve planlama.", next="ROS 2 paketi ile simülasyondan araca geçiş."),
] + [x for x in d["decisions"] if x.get("team") == "Takım"]
d["tests"] = [
    dict(team="Şase", title="Kiriş modeli FEM (kural yükleri)", method="1g, 3g, fren, viraj, burulma, Madde 26d 700 N, çekme kancası.", status="Hesap tamamlandı", result=f"Burulma {KK['burulma_Nm_derece']} N·m/°, 700 N en düşük SF {KK['SF_700N_min']}"),
    dict(team="Göbek", title="Göbek ve porya FEA", method="Sonlu eleman, fren + viraj yükleri.", status="Hesap tamamlandı", result="Bütün parçalarda SF ≥ 2"),
    dict(team="Süspansiyon", title="Kinematik ve çarpışma taraması", method="±25 mm hareket, tam direksiyon kilidi, 303 parça çakışma kontrolü.", status="Hesap tamamlandı", result="Bump steer 0,0006°, en küçük boşluk 32,9 mm"),
    dict(team="Elektrik", title="SEM-G4 sanal sürüş", method="Firmware + motor/araç modeli, 16 senaryo.", status="Simülasyon geçti", result="41/41 kontrol"),
    dict(team="Aktarma", title="25 → 15 km/sa süzülme", method="Aynı zeminde tekrarlı ölçüm; SEM-G4 enerji kaydı.", status="Planlandı", result="Ölçüm bekliyor"),
    dict(team="Elektrik", title="Akım sınırlı tezgâh testi", method="Teker havada, 25 A sınır, adım adım enerji verme.", status="Planlandı", result="Prototip bekleniyor"),
    dict(team="Yazılım", title="Algılama ve tam duruş", method="Kontrollü parkurda engel ve dur çizgisi.", status="Planlandı", result="Ölçüm bekliyor"),
]

# sunum slaytları
SL = {s["id"]: s for s in d["presentation"]["slides"]}
def sl(i, **k):
    if i in SL: SL[i].update(k)
sl("introduction", technical="V3.1 CAD · {{chassis.lengthMm}} × {{chassis.widthMm}} × {{chassis.heightMm}} mm, dingil 2000 mm, iz 1010 mm. Ölçüler takımın CAD montajından.")
sl("chassis", simple="Şase, sürücüyü ve aracın bütün parçalarını taşır. 105 alüminyum borudan kaynaklı bir kafestir.",
   technical="Ø30×2 6061-T6 boru kafes; FEM ile kural yükleri, çakışma ve süspansiyon kinematiği hesapla kontrol edildi. Kaynaklı şasede fiziksel test henüz yapılmadı.")
sl("suspension", simple="Dört tekerleğin her biri iki salıncak ve bir yaylı amortisörle şaseye bağlanır. Kremayer ön tekerlekleri yönlendirir.",
   technical="Dört köşe çift salıncak, DNM coilover, ön rot / arka toe kolu. ±25 mm harekette bump steer 0,0006°, tam kilitte en küçük boşluk 32,9 mm (hesap).")
sl("transmission", simple="Diferansiyelli motor, iki yarım aksla iki arka tekerleği birlikte çevirir.",
   technical="48 V 1000 W motor + birleşik redüksiyon + açık diferansiyel → iki mafsallı yarım aks → Ø28 kamalı göbek. Kayış ve ayırıcı yok.")
sl("electrical", simple="15s3p LFP batarya, takımın kendi motor sürücüsü SEM-G4 ve üç STM32 kartı enerjiyi ve güvenliği yönetir.",
   technical="15S3P / 48 V / 18 Ah / 864 Wh. SEM-G4 (STM32G474, FOC) simülasyonda 41/41 kontrol geçti; kart henüz üretilmedi. Joulemetre, sigorta ve acil durdurma zinciri Madde 56–57'ye göre.")
sl("autonomy", simple="Stereo kamera ve LiDAR çevreyi görür; Jetson bilgisayar yol ve hareket kararlarını hazırlar.",
   technical="ZED 2i + Hesai JT128 → Jetson AGX Orin → araç kartı (HOST_CMD). Sürücü pedalı her zaman önceliklidir; uzaktan acil durdurma Bölüm IV'e göre.")
sl("future", subtitle="Vaccino V3.1", simple="Sıradaki adım: şaseyi kaynatmak, SEM-G4 prototiplerini üretmek ve kontrollü testlerle hesapları doğrulamak.",
   technical="Üretim çizimleri, kesim listesi ve FEM hazır. Fiziksel testler: şase burulma, süzülme, akım sınırlı tezgâh, fren duruşu.")

# hub motor seçeneği tamamen kaldırıldı (3 Ara 2026, kaptan kararı): parça kütüphanesi, aktarma seçicisi, karşılaştırma
HUB = {"hub-motor", "hub-battery", "free-wheel"}
d["parts"] = [p for p in d["parts"] if p["id"] not in HUB]
dt = d["presentation"]["drivetrain"]
dt["variants"].pop("hub", None)
dt["transitionNote"] = "Güncel araç: diferansiyelli motor ve iki mafsallı yarım akslar. Animasyon çalışma prensibini gösterir."
for s in d["presentation"]["systems"]["mechanical"]:
    s["parts"] = [x for x in s.get("parts", []) if x not in HUB]
yol.write_text(json.dumps(d, ensure_ascii=False, indent=2) + "\n")
print("güncellendi", d["parameters"]["chassis"])
