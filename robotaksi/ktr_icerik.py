# Vaccino Robotaksi 2027 KTR içeriği. Kaynak: Cilt 1 (VCN-RPT-001), Cilt 2 (VCN-RPT-002), CAD ve hesap çıktıları.
# [[...]] sarı vurgulu yer tutucudur: takım teyit edip dolduracak.
import os
from ortak import MEKANIK, ELEKTRONIK, SENSOR, fmt_tl
H = os.path.dirname(os.path.abspath(__file__)); V = os.path.dirname(H)
S = lambda p: os.path.join(V, p)
F = lambda p: os.path.join(H, 'sekil', p)

def yaz(b):
    b.icindekiler()

    # 1 ------------------------------------------------------------------
    b.h1('Giriş')
    b.p('Bu rapor, TEKNOFEST 2027 Robotaksi-Binek Otonom Araç Yarışması [1] Özgün Araç kategorisinde OİB VACCİNO takımının '
        'geliştirdiği **Vaccino v3.1** aracının kritik tasarımını sunar. Araç; şasesi, süspansiyonu, göbek grubu, motor sürücüsü, '
        'kontrol kartları ve otonom yazılımıyla takımımız tarafından tasarlanmıştır.')
    b.p('Takımımız 2026 sezonunda PilotCar PC-2 tabanlı aracıyla Teknik Yeterlilik Formu ve Kritik Tasarım Raporu aşamalarını geçmiş, '
        'test videosu aşamasında elenmiştir. Bu sonucu değerlendirerek 2027 planını üç ilke üzerine kurduk: (1) tasarımı erken '
        'dondurmak (mekanik tasarım Aralık 2026’da tamamlandı), (2) araç üzerinde en az on haftalık bir test dönemi ayırmak, '
        '(3) test videosunu görev listesine göre baştan kurgulayıp prova etmek (Bölüm 10.4). '
        '[[Takımın 2026 test videosu değerlendirmesi ve hakem geri bildirimi buraya özetlenecek.]]')
    b.p('Vaccino v3.1’in temel yaklaşımı **"by-wire ama mekanik öncelikli"** olmasıdır: otonom sistem direksiyonu kavramalı bir '
        'step motorla, freni ikinci bir motorlu ana merkezle, gazı motor sürücüsüne dijital tork komutuyla kontrol eder; buna karşın '
        'sürücünün direksiyon kolonu ve fren pedalı her zaman mekanik olarak bağlı kalır ve otonom komutların önüne geçer. Algılama '
        'çatıdaki 360° LiDAR ve stereo kamerayla, hesaplama Jetson AGX Orin üzerinde ROS 2 ile yapılır.')
    b.p('Aynı platform Shell Eco-marathon 2027 Urban Concept sınıfında da (Otonom Sürüş ve Mileage) yarışacaktır [2]; mekanik ve elektrik tasarımın ayrıntıları takımın teknik rapor ciltlerindedir [3]. İki yarışmanın '
        'enerji verimliliği ve güvenlik kuralları tasarımı birlikte disipline etmiştir; bu raporda yalnız Robotaksi görevleriyle ilgili '
        'yönler ayrıntılandırılmıştır.')
    b.p('Raporda verilen yapısal, kinematik ve elektriksel sonuçların büyük kısmı **hesap ve simülasyon** sonuçlarıdır; fiziksel üretim '
        'Ocak 2027’de başlayacaktır. Hesap ile fiziksel test sonucu her tabloda ayrı belirtilmiş, fiziksel doğrulama planı Bölüm 10’da verilmiştir.')
    b.sekil_ekle(S('rapor/sunum/arac_iso.png'), 11, 'Vaccino v3.1 CAD montajı (dış kabuk hariç, 303 parça)')

    # 2 ------------------------------------------------------------------
    b.h1('Takım Organizasyonu')
    b.p('Takım dört birimden oluşur: mekanik, elektrik-elektronik, yazılım ve PR. Takım kaptanı sistem mühendisliği, takvim, bütçe ve '
        'kural uyumundan sorumludur; her birimin bir ekip lideri vardır. Birimler arası arayüzler (ör. CAN mesaj sözlüğü, sensör '
        'bağlantı braketleri) ilgili iki birimin liderlerince birlikte onaylanır. Bu bölümde kişisel bilgi verilmemiştir.')
    b.sekil_ekle(F('org.png'), 12.5, 'Takım organizasyon şeması')
    b.tablo_ekle('Görev dağılımı', ['Rol', 'Kişi', 'Sorumluluklar', 'Yetkinlikler'], [
        ['Kaptan', '1', 'Proje yönetimi, sistem mimarisi, kural uyumu, takvim ve bütçe, rapor bütünlüğü', 'Sistem mühendisliği, CAD, gömülü sistemler'],
        ['Danışman', '1', 'Akademik ve teknik rehberlik, atölye ve güvenlik denetimi', 'Mühendislik ve proje yönetimi'],
        ['Mekanik (lider + üye-1…üye-5)', '[[6]]', 'CAD ve analiz, şase kesim ve TIG kaynak, süspansiyon, direksiyon, fren, aktarma, kabin', 'Fusion 360, SolidWorks, FEM/FEA, TIG kaynak, CNC tezgâhları'],
        ['Elektrik-elektronik (lider + üye-1…üye-5)', '[[6]]', 'Batarya ve güç dağıtımı, SEM-G4 sürücü, kontrol kartları, CAN, kablo demeti, ekran', 'KiCad, STM32 C, SPICE, lehim ve kablo işçiliği'],
        ['Yazılım (lider + üye-1…üye-4)', '[[5]]', 'Algılama, haritalama ve lokalizasyon, planlama, kontrol, simülasyon', 'ROS 2, C++/Python, PyTorch, OpenCV, Linux'],
        ['PR (üye-1, üye-2)', '[[2]]', 'Sponsorluk, sosyal medya, rapor düzeni, bütçe takibi, test videosu kurgusu', 'Grafik tasarım, video kurgusu, iletişim'],
    ], [3.2, 1.0, 6.5, 5.3])
    b.h2('Ekibin Geçmiş Deneyimleri')
    b.madde([
        'Okulumuz TEKNOFEST 2025 Robotaksi Binek Otonom Araç Yarışması Hazır Araç kategorisinde **En İyi Takım Ruhu Ödülü**’nü almıştır; takımın otonom yazılım birikimi bu çalışmalara dayanır.',
        '2026’da Özgün Araç kategorisinde TYF ve KTR aşamaları geçilmiş; PilotCar PC-2 platformunda by-wire direksiyon, fren ve gaz sistemleri kurulmuş, YOLOv8 ile tabela ve ışık tanıma modelleri eğitilmiştir.',
        '2026 test videosu aşamasında elenilmesi, araç üzerinde yeterli test süresi ayırmanın ve görevlerin uçtan uca kanıtlanmasının önemini göstermiştir. 2027 takvimi bu ders üzerine kurulmuştur.',
        '2026–2027 sezonunda takım, aynı aracı Shell Eco-marathon için de geliştirmektedir; kendi motor sürücüsünü (SEM-G4) tasarlamış ve simülasyonla doğrulamıştır.',
    ])
    b.h2('Çalışma Düzeni')
    b.p('Haftalık birim toplantıları ve iki haftada bir tasarım incelemesi yapılır. CAD, hesap betikleri ve yazılım ortak bir sürüm '
        'kontrol deposunda tutulur; raporlardaki her sayısal değer bu depodaki hesap çıktısına dayanır. Her test bir kayıt formuyla '
        '(tarih, test eden, ölçüm, sonuç, fotoğraf/video) belgelenir.')

    # 3 ------------------------------------------------------------------
    b.h1('Zaman Akış Çizelgesi ve Bütçe')
    b.h2('Proje Zaman Çizelgesi')
    b.p('Mekanik tasarım ve elektrik mimarisi Aralık 2026’da tamamlanmıştır. Üretim Ocak 2027’de başlar; araç Nisan 2027’den itibaren '
        'test dönemine girer. Yazılım ekibi araç üretilirken simülasyonda çalışmayı sürdürür, böylece araç hazır olduğunda yazılım da '
        'sahaya çıkmaya hazır olur.')
    b.sekil_ekle(F('gantt.png'), 16, 'Gantt çizelgesi (kırmızı kesikli çizgi: rapor hazırlık tarihi)')
    b.tablo_ekle('Kilometre taşları', ['Kilometre taşı', 'Hedef', 'Kabul ölçütü', 'Durum'], [
        ['Mekanik tasarım dondurma', 'Aralık 2026', '303 parçalık montaj, çakışma yok, FEM/FEA tamam', 'Tamamlandı'],
        ['Elektrik mimarisi v1', 'Aralık 2026', 'Güç bütçesi, sigortalar, CAN sözlüğü, demet ön tasarımı', 'Tamamlandı'],
        ['Şase kaynağı', 'Şubat 2027', '8 hardpoint ±0,5 mm, PT muayenesi', 'Planlandı'],
        ['İlk tahrik', 'Mart 2027', 'SEM-G4 ile teker havada dönüş, korumalar çalışıyor', 'Planlandı'],
        ['By-wire alt sistemler', 'Nisan 2027', 'Fren ±2 bar < 300 ms, direksiyon ±0,5°', 'Planlandı'],
        ['İlk otonom tur', 'Mayıs 2027', 'Haritalı pistte şerit takibi, 3 tur kesintisiz', 'Planlandı'],
        ['Görevler uçtan uca', 'Haziran 2027', 'Bütün görevler art arda, 5 tekrarda ≥ 4 başarı', 'Planlandı'],
        ['Test videosu', 'Temmuz 2027', 'Şartnamedeki sahneler, prova + asıl çekim', 'Planlandı'],
    ], [4.2, 2.5, 6.8, 2.5])
    b.h2('TYF’den Bu Yana Değişiklikler')
    b.p('TYF sonrası yapılan değişiklikler KTR teslimine kadar aşağıdaki tabloya işlenecektir. [[TYF sonrası değişiklikler eklenecek.]] '
        'Tablo 3.3, 2026 aracından 2027 aracına geçişteki temel kararları ve gerekçelerini özetler.')
    b.tablo_ekle('TYF sonrası değişiklikler', ['Bileşen', 'TYF’de', 'KTR’de', 'Gerekçe'], [
        ['[[...]]', '[[...]]', '[[...]]', '[[...]]']], [3, 4, 4, 5])
    b.tablo_ekle('2026 aracından 2027 aracına temel değişiklikler', ['Bileşen', '2026 (PilotCar PC-2)', '2027 (Vaccino v3.1)', 'Gerekçe'], [
        ['Platform', 'Hazır çelik şase', 'Özgün alüminyum uzay kafes, çift salıncak', 'Tam özgünlük, hafiflik, sensör ve kabin yerleşimi bizde'],
        ['Tahrik', '4 kW AC asenkron + Curtis 1232SE', '1 kW BLDC diferansiyelli + SEM-G4', 'Hafif araçta yeterli güç, sürücü kodu ve verisi bizde'],
        ['Batarya', '48 V 100 Ah Li-ion', '15s3p LFP 48 V 864 Wh', 'Termal güvenlik (LFP), Shell kuralları (≤ 1000 Wh)'],
        ['Bilgisayar', 'i7 12. nesil + RTX 4060', 'Jetson AGX Orin 64 GB', 'Gömülü, 12 V, 30 W; TensorRT ile hızlı çıkarım'],
        ['Kontrol kartları', 'ESP32 (tek kart)', '3 × STM32 + CAN omurgası', 'Görev ayrımı, zaman aşımı güvenliği, gürültü dayanımı'],
        ['Fren', 'Pedalı iten lineer aktüatör (5 mm/s)', 'Motorlu ikinci ana merkez + mekik valf', 'Pedal hattı serbest, daha hızlı ve basınç geri beslemeli'],
        ['Direksiyon', 'Kremayere doğrudan Nema 34', 'Kolonda step motor + kavrama', 'Kavrama açılınca tam mekanik direksiyon'],
        ['LiDAR', 'Velodyne VLP-16', 'Hesai JT128', 'Daha yoğun nokta bulutu, geniş dikey görüş'],
        ['Yazılım çatısı', 'ROS Noetic', 'ROS 2 Humble', 'Noetic’in destek süresi bitti; gerçek zamanlı ve QoS özellikleri'],
        ['Kablosuz acil durdurma', 'ESP-NOW (takım çözümü)', 'UMS alıcısı (şartname) + yalnız izleme telemetrisi', 'Kontrol komutu kablosuz verilmez'],
    ], [2.6, 3.8, 4.4, 5.2], size=9)
    b.h2('Bütçe')
    b.p('Bütçe TYF’deki bileşen listesine dayanır; fiyatlar Aralık 2026 tahminidir ve tedarikte güncellenecektir. Envanterdeki '
        'bileşenler (ZED 2, BNO085, AS5048A, ultrasonikler, NEMA 23, Nextion, acil durdurma butonları) bütçeye katılmamıştır.')
    tm = sum(x[4] for x in MEKANIK if isinstance(x[4], int)); te = sum(x[4] for x in ELEKTRONIK if isinstance(x[4], int)); ts = sum(x[4] for x in SENSOR if isinstance(x[4], int))
    ek = 25000; top = tm + te + ts + ek
    b.tablo_ekle('Bütçe karşılaştırması (TL)', ['Kalem', 'TYF', 'KTR (güncel)', 'Fark / not'], [
        ['Mekanik', fmt_tl(tm), '[[...]]', 'Şase, süspansiyon, göbek CNC, fren, aktarma, teker, kabin'],
        ['Elektronik', fmt_tl(te), '[[...]]', 'Jetson, SEM-G4, kartlar, batarya, güç dağıtımı'],
        ['Sensörler', fmt_tl(ts), '[[...]]', 'LiDAR, stereo kamera, GNSS, basınç ve pedal sensörleri'],
        ['Test ve sarf (kablo, konnektör, fikstür, koni, tabela)', fmt_tl(ek), '[[...]]', 'Saha testleri ve video çekimi'],
        ['**Toplam**', '**' + fmt_tl(top) + '**', '[[...]]', ''],
    ], [5.5, 2.8, 2.8, 4.9])

    # 4 ------------------------------------------------------------------
    b.h1('Aracın Genel Özellikleri')
    b.p('Ölçüler CAD montajından alınmıştır. Dış kabuk tasarımı sürdüğünden boy, genişlik ve yükseklik çıplak araç (şase ve tekerler) '
        'değerleridir; kabuk sonrası güncellenecektir.')
    b.genel_ozellikler({'Araç Uzunluğu': '288 (lastikler dahil)', 'Araç Genişliği': '123 (şase), 114,8 (lastik dışı)',
        'Araç Yüksekliği': '113 (çatı borusu), ≈ 125 (LiDAR ile)', 'Ön Tekerlekler Arası Açıklık': '101',
        'Arka Tekerlekler Arası Açıklık': '101', 'Direksiyon Sistemi': 'Kremayer; kavramalı step motorla steer-by-wire, mekanik yedekli',
        'Motor Gücü': '1,0 (48 V BLDC, diferansiyelli)', 'Batarya': 'LiFePO4, 15s3p', 'Batarya Kapasitesi': '18 (864 Wh)',
        'UMS – 1': 'Mevcut', 'Acil Durdurma Butonu': 'Mevcut (iç + dış)', 'Araçta Aşırı Akım Koruması': 'Mevcut (sigorta + SEM-G4 donanım kesmesi)'})
    b.tablo_ekle('Ek parametreler', ['Parametre', 'Değer', 'Kaynak'], [
        ['Dingil açıklığı', '200 cm', 'CAD'],
        ['Kütle, sürücüsüz / 70 kg sürücüyle', '149,4 kg / 219,4 kg (kabuk tahmini dahil)', 'Kütle tablosu'],
        ['Aks yükü ön / arka', '%43,2 / %56,8', 'Hesap'],
        ['Ağırlık merkezi yüksekliği', '41,7 cm', 'Hesap'],
        ['Lastik', 'Michelin 95/80 R16, R = 27,9 cm', 'Katalog'],
        ['Teker açısı, tam kilit (iç / dış)', '29,5° / 25,7°', 'CAD kinematiği'],
        ['En küçük dönüş yarıçapı (dış teker)', '≈ 4,6 m', 'Hesap: L / sin δ_dış'],
        ['Mekanik azami hız', '≈ 46 km/sa (yarışta yazılımla sınırlı)', 'Motor 450 d/dk çıkış'],
        ['Fren tasarım yavaşlaması', '0,8 g (MuJoCo: 30 km/sa’ten 1,01 s)', 'Hesap + simülasyon'],
    ], [6, 6, 4])
    b.sekil_ekle(S('rapor/sunum/arac_surucu_yan.png'), 10, 'Sürücü modeliyle ön görünüş (70 kg, 174 cm sürücü modeli)')

    # 5 ------------------------------------------------------------------
    b.h1('Aracın Mekanik Özellikleri')
    b.p('Vaccino v3.1, otonom sürüş arayüzlerinin (steer-by-wire, brake-by-wire, throttle-by-wire) baştan tasarıma katıldığı bir araçtır. '
        'Bu bölüm genel CAD tasarımını, alt sistemleri, malzemeleri, otonom arayüzlerin mekanik çözümünü ve alt sistemler arası fiziksel '
        'arayüzleri anlatır. Bütün parçalar 11 alt sisteme ayrılmış, her parçanın malzemesi ve imalat yöntemi malzeme listesinde tanımlanmıştır.')
    b.h2('Genel CAD Tasarımı')
    b.p('Montaj 303 parçadan oluşur. Hacim çakışması kontrolünde (≥ 1 mm³) çakışma bulunmamıştır; parçalar arası temas grafiğinde '
        'bütün parçalar tek bir bağlı grupta toplanır, yani boşta kalan parça yoktur. Ön dingil burun ön yüzünden 475 mm, arka dingil '
        '2475 mm geridedir.')
    b.sekil_yan([S('rapor/sunum/burun_on.png'), S('rapor/sunum/arka_aks.png')], 7.3, 'Burun ve pedal bölgesi (solda), arka aks ve motor-diferansiyel (sağda)')
    b.h2('Sistem Ürün Kırılımı')
    b.p('Ürün kırılımı mekanik, elektrik-elektronik ve otonom sistem olmak üzere üç dala, toplam 17 alt sisteme ayrılmıştır (Şekil 5.2). '
        'Her alt sistem kodu malzeme listesindeki ve STEP dosyasındaki ağaç yerine karşılık gelir.')
    b.sekil_ekle(F('urun_kirilimi.png'), 9.5, 'Sistem ürün kırılımı')
    b.h2('Şase')
    b.p('Şase, Ø30×2 mm EN AW-6061-T6 dikişsiz çekme borulardan TIG kaynaklı bir uzay kafestir. Burun kutusu ön süspansiyonu ve pedal '
        'kutusunu, kabin bölümü sürücüyü, ön halka (x = 1150) ve ana halka (x = 2150) devrilme yükünü, arka kutu motor, akü ve arka '
        'süspansiyonu taşır. Süspansiyon, amortisör, kremayer ve kemer kulakları 5–10 mm 6061-T651 levhadan lazerle kesilip kaynatılır.')
    b.tablo_ekle('Şase malzemesi ve özellikleri', ['Özellik', 'Değer', 'Not'], [
        ['Boru', 'Ø30 × 2 mm, EN AW-6061-T6', 'Rp0,2 ≥ 241 MPa; kaynak bölgesinde 103 MPa alınmıştır'],
        ['Boru sayısı / toplam boy', '105 / 56,9 m (eksen)', 'Kesim listesi CAD’den üretilir; 210 balık ağzı uç'],
        ['Kütle', '25,1 kg (boru) + 2,7 kg (37 kaynaklı levha)', 'Ağırlık merkezi x 1518, y 281 mm'],
        ['Kaynak', 'TIG AC, ER4043 Ø1,6, saf argon; 24,4 m dikiş', 'Isıl işlem yok: tasarım kaynaklı dayanımla yapıldı'],
        ['Tolerans ve muayene', 'ISO 13920-BF; kulaklar ±0,5 mm', 'Gözle %100, kritik düğümlerde penetrant (PT)'],
    ], [3.5, 5.5, 7])
    b.p('Şase, her boru ekseni bir kiriş elemanı olacak şekilde (Timoshenko kirişi; izin verilen gerilmeler [18]) sonlu elemanlarla çözülmüştür. Kütleler gerçek '
        'konumlarındaki düğümlere dağıtılmış, mesnetler süspansiyon kulaklarıdır. Kaynaklı düğümlerde gerilme kaynaklı akma dayanımıyla karşılaştırılır.')
    b.tablo_ekle('Şase FEM yük durumları (hesap)', ['Durum', 'Tanım', 'En düşük SF', 'Ölçüt'], [
        ['1g statik', 'Tam araç, dikey', '3,77', '≥ 2,0'], ['3g çukur', 'Dikey 3g tek seferlik darbe', '1,26', '≥ 1,0'],
        ['Fren', '1g + 0,8g boyuna', '3,68', '≥ 2,0'], ['Viraj', '1g + 0,8g yanal', '3,32', '≥ 2,0'],
        ['Devrilme', 'Halkalara 700 N, 9 yük noktası (en kötü)', '1,29', '≥ 1,0, kalıcı şekil değişimi yok'],
        ['Çekme', 'Ön kancadan 2900 N', '5,56', '≥ 2,0'],
        ['Burulma rijitliği', '500 N·m tek teker kalkması', '591 N·m/°', 'Yalpa rijitliğinin 3,25 katı'],
    ], [3, 6.5, 2.5, 4])
    b.sekil_ekle(S('rapor/sekil_v2/sase_sf.png'), 14.5, 'Şase FEM: yük durumlarına göre en düşük güvenlik katsayısı (kırmızı: SF = 1)')
    b.h2('Süspansiyon ve Tekerlekler')
    b.p('Dört köşede eşit olmayan boylu çift salıncak kullanılır (alt 195 mm, üst 165 mm). Coilover alt salıncağa bağlanır '
        '(hareket oranı ≈ 0,44). Önde rot kremayere, arkada toe kolu şaseye bağlıdır. Salıncaklar E355+N dikişsiz çelik borudan, '
        'mafsallar SKF GE 10 E küresel yataklıdır. Bağımsız süspansiyon, LiDAR ve kameranın yoldaki sarsıntıdan daha az etkilenmesini de sağlar.')
    b.tablo_ekle('Süspansiyon kinematiği ve yaylanma (CAD/hesap)', ['Parametre', 'Ön', 'Arka'], [
        ['KPI / kaster', '7,15° / 4,0°', '7,15° / 0,0°'], ['Scrub radius / mekanik iz', '6,2 mm / 17,2 mm', '6,2 mm / —'],
        ['Bump steer (±25 mm)', '0,0006°', '0,0002°'], ['Yalpa merkezi (statik)', '49 mm', '49 mm'],
        ['Coilover / yay', 'DNM Burner RCP2S 190×51 / 250 lb/in', 'Aynı / 350 lb/in'], ['Teker oranı', '8,4 N/mm', '11,4 N/mm'],
        ['Alt salıncak SF (3g çukur / 1,2g viraj)', '2,35 / 3,68', '2,01 / 3,49'],
        ['En küçük boşluk (tam kilit × ±25 mm)', '32,9 mm', '—'],
    ], [6, 5, 5])
    b.sekil_ekle(S('rapor/sunum/on_kose.png'), 9, 'Ön sol köşe: salıncaklar, coilover, porya, göbek ve fren')
    b.sekil_ekle(S('rapor/sekil_v2/kinematik.png'), 15.5, 'Teker hareketine göre kamber, toe ve yalpa merkezi (hesap)')
    b.p('Göbek grubu CNC ile işlenir: porya ve kollu merkez 7075-T651, göbek flanşı 42CrMo4 +QT; rulman DAC35720033. Katı elemanlı '
        'FEA’da en düşük güvenlik katsayısı 1,94 (arka göbek flanşı, rulman omzu, kötümser mesnet) bulunmuştur; diğer parçalarda SF 2,2–20 arasıdır.')
    b.h2('Direksiyon Sistemi (Steer-by-Wire)')
    b.p('Kremayer iki kelepçeli ayakla taban borusuna bağlıdır. Kolon tek kardan mafsalla pinyona iner; simit çabuk sökme göbeğiyle '
        'takılır. Otonom modda kolon üzerindeki bir step motor, elektromanyetik kavrama üzerinden kolonu döndürür. Kavrama yalnız '
        'enerjiliyken kapalıdır: acil durdurma, güç kaybı, kart hatası veya sürücü müdahalesinde kavrama açılır ve direksiyon tamamen '
        'mekanik kalır. Kolondaki AS5048A mutlak enkoder açıyı ölçer; komut ile ölçüm arasında adım kaybı tespit edilirse kavrama açılır ve otonom durum biter.')
    b.tablo_ekle('Direksiyon parametreleri', ['Parametre', 'Değer', 'Kaynak'], [
        ['Kremayer stroku', '±48 mm', 'CAD'], ['Teker açısı, tam kilit (iç / dış)', '29,5° / 25,7°', 'CAD kinematiği'],
        ['Ackermann oranı [15, 16]', '%61 (cot δ_dış − cot δ_iç = 0,311; tam Ackermann 0,505)', 'Hesap'],
        ['Simit', 'Ø320, çabuk sökme göbeği', 'Katalog'],
        ['Aktüatör', 'NEMA 23 step motor + elektromanyetik kavrama (enerjisiz açık)', 'Envanter + tedarik'],
        ['Geri besleme', 'AS5048A 14 bit (0,022°) kolon açısı', 'Envanter'],
        ['Kontrol', 'Kart #3: 50 Hz konum çevrimi, CAN 0x130/0x131', 'Cilt 2'],
        ['Hedef doğruluk / tepki', '±0,5° teker açısı; tam kilitten kilide ≤ 1,5 s', '[[Ürün seçiminden sonra ölçülecek]]'],
    ], [5, 7.5, 3.5])
    b.p('Gerekli kolon torku, ön aks yükü ve lastik–zemin sürtünmesiyle duran araçta en yüksektir; step motor ve redüksiyon oranı '
        'bu torkun en az iki katı tutma torkuyla seçilecek ve ilk montajda kolon torku el dinamometresiyle ölçülecektir (T-K3).')
    b.sekil_yan([S('rapor/sunum/direksiyon_hatti.png'), S('rapor/sunum/kabin_ust.png')], 7.3, 'Direksiyon hattı: simit, kolon, kardan, kremayer (solda); kabin üstten (sağda)', yuk=5.2)
    b.sekil_ekle(S('rapor/sekil_v2/direksiyon.png'), 15.5, 'Kremayer–teker açısı ve boşluk taraması (hesap)')
    b.h2('Fren Sistemi (Brake-by-Wire)')
    b.p('Fren iki devreli hidrolik disk frendir (4 × Ø160 mm). Sürücü pedalı 4:1 oranla birinci ana merkezi (MC1) rijit bir itme '
        'çubuğuyla iter. Otonom modda fren kartı bir 12 V DC dişli motoru H-köprüyle sürer; motor bilyalı vidalı mille ikinci ana '
        'merkezi (MC2) iter. İki ana merkezin ön ve arka çıkışları mekik valflerde birleşir: hangi kaynağın basıncı yüksekse o devreye '
        'geçer. Böylece otonom fren pedal hattını kesmez ve sürücü her an daha güçlü frenleyebilir. İki basınç sensörü kapalı çevrim '
        'kontrolü ve hata tespiti sağlar.')
    b.tablo_ekle('Fren tasarım değerleri (hesap)', ['Büyüklük', 'Değer'], [
        ['Hedef yavaşlama / dinamik ön aks payı', '0,8 g / %59,4'], ['Toplam fren torku', '472,6 N·m (teker başı ön 140,3, arka 96,0 N·m)'],
        ['Hat basıncı ön / arka', '52,5 / 36,0 bar'], ['Ana merkez itmesi / pedal kuvveti', '1039 N / 260 N'],
        ['Otonom fren (0,3 g / 0,8 g)', '97 / 260 N pedal eşdeğeri'], ['Park freni (%20 eğim)', '115,9 N·m toplam'],
        ['Simülasyon (MuJoCo)', '30 km/sa’ten duruş 1,01 s, ortalama 0,85 g'],
    ], [7, 9])
    b.sekil_ekle(S('elektrik/fren_v1.png'), 15.5, 'Fren sistemi şeması: pedal MC1, motorlu MC2, mekik valfler ve devreler')
    b.h2('Aktarma Organları ve Throttle-by-Wire')
    b.p('Tahrik, redüksiyonu ve açık diferansiyeli tek gövdede birleştiren 48 V 1000 W fırçasız motordur (çıkış 450 d/dk, 7,5 kg). '
        'Gövde iki 6 mm 6061 asma plakasıyla şasedeki kulaklara bağlanır. Her yanda iç ve dış kardan mafsal, kayar kovanlı ara mil ve '
        'Ø28 kamalı göbek bağlantısı vardır; ±25 mm teker hareketinde en büyük mafsal açısı 5,38°, en büyük boy değişimi 1,48 mm’dir. '
        'Motor tepkisi altında (96 N·m tepe) şase kulaklarında en düşük SF 3,35’tir.')
    b.p('**Throttle-by-wire:** Gaz pedalı mekanik olarak motora bağlı değildir; pedaldaki Hall açı sensörü araç kartına (kart #1) girer. '
        'Kart, sürücü pedalı ile otonom bilgisayarın gaz komutunu birleştirir ve SEM-G4 sürücüsüne UART üzerinden 50 Hz dijital tork/hız '
        'komutu gönderir. Sürücü pedala bastığında veya freni kullandığında otonom komut yok sayılır. Analog pedal taklidi yoktur; bu '
        'nedenle pedal kablosu koptuğunda (bant dışı değer) gaz sıfırlanır.')
    b.sekil_ekle(S('rapor/sekil_v2/aks.png'), 15.5, 'Yarım aks mafsal açısı ve boy değişimi, ±25 mm teker hareketi (hesap)')
    b.h2('Kabin, Sürücü ve Gösterge Paneli')
    b.p('Koltuk sürücü kalıbından cam elyaf kabuk ve EPP köpükten yapılır; kemer FIA 8853-2016 sınıfı 5 noktalıdır ve kulaklar '
        'şaseye kaynaklıdır. Kask ile çatı arasında 125,8 mm, kask ile en yakın boru arasında 131,2 mm boşluk vardır. Motor bölmesi '
        '1 mm alüminyum bölme sacı ve seramik yünüyle kabinden ayrılır. 7" Nextion gösterge ekranı simidin üst açıklığından tamamen '
        'görünecek şekilde yerleştirilmiştir (göz ışını taramasıyla doğrulandı); otonom durum, hız, enerji ve hatalar bu ekranda gösterilir.')
    b.sekil_yan([S('rapor/sunum/koltuk_kemer.png'), S('rapor/panel/surucu_gozunden.png')], 7.3, 'Koltuk ve 5 noktalı kemer (solda); sürücü gözünden gösterge (sağda)')
    b.h2('Kütle ve Ağırlık Merkezi')
    b.p('Toplam kütle 70 kg sürücüyle 219,4 kg, sürücüsüz 149,4 kg’dır. Dış kabuk (20 kg) ve kapılar (2 × 3,8 kg) henüz tasarlanmadığı '
        'için tahmindir. Ön aks yükü %43,2, ağırlık merkezi zeminden 417 mm’dir. Otonom donanımın (Jetson, LiDAR, kamera, direk) '
        'yaklaşık 4 kg’lık ek kütlesi ağırlık merkezini [[≈ 10 mm]] yükseltir; kabuk tasarımıyla birlikte tablo güncellenecektir.')
    b.sekil_ekle(S('rapor/sekil_v2/kutle.png'), 14, 'Alt sistemlere göre kütle dağılımı (kg)')
    b.h2('Malzeme Listesi (Özet)')
    b.tablo_ekle('Başlıca parçalar, malzemeleri ve imalat yöntemleri', ['Parça', 'Ad.', 'Malzeme', 'İmalat'], [
        ['Şase boruları', '105', 'EN AW-6061-T6 dikişsiz boru Ø30×2', 'CNC boru lazeri / balık ağzı + TIG'],
        ['Kulak ve braketler', '37', 'EN AW-6061-T651 levha 5–10 mm', 'Lazer kesim + TIG'],
        ['Taban ve bölme sacı', '4', 'EN AW-5754-H22 1 mm', 'Abkant, perçin; bölme arkasında seramik yünü'],
        ['Salıncaklar', '8', 'E355+N dikişsiz çelik boru Ø25×2,5 / Ø20×2', 'Fikstürde kaynak'],
        ['Porya / kollu merkez', '4 / 4', 'EN AW-7075-T651', '5 eksen / 3 eksen CNC'],
        ['Göbek flanşı, aks milleri', '4 / 2 set', '42CrMo4 +QT', 'Torna, freze, kama'],
        ['Fren diski', '4', 'X30Cr13 paslanmaz, Ø160 × ≥ 3 mm', 'Hazır / lazer + taşlama'],
        ['Coilover', '4', 'DNM Burner RCP2S', 'Hazır ürün'],
        ['Kremayer, kardan, simit', '1 set', 'Hazır ürün', '—'],
        ['Koltuk kabuğu', '1', 'Cam elyaf / epoksi + EPP köpük', 'Kalıpta el yatırması'],
        ['Akü tepsisi / kutusu', '1 / 1', 'S235 çelik sac 1,5 mm / saydam PC 3 mm', 'Bükme / ısıl şekillendirme'],
        ['Motor asma plakası', '2', 'EN AW-6061-T651 6 mm', 'Lazer / su jeti'],
        ['Sensör direği', '1', '[[6061-T6 boru + levha]]', '[[Kabuk tasarımıyla kesinleşecek]]'],
    ], [4, 1.3, 5.7, 5], size=9)
    b.h2('Elektronik Mimari ve Fiziksel Arayüzler')
    b.p('Elektronik mimari Bölüm 6’da ayrıntılandırılmıştır. Mekanik açıdan elektronik bileşenler üç bölgede toplanır: (1) arka bölme '
        '(akü, SEM-G4, kontaktör ve sigorta kutusu, DC-DC, Jetson), (2) burun ve pedal kutusu (fren kartı, fren motoru, pedal '
        'sensörleri), (3) kabin önü (araç kartı, direksiyon kartı, Nextion, acil durdurma). 48 V güç hatları şasenin sağ alt borusu, '
        'sinyal ve CAN hatları sol taraftan geçer.')
    b.tablo_ekle('Alt sistemler arası fiziksel arayüzler', ['Arayüz', 'Taraflar', 'Fiziksel bağlantı'], [
        ['Motor–şase', 'Motor gövdesi ↔ P2 kulakları', 'İki 6 mm asma plakası, M8 10.9 (25 N·m), uç kelepçesi'],
        ['Aks–göbek', 'Diferansiyel çıkışı ↔ arka göbek', 'Kardanlı yarım aks, kayar kovan, Ø28 kamalı göbek, taçlı somun'],
        ['Step motor–kolon', 'Direksiyon kartı ↔ kolon', 'Kolona kelepçeli braket, elektromanyetik kavrama, kolon enkoderi'],
        ['Fren motoru–MC2', 'Fren kartı ↔ hidrolik', 'Pedal kutusu braketi, bilyalı vidalı mil, mekik valf bloğu'],
        ['Akü–şase', 'Paket ↔ arka bölme', '1,5 mm çelik tepsi, şase borularına cıvatalı, saydam PC kapak'],
        ['Elektronik kutusu', 'SEM-G4, K1/F1 ↔ bölme sacı', 'Bölme sacının arkasında cıvatalı kutular, titreşim pulları'],
        ['Jetson', 'ICS ↔ arka bölme', 'Titreşim izolatörlü alüminyum plaka, hava akışı yönünde'],
        ['Sensör direği', 'LiDAR + kamera ↔ çatı halkası', '[[Ø30 borulara kelepçeli direk; LiDAR tepede, kamera önde]]'],
        ['Kablo geçişleri', 'Demet ↔ şase/sac', 'Lastik gromet, 150 mm’de bir kablo bağı, ayrı 48 V / sinyal güzergâhı'],
    ], [3.3, 4.7, 8], size=9)

    # 6 ------------------------------------------------------------------
    b.h1('Donanım Mimarisi')
    b.p('Donanım üç katmandan oluşur: güç (akü, koruma, dağıtım), araç kontrolü (SEM-G4 ve üç STM32 kartı, CAN omurgası) ve otonom '
        'sistem (Jetson AGX Orin ve sensörler). Enerji akışı: akü → paket içi BMS → ana sigorta F1 → kontaktör K1 → akım/enerji ölçer → '
        '(a) SEM-G4 ve motor, (b) 48→12 V DC-DC ve bütün yardımcı sistemler. K1 açıldığında bütün araç elektriği enerjisiz kalır.')
    b.sekil_ekle(S('elektrik/mimari_v1.png'), 14.5, 'Güç ve kontrol mimarisi (v1)')
    b.h2('Güç Dağıtımı')
    b.tablo_ekle('Güç bütçesi (otonom modda)', ['Tüketici', 'Gerilim', 'Sürekli (W)', 'Tepe (W)', 'Not'], [
        ['Jetson AGX Orin 64 GB', '12 V', '30', '60', '30 W güç modu'], ['Hesai JT128 LiDAR', '12 V', '[[10]]', '[[15]]', 'Datasheet ile teyit edilecek'],
        ['ZED 2i', '5 V (USB)', '2', '2', 'Jetson USB üzerinden'], ['GNSS + IMU', '5 V', '1', '1', ''],
        ['Ağ anahtarı', '12 V', '3', '5', 'LiDAR + telemetri'], ['Nextion 7"', '5 V', '2', '2', ''],
        ['STM32 kartları (3)', '12→3,3 V', '1,5', '2', 'Kart başı ≈ 0,5 W'], ['Step sürücü + kavrama', '12 V', '8', '25', 'Tutma akımı azaltılmış'],
        ['Fren motoru', '12 V', '1', '90', 'Yalnız fren anında'], ['SEM-G4 lojik, BMS, K1 bobini', '48 V', '4', '5', ''],
        ['Turuncu otonom lambası', '12 V', '0', '6', 'Yalnız otonom durumda'],
        ['**Toplam**', '', '**≈ 63**', '**≈ 213**', 'DC-DC %92 verimle girişte ≈ 68 W'],
    ], [4.5, 2.2, 2.2, 2, 5.1], size=9)
    b.tablo_ekle('Sigorta tablosu', ['Kod', 'Devre', 'Değer', 'Tip / not'], [
        ['F1', 'Ana 48 V', '40 A', 'DC ≥ 80 V, ANL/MEGA; akü + kutbuna ≤ 300 mm'], ['F2', 'DC-DC girişi', '5 A', 'DC 80 V bıçak'],
        ['F3', 'Jetson', '7,5 A', '12 V bıçak'], ['F4', 'LiDAR + ağ anahtarı', '3 A', '12 V bıçak'], ['F5', 'Fren motoru', '10 A', '12 V bıçak'],
        ['F6', 'Step sürücü', '5 A', '12 V bıçak'], ['F7', 'Araç kartı + Nextion', '2 A', '12 V bıçak'], ['F8', 'K1 bobin zinciri', '1 A', 'DC 80 V'],
    ], [1.5, 4.5, 2, 8], size=9)
    b.h2('Batarya ve Batarya Yönetim Sistemi')
    b.p('Batarya 45 adet 32700 LiFePO4 hücreden (6 Ah) 15 seri × 3 paralel dizilimle oluşur. LFP kimyası, termal kaçak riskinin düşük '
        'olması nedeniyle seçilmiştir. BMS paket içindedir; hücre gerilimi, paket akımı ve sıcaklığına göre paketi keser ve izin kontağı '
        'K1 bobin zincirine seri bağlıdır. BMS verileri (varsa CAN çıkışından) araç kartına ve oradan ekrana ve Jetson’a aktarılır.')
    b.tablo_ekle('Batarya paketi', ['Büyüklük', 'Değer'], [
        ['Dizilim', '15s3p, 45 hücre (HDA 32700 LFP 6000 mAh)'], ['Gerilim nominal / maks / min', '48,0 / 54,75 / 37,5 V'],
        ['Kapasite / enerji', '18 Ah / 864 Wh'], ['Sürekli akım', '≈ 54 A (hücre başı ≈ 3C, TAHMİN)'],
        ['İç direnç (hücre + bağlantı)', '≈ 62 mΩ; 6 A’de 2,2 W, 40 A’de 99 W kayıp'], ['Kütle', '≈ 9,8 kg (tepsi dahil)'],
        ['Muhafaza', '1,5 mm çelik tepsi + 3 mm saydam polikarbonat kutu'], ['Otonom modda menzil (tahmin)', '[[≈ 864 Wh / (tahrik + 68 W yardımcı) → görev süresiyle hesaplanacak]]'],
    ], [6, 10])
    b.sekil_ekle(S('elektrik/gorsel/aku_paketi.png'), 9, 'Akü paketi CAD modeli')
    b.h2('Motor Sürücü SEM-G4')
    b.p('SEM-G4, takımımızın tasarladığı [3, 22] 48 V / 1 kW üç fazlı motor sürücüsüdür (rev 0.2). Hall destekli alan yönelimli kontrol (FOC) '
        'ile çalışır; tork, hız ve görev oranı modlarını destekler ve her sürüşün akım, sıcaklık, hız ve enerji verisini kaydeder. Robotaksi '
        'için önemli özelliği, araç kartından gelen komutun 200 ms kesilmesi durumunda köprüyü kendiliğinden kapatmasıdır.')
    b.tablo_ekle('SEM-G4 özellikleri', ['Özellik', 'Değer'], [
        ['MCU', 'STM32G474RET6 (dahili OPAMP akım ölçümü, komparatör + DAC ile donanım aşırı akım kesmesi)'],
        ['Güç katı', '6 × BSC035N10NS5 (100 V, 3,5 mΩ), 3 × LM5109B, 3 × 1 mΩ Kelvin şönt'],
        ['Kontrol', 'Hall destekli FOC, 20 kHz merkez hizalı PWM, 300 ns ölü zaman'],
        ['Haberleşme', 'UART 230400 (COBS + CRC16), CAN (TJA1051), SWD'],
        ['Korumalar', 'Faz akımı 40 A (ilk denemelerde 25 A), donanım kesme ≈ 60 A; aşırı gerilim 58 V; düşük gerilim 32 V; MOSFET 105 °C; haberleşme bekçisi 200 ms'],
        ['Kart / kutu', '140 × 100 mm, 4 katman; kutu 150 × 110 × 40 mm; ≈ 300 g'],
        ['Doğrulama (simülasyon)', 'Netlist 228 bileşen, DRC 0 ihlal, SPICE 20/22, birim testleri 612/612, sanal sürüş 41/41'],
    ], [3.5, 12.5], size=10)
    b.sekil_ekle(S('rapor/elektronik/pcb_on_yuz.png'), 10, 'SEM-G4 rev 0.2 baskılı devre kartı, üst yüz (KiCad)')
    b.h2('Kontrol Kartları ve Haberleşme')
    b.p('Üç STM32F103CBT6 kartı görevlerine göre ayrılmıştır ve 500 kbit/s CAN omurgasına bağlıdır (iki uçta 120 Ω sonlandırma: '
        'Jetson USB-CAN arayüzü ve direksiyon kartı). Her kart, CAN’den hedef mesajı 100 ms gelmezse kendi aktüatörünü güvenli duruma alır.')
    b.tablo_ekle('Kontrol kartları', ['Kart', 'Girişler', 'Çıkışlar', 'Haberleşme'], [
        ['#1 Araç (gaz)', 'Gaz pedal sensörü, sürücü müdahale düzenekleri, mod butonları, kontak', 'SEM-G4 izin (ESTOP_IN), korna, otonom durum', 'UART-SEM-G4, UART-Nextion, CAN'],
        ['#2 Fren', 'Fren pedal sensörü, 2 basınç sensörü (0–100 bar), motor akımı, sınır anahtarı', 'H-köprü PWM (fren motoru), stop lambası', 'CAN'],
        ['#3 Direksiyon', 'AS5048A kolon enkoderi, kremayer konumu (yedek pot)', 'STEP/DIR/EN, kavrama rölesi', 'CAN'],
    ], [2.6, 5.6, 4.6, 3.2], size=9)
    b.tablo_ekle('CAN mesaj sözlüğü (taslak)', ['ID', 'Mesaj', 'Yön', 'Hız', 'İçerik'], [
        ['0x100', 'HOST_CMD', 'Jetson → #1', '20 Hz', 'Gaz ‰, fren hedefi (bar), direksiyon açısı, enable, sayaç + sağlama'],
        ['0x101', 'HOST_MODE', 'Jetson → #1', 'olay', '0 manuel / 1 otonom'],
        ['0x110', 'VC_STATUS', '#1 → Jetson', '20 Hz', 'Mod, hatalar, sürücü müdahalesi, pedal, hız'],
        ['0x120 / 0x121', 'FREN_HEDEF / DURUM', '#1 → #2 / #2 → hepsi', '50 Hz', 'Basınç hedefi ve izin / basınç ön-arka, akım, hata'],
        ['0x130 / 0x131', 'DIR_HEDEF / DURUM', '#1 → #3 / #3 → hepsi', '50 Hz', 'Açı hedefi, kavrama / açı, kavrama, hata'],
        ['0x140', 'SEM_TLM', '#1 → hepsi', '10 Hz', 'Vbus, akım, devir, durum (odometri için)'],
        ['0x180', 'BMS', 'BMS → #1', '1 Hz', 'SoC, hücre min/maks, sıcaklık'],
    ], [2.2, 3.2, 3.1, 1.5, 6], size=9)
    b.h2('Yapay Zekâ Bilgisayarı')
    b.p('Ana bilgisayar NVIDIA Jetson AGX Orin 64 GB’tır [19] (12 çekirdekli ARM CPU, 2048 CUDA çekirdekli Ampere GPU, 275 TOPS). '
        '12 V’tan beslenir ve 30 W güç modunda çalışır. Seçim gerekçeleri: (1) TensorRT ile YOLO ve segmentasyon ağlarını FP16 olarak '
        'gerçek zamanlı çalıştırması, (2) gömülü ve titreşime dayanıklı olması, (3) araç bataryasından doğrudan beslenebilmesi, (4) ROS 2 ve '
        'ZED/Hesai sürücülerinin desteklenmesi. Veri kaydı için NVMe SSD [[kapasite]] kullanılır. Bilgisayar araç kontrolüne yalnız CAN '
        'üzerinden hedef gönderir; aktüatörleri doğrudan sürmez, böylece bilgisayar kilitlense bile kartlar zaman aşımıyla güvenli duruma geçer.')
    b.h2('Sensörler')
    b.tablo_ekle('Sensörler ve arayüzleri', ['Sensör', 'Model', 'Arayüz / hız', 'ROS 2 konusu', 'Görev'], [
        ['3B LiDAR', 'Hesai JT128', 'Ethernet, 10 Hz', '/lidar/points', 'Engel, slalom konisi, haritalama, NDT lokalizasyon'],
        ['Stereo kamera', 'ZED 2i', 'USB 3, 30 Hz', '/zed/image, /zed/depth', 'Tabela, ışık, şerit, yaya; derinlik'],
        ['GNSS', 'u-blox ZED-F9P', 'USB, 10 Hz', '/gnss/fix', 'Mutlak konum (RTK varsa cm)'],
        ['IMU', 'BNO085 + ZED 2i dahili', 'I2C/USB, 100 Hz', '/imu/data', 'Yönelim, açısal hız'],
        ['Teker odometrisi', 'Motor hall (SEM-G4)', 'CAN 0x140, 10 Hz', '/odom_wheel', 'Hız ve yol'],
        ['Direksiyon açısı', 'AS5048A', 'CAN 0x131, 50 Hz', '/steer_angle', 'Bisiklet modeli odometrisi, kontrol geri beslemesi'],
        ['Ultrasonik × 6', 'JSN-SR04T', 'Kart #1, 10 Hz', '/ultrasonic/*', 'Park ve yakın alan'],
        ['Fren basıncı × 2', '0–100 bar', 'Kart #2, 50 Hz', '/brake_state', 'Otonom fren kapalı çevrimi'],
    ], [2.6, 3, 2.9, 3, 4.5], size=9)
    b.p('LiDAR ve kamera, çatı halkasına bağlanan alüminyum bir direk üzerinde birlikte durur; LiDAR tepede, kamera onun önünde ve '
        'altındadır. Kamera iç parametreleri fabrika kalibrasyonundan alınır [20, 21]; LiDAR–kamera dış kalibrasyonu dama tahtası hedefle, '
        'LiDAR–IMU kalibrasyonu sürüş verisiyle yapılır. Sensör görüş alanları Şekil 6.4’te gösterilmiştir.')
    b.sekil_ekle(F('fov.png'), 14, 'Sensör görüş alanları (üstten)')
    b.h2('Kablosuz Haberleşme')
    b.p('Araç kablosuz olarak **hiçbir sürüş komutu almaz**. İki kablosuz bağlantı vardır: (1) yarışma tarafından istenen uzaktan '
        'acil durdurma alıcısı (UMS); bu alıcının normalde kapalı kontağı K1 bobin zincirine seri bağlıdır, sinyal kaybında da araç durur '
        '[[UMS-1 bağlantı ayrıntıları 2027 şartnamesine göre teyit edilecek]]. (2) Araç üzerindeki Wi-Fi erişim noktası üzerinden yer '
        'istasyonuna yalnız izleme amaçlı telemetri (Foxglove/rosbridge: hız, mod, sensör sağlığı, kamera görüntüsü). Bütün veriler araçta '
        'rosbag2 ile kaydedilir.')
    b.h2('Harness Diyagramı')
    b.p('Şekil 6.5 bütün güç, veri ve acil durdurma bağlantılarını gösterir. Kablo kesitleri akım ve boy hesabıyla seçilmiş, boylar '
        'bileşen konumları arasındaki eksen güzergâhı × 1,15 + 250 mm servis payıyla hesaplanmıştır (toplam ≈ 36,5 m).')
    b.sayfa()
    b.sekil_ekle(F('harness.png'), 13.6, 'Harness diyagramı: kablo kodları, kesitler ve sigortalar (sayfa yatay okunur)', dondur=True)
    b.tablo_ekle('Kablo listesi (ön tasarım)', ['No', 'Kaynak → hedef', 'İşlev', 'Kesit', 'Boy (m)', 'Koruma'], [
        ['W01', 'Akü (+) → F1/K1 kutusu', '48 V ana hat', '4 mm²', '0,57', 'F1 40 A'], ['W04', 'Ölçer → SEM-G4', '48 V sürücü beslemesi', '4 mm²', '0,91', 'F1'],
        ['W05', 'SEM-G4 → motor', '3 faz U/V/W', '3 × 4 mm²', '0,65', '—'], ['W06', 'SEM-G4 → motor', 'Hall + NTC', '6 × 0,25 mm² ekranlı', '0,65', '—'],
        ['W07', 'Ölçer → DC-DC', '48 V yardımcı', '1 mm²', '0,94', 'F2 5 A'], ['W08', 'DC-DC → Jetson', '12 V bilgisayar', '1,5 mm²', '0,48', 'F3 7,5 A'],
        ['W09', 'DC-DC → çatı', '12 V LiDAR', '0,75 mm²', '2,45', 'F4 3 A'], ['W10', 'Jetson → çatı', 'Ethernet + USB 3', 'Cat6 + USB3', '2,35', '—'],
        ['W11', 'DC-DC → fren kartı', '12 V fren motoru', '1,5 mm²', '2,79', 'F5 10 A'], ['W13', 'DC-DC → direksiyon kartı', '12 V step', '1 mm²', '2,32', 'F6 5 A'],
        ['W15', 'DC-DC → araç kartı', '12 V kontrol + ekran', '0,75 mm²', '1,95', 'F7 2 A'], ['W16', 'Araç kartı → SEM-G4', 'UART + ESTOP_IN', '4 × 0,25 mm² ekranlı', '2,15', '—'],
        ['W18–W20', 'Jetson → #1 → #2 → #3', 'CAN omurgası', '2 × 0,25 mm² bükümlü + ekran', '4,32', '—'],
        ['W22–W23', 'İç / dış acil stop → K1', 'Bobin zinciri (NC seri)', '2 × 0,75 mm²', '3,32', 'F8 1 A'],
        ['W24', 'Jetson → otonom lambası', 'Lamba', '2 × 0,5 mm²', '2,42', '—'],
    ], [1.6, 4, 3.6, 3.2, 1.4, 2.2], size=9)

    # 7 ------------------------------------------------------------------
    b.h1('Yazılım Mimarisi')
    b.p('Otonom yazılım Jetson AGX Orin üzerinde Ubuntu 22.04 (JetPack 6) ve ROS 2 Humble [5] ile çalışır. Katmanlar: sensör sürücüleri, '
        'algılama, haritalama ve lokalizasyon, planlama, kontrol ve güvenlik izleyici. Düğümler arası haberleşme ROS 2 konuları ile, '
        'zaman açısından kritik algılama düğümleri tek süreçte bileşen (composable node) olarak çalışır. Gömülü kartlarda (STM32) '
        'aktüatör çevrimleri C ile yazılmıştır.')
    b.sekil_ekle(F('yazilim.png'), 13.5, 'ROS 2 yazılım mimarisi ve veri akışı')
    b.tablo_ekle('Yazılım altyapısı', ['Teknoloji', 'Sürüm', 'Kullanım'], [
        ['Ubuntu / JetPack', '22.04 / 6.x', 'İşletim sistemi, CUDA, TensorRT'], ['ROS 2', 'Humble', 'Yazılım çatısı, kayıt (rosbag2)'],
        ['Ultralytics YOLO + TensorRT', 'v8 / 11', 'Nesne, tabela, ışık tespiti'], ['PyTorch', '2.x', 'Model eğitimi'],
        ['OpenCV', '4.x', 'Görüntü işleme, kuşbakışı dönüşüm'], ['PCL, Patchwork++', '—', 'Nokta bulutu işleme, zemin ayrıştırma'],
        ['FAST-LIO2, ndt_omp', '—', 'Haritalama, harita eşleme'], ['robot_localization', 'Humble', 'EKF füzyonu'],
        ['Lanelet2', '—', 'Şerit ağı ve rota'], ['MuJoCo, RViz2, Foxglove', '—', 'Simülasyon ve görselleştirme'],
    ], [5, 3, 8])
    b.h2('Algılama')
    b.h3('Nesne, Trafik Tabelası ve Trafik Işığı Tespiti')
    b.p('ZED 2i sol kamera görüntüsü (1280×720, 30 Hz) YOLO ağına [6] girer. Ağ; trafik tabelaları, trafik ışığı durumları (kırmızı, sarı, '
        'yeşil), yaya, araç ve koni sınıflarını tek modelde tespit eder. Model TensorRT FP16’ya dönüştürülür; hedef gecikme ≤ 50 ms’dir. '
        'Her tespitin mesafesi derinlik haritasından ve LiDAR izdüşümünden alınır. Yanlış tespiti azaltmak için bir tabela ancak en az 3 '
        'ardışık karede ve ≥ 0,6 güvenle görüldüğünde durum makinesine iletilir; ışık rengi için de aynı zamansal oylama uygulanır.')
    b.tablo_ekle('Tespit sınıfları ve araç aksiyonu', ['Sınıf grubu', 'Örnekler', 'Araç aksiyonu'], [
        ['Düzenleyici tabelalar', 'Dur, girilmez, hız sınırı, yön (sağa/sola/ileri), park yasağı', 'Hız profili, rota kısıtı, durma'],
        ['Bilgi tabelaları', 'Durak, park alanı, yaya geçidi', 'Durak/park görevi, yavaşlama'],
        ['Trafik ışığı', 'Kırmızı, sarı, yeşil', 'Dur / yavaşla / geç'],
        ['Yaya ve araç', 'Yaya, binek araç', 'TTC’ye göre yavaşlama veya duruş'],
        ['Koni ve bariyer', 'Trafik konisi, engel', 'Slalom, şerit değiştirme'],
    ], [3.5, 7.5, 5])
    b.h3('Şerit Takibi')
    b.p('Şerit çizgileri hafif bir anlamsal segmentasyon ağıyla (ör. ENet/YOLO-seg) piksel düzeyinde çıkarılır. Maske, kamera yüksekliği '
        've açısından hesaplanan homografiyle kuşbakışına dönüştürülür; her şerit çizgisine 2. derece polinom uydurulur. Şerit merkezi, '
        'eğriliği ve aracın yanal sapması 30 Hz’de yayınlanır. Bu ölçüm haritadaki şerit merkeziyle EKF içinde birleştirilir; böylece '
        'çizginin silik olduğu bölgelerde araç harita şeridiyle devam eder. 2026’da kullanılan eşikleme tabanlı OpenCV yöntemi yedek olarak korunur.')
    b.h3('LiDAR ile Engel Tespiti ve Takibi')
    b.p('Nokta bulutundan Patchwork++ [7] ile zemin ayrılır; kalan noktalar sürülebilir alan içinde Öklid kümelemesiyle nesnelere bölünür. '
        'Her kümeye yönlü sınırlayıcı kutu oturtulur, kareler arası eşleme Macar algoritmasıyla [23], durum kestirimi sabit hızlı Kalman '
        'filtresiyle yapılır. Hızı 0,3 m/s’nin altındaki nesneler statik, üstündekiler dinamik sayılır. Kamera tespitleri LiDAR kümelerine '
        'izdüşümle eşlenir; böylece nesnenin sınıfı kameradan, konumu ve hızı LiDAR’dan alınır.')
    b.h2('Veri Setleri ve Model Eğitimi')
    b.p('2026’da oluşturduğumuz veri seti [4] (35 tabela sınıfı, sınıf başına 300+ kare; 3 sınıf trafik ışığı) bu yıl Vaccino’nun kendi '
        'kamerası ve montaj açısıyla toplanan görüntülerle genişletilecektir. Videolardan kare ayıran ve etiket aktaran takım aracı '
        'kullanılır. Eğitimde parlaklık, bulanıklık, perspektif ve kısmi örtme artırımları uygulanır; veri %70/20/10 eğitim/doğrulama/test '
        'olarak sahne bazında ayrılır (aynı videodan kareler iki kümeye düşmez).')
    b.tablo_ekle('Veri setleri', ['Veri seti', 'İçerik', 'Kullanım'], [
        ['Vaccino 2026 tabela/ışık seti', '35 tabela sınıfı, 3 ışık sınıfı; etiketli kareler', 'Ön eğitim ve karşılaştırma'],
        ['Vaccino 2027 araç seti', 'Araç kamerasıyla pist ve okul çevresinde çekim [[kare sayısı]]', 'İnce ayar ve test'],
        ['COCO', 'Yaya, araç sınıfları', 'Ön eğitimli ağırlıklar'],
        ['Açık şerit veri setleri (ör. CULane, TuSimple)', 'Şerit çizgisi etiketleri', 'Şerit ağının ön eğitimi'],
        ['Simülasyon görüntüleri', 'Sentetik tabela/ışık sahneleri', 'Nadir durumlar (gece, ters ışık)'],
    ], [5, 6.5, 4.5])
    b.p('Başarı ölçütleri: tabela ve ışık için mAP@0,5 ≥ %85 ve test setinde kırmızı ışık kaçırma oranı ≤ %1; yaya için kesinlik ≥ %90. '
        '[[2027 eğitim sonuçları (mAP, karışıklık matrisi, Jetson üzerinde FPS) buraya eklenecek.]]')
    b.h2('Haritalama ve Lokalizasyon')
    b.p('Yarışma pisti önce manuel sürüşle kaydedilir ve FAST-LIO2 (LiDAR-IMU odometrisi) [8] ile nokta bulutu haritası çıkarılır. Harita '
        'üzerine Lanelet2 [11] formatında şerit, durak, park alanı ve durma çizgileri işlenir. Sürüşte NDT harita eşleme [9] 10 Hz’de konum verir; '
        'EKF (robot_localization) [10] bu konumu RTK GNSS, IMU, teker odometrisi ve direksiyon açısıyla birleştirerek 50 Hz’de yayınlar. '
        'NDT eşleme skoru eşik altına düşerse EKF yalnız odometri ve GNSS ile devam eder, araç yavaşlatılır.')
    b.tablo_ekle('Lokalizasyon füzyonu', ['Kaynak', 'Veri', 'Hız', 'EKF’deki rolü'], [
        ['NDT (LiDAR + harita)', 'Konum + yönelim', '10 Hz', 'Ana mutlak konum'], ['RTK GNSS', 'Enlem/boylam', '10 Hz', 'Mutlak konum (yedek)'],
        ['IMU', 'Açısal hız, ivme', '100 Hz', 'Tahmin adımı'], ['Teker + direksiyon', 'Hız, sapma hızı (bisiklet modeli)', '50 Hz', 'Odometri'],
        ['ZED görsel odometri', 'Göreli hareket', '30 Hz', 'Ek doğrulama'],
    ], [4, 4.5, 2, 5.5])
    b.h2('Planlama')
    b.p('**Global planlama:** Lanelet2 şerit ağında görev noktalarından (duraklar, park alanı, bitiş) geçen rota A* ile bulunur. '
        '**Davranış planlama:** hiyerarşik sonlu durum makinesi (Şekil 7.2) algı ve rota bilgisine göre aktif görevi seçer ve hız profilini belirler. '
        '**Yerel planlama:** Frenet çerçevesinde örneklenen aday yörüngeler [12] engel mesafesi, yanal sapma ve konfor maliyetiyle değerlendirilir; '
        'park manevrası için Hybrid A* (Reeds-Shepp) kullanılır [13].')
    b.sekil_ekle(F('fsm.png'), 13, 'Davranış planlama durum makinesi')
    b.h2('Kontrol')
    b.p('Yanal kontrolde düşük hızda Pure Pursuit [14] (ileri bakış mesafesi hıza bağlı), yüksek hızda kinematik bisiklet modelli MPC '
        'kullanılır. Boyuna kontrol PID + ileri besleme ile hız profilini izler; gerekli yavaşlama 0,15 g’yi aşarsa fren basıncı '
        'hedefi üretilir. Jetson 20 Hz’de gaz, fren basıncı ve direksiyon açısı hedefini CAN’e yazar. Kartlar 50 Hz’de kapalı çevrim '
        'kontrol yapar: fren basıncı PI, direksiyon konum P + hız sınırlı; gaz SEM-G4’ün akım çevrimine iletilir. Komutlar fiziksel '
        'sınırlarla kırpılır (açı ±29,5°, açı değişim hızı, basınç ≤ 60 bar).')
    b.h2('Görevlerin Gerçekleştirilmesi')
    b.tablo_ekle('Görev–sensör–algoritma matrisi', ['Görev', 'Birincil sensör', 'Algoritma', 'Kontrol çıkışı'], [
        ['Şerit takibi', 'ZED 2i + harita', 'Şerit segmentasyonu + EKF + Pure Pursuit/MPC', 'Direksiyon açısı'],
        ['Tabela tanıma', 'ZED 2i', 'YOLO + zamansal oylama', 'Durum makinesi aksiyonu'],
        ['Trafik ışığı', 'ZED 2i', 'YOLO renk sınıfı + durma çizgisi', 'Dur / bekle / geç'],
        ['Durak (yolcu indir/bindir)', 'ZED 2i + harita', 'Tabela + Lanelet2 durak noktası', 'Yanaşma, bekleme, kalkış'],
        ['Park', 'LiDAR + ultrasonik', 'Boşluk doğrulama + Hybrid A*', 'Düşük hızda park yörüngesi'],
        ['Statik engel', 'LiDAR', 'Patchwork++ + kümeleme + Frenet', 'Şerit değiştirme'],
        ['Dinamik engel / yaya', 'LiDAR + ZED 2i', 'Takip + TTC', 'Yavaşlama / tam duruş'],
        ['Slalom', 'LiDAR + ZED 2i', 'Koni kümeleri + Frenet yörüngesi', 'Art arda direksiyon komutu'],
        ['Tünel / GNSS kaybı', 'LiDAR + IMU', 'NDT + odometri', 'Hız sınırı düşürülür'],
    ], [3.2, 3, 5.6, 4.2], size=9)
    b.h2('Sensör Verilerinin İzlenmesi ve Hata Durumları')
    b.p('Sağlık izleyici düğümü bütün sensör ve kart mesajlarının yayın hızını, zaman damgasını ve değer aralığını sürekli denetler. '
        'Veri gelmemesi veya mantık sınırı dışında veri gelmesi durumunda aşağıdaki aksiyonlar uygulanır; her olay Nextion ekranında ve kayıtta görünür.')
    b.tablo_ekle('Veri kontrolleri ve hata aksiyonları', ['Kaynak', 'Kontrol', 'Eşik', 'Aksiyon'], [
        ['LiDAR', 'Yayın hızı, nokta sayısı', '< 8 Hz veya 300 ms veri yok', 'Kontrollü duruş (GÜVENLİ DURUŞ)'],
        ['Kamera', 'Yayın hızı, pozlama', '< 15 Hz veya 300 ms', 'Yavaşla; 1 s sürerse duruş'],
        ['Lokalizasyon', 'NDT skoru, EKF kovaryansı', 'Skor eşik dışı, σ > 0,5 m', 'Hız ≤ 5 km/sa, sürerse duruş'],
        ['GNSS', 'Fix tipi, HDOP', 'Fix yok / HDOP > 3', 'GNSS EKF’ten çıkarılır'],
        ['IMU', 'Değer aralığı, donma', '|ω| > 3 rad/s, sabit değer', 'IMU yok sayılır, uyarı'],
        ['Teker odometrisi', 'GNSS/NDT hızıyla tutarlılık', 'Fark > %20', 'Kayma uyarısı, hız düşür'],
        ['CAN (kartlar)', 'Mesaj sayacı, zaman aşımı', '100 ms', 'Kart kendi aktüatörünü güvenli duruma alır'],
        ['Fren', 'Hedef–ölçülen basınç', '> 5 bar fark 300 ms', 'Otonom durum biter, sürücü uyarılır'],
        ['Direksiyon', 'Komut–enkoder açısı', '> 2° fark 200 ms', 'Kavrama açılır, otonom biter'],
        ['SEM-G4', 'UART bekçisi, akım, sıcaklık', '200 ms / 40 A / 105 °C', 'Köprü kapanır (donanım)'],
        ['Jetson', 'CPU/GPU sıcaklığı, düğüm kalp atışı', '> 85 °C / 500 ms', 'Güvenli duruş'],
    ], [2.6, 4.2, 4.2, 5], size=9)
    b.h2('Simülasyon')
    b.p('Aracın CAD montajından MuJoCo ve ROS 2 (URDF, RViz) modelleri üretilmiştir: dört köşe süspansiyon, Ackermann direksiyon, '
        'diferansiyel ve dört disk fren modele dahildir [17]. Model; statik oturma (ön aks %42,8), hızlanma (ilk saniye 1,03 m/s²), 20 km/sa’te '
        'dönüş (yarıçap 10,15 m, yalpa 1,12°) ve 30 km/sa’ten frenleme (1,01 s, 0,85 g) senaryolarında çalıştırılmıştır. Yazılım ekibi '
        'bu modeli kendi simülasyon ortamına aktarmış, algılama-planlama-kontrol döngüsünü bu ortamda sınamaktadır. '
        '[[Yazılım ekibinin simülasyon ortamı, senaryoları ve sonuçları (tur süresi, şerit sapması, görev başarı oranı) buraya eklenecek.]]')

    # 8 ------------------------------------------------------------------
    b.h1('Özgün Bileşenler')
    b.p('Vaccino v3.1’in hazır bir platforma dayanmayan, tasarımı takımımıza ait bileşenleri ve standart çözümlerle karşılaştırması aşağıdadır.')
    b.tablo_ekle('Özgün bileşenler ve karşılaştırma', ['Bileşen', 'Standart yaklaşım', 'Vaccino çözümü', 'Kazanım'], [
        ['Şase ve süspansiyon', 'Hazır araç veya kart (go-kart) şasesi', 'Alüminyum uzay kafes, dört köşe çift salıncak; FEM, kinematik, çakışma doğrulaması', 'Hafiflik, sensör ve kabin yerleşimi üzerinde tam kontrol'],
        ['Motor sürücü SEM-G4', 'Ticari kontrolcü (ör. Curtis)', '48 V / 1 kW FOC, donanım korumaları, enerji kaydı', 'Kod ve veri bizde; bekçi zamanlayıcıyla güvenlik'],
        ['Brake-by-wire', 'Pedalı iten lineer aktüatör', 'Motorlu ikinci ana merkez + mekik valf, basınç geri beslemesi', 'Pedal hattı serbest; sürücü her zaman öncelikli'],
        ['Steer-by-wire', 'Kremayere bağlı motor', 'Kolonda kavramalı step motor + mutlak enkoder', 'Kavrama açılınca tam mekanik direksiyon'],
        ['Throttle-by-wire', 'Pedal potansiyometresini taklit eden devre', 'Dijital tork komutu (UART), müdahale önceliği', 'Analog hata yok; kopuk kablo = sıfır gaz'],
        ['Kontrol kartları + CAN', 'Tek mikrodenetleyici', 'Görev ayrımlı 3 STM32 + CAN sözlüğü', 'Hata yalıtımı, zaman aşımı güvenliği'],
        ['Göbek grubu', 'Hazır göbek', 'CNC 7075/42CrMo4, FEA ile boyutlandırma', 'Hafif, yarış lastiğine uygun'],
        ['Sürücü arayüzü', 'Ayrı göstergeler', 'Takım tasarımı 7" Nextion sayfaları', 'Otonom durum ve hatalar sürücüye anında görünür'],
        ['Simülasyon modeli', 'Genel araç modeli', 'CAD’den üretilen MuJoCo/URDF modeli', 'Yazılım araç hazır olmadan sınanır'],
    ], [2.8, 3.4, 5.4, 4.4], size=9)
    b.h2('SEM-G4 Motor Sürücü')
    b.p('Robotaksi araçlarında genellikle ticari motor kontrolcüleri kullanılır. SEM-G4’ü kendimiz tasarlamamızın iki nedeni vardır: '
        'otonom sistemin sürücüyle dijital ve doğrulanmış bir protokolle (COBS + CRC16) konuşması ve sürücü davranışının (rampa, akım '
        'sınırı, bekçi zamanlayıcı) tamamen bizim kontrolümüzde olması. Kart simülasyonla doğrulanmıştır; ilk 5 prototip Ocak 2027’de '
        'üretilecek ve akım sınırlı tezgâh testinden geçecektir.')
    b.h2('Mekanik Öncelikli By-Wire Mimarisi')
    b.p('Üç by-wire işlevinin ortak ilkesi, otonom aktüatörün sürücünün mekanik hattına **paralel** bağlanmasıdır: fren için mekik valf, '
        'direksiyon için kavrama, gaz için araç kartındaki öncelik mantığı. Bu sayede bir otonom bileşen arızalandığında araç sıradan, '
        'tamamen mekanik bir araca dönüşür; arıza durumunun güvenli olması ekstra bir donanıma bağlı değildir.')
    b.sekil_ekle(S('elektrik/gorsel/fren_modulu.png'), 12, 'Fren modülü: pedal ana merkezi, motorlu ikinci ana merkez ve hatlar')
    b.h2('Sürücü Arayüzü')
    b.sekil_yan([S('elektrik/nextion/nextion_1_surus.png'), S('elektrik/nextion/nextion_4_otonom.png')], 7.3, 'Nextion sayfaları: sürüş (solda) ve otonom durum (sağda), örnek veri')

    # 9 ------------------------------------------------------------------
    b.h1('Güvenlik')
    b.p('Güvenlik mimarisi birbirinden bağımsız beş katmandan oluşur (Şekil 9.1). Bir katmanın arızası diğerlerini etkilemez; en alt '
        'katman (fiziksel acil durdurma) hiçbir yazılım veya mantık devresi içermez.')
    b.sekil_ekle(F('guvenlik.png'), 14, 'Güvenlik katmanları')
    b.h2('Donanımsal Güvenlik')
    b.p('K1, normalde açık bir DC kontaktördür. Bobini; ana anahtar, iç acil durdurma, dış acil durdurma, UMS alıcısı ve BMS izin '
        'kontaklarından seri geçer. Herhangi bir kontak açıldığında veya tel koptuğunda bobin enerjisiz kalır ve K1 açılır; DC-DC de '
        'K1 sonrasında olduğu için bütün yardımcı sistemler, bilgisayar ve aktüatörler enerjisiz kalır. Bu durumda kavrama açılır '
        '(direksiyon mekanik), fren motoru durur (pedal hattı mekanik) ve araç sürücü tarafından güvenle durdurulur.')
    b.tablo_ekle('Donanımsal güvenlik elemanları', ['Eleman', 'Konum', 'Devreye girme', 'Etki'], [
        ['Ana sigorta F1 (40 A)', 'Akü + kutbu, ≤ 300 mm', 'Kısa devre / aşırı akım', 'Ana hattı kalıcı keser'],
        ['Kontaktör K1 (NO)', 'Sigorta sonrası', 'Bobin zinciri açılınca', 'Bütün araç elektriği kesilir'],
        ['İç acil durdurma', 'Gösterge paneli', 'Sürücü basar', 'K1 açılır'],
        ['Dış acil durdurma', 'Araç arkası, kilitlenen kırmızı', 'Görevli basar', 'K1 açılır'],
        ['UMS alıcısı', 'Kabin / çatı', 'Uzaktan komut veya sinyal kaybı', 'K1 açılır'],
        ['BMS', 'Paket içi', 'Hücre gerilimi, akım, sıcaklık', 'Paket çıkışı + K1 izni kesilir'],
        ['SEM-G4 korumaları', 'Sürücü kartı', 'Aşırı akım, gerilim, sıcaklık, 200 ms bekçi', 'Köprü kapanır'],
        ['Kavrama (direksiyon)', 'Kolon', 'Enerji yok / hata', 'Direksiyon mekanik kalır'],
        ['Mekik valf (fren)', 'Pedal kutusu', 'Her zaman', 'Pedal basıncı otonom basıncın önüne geçer'],
        ['Turuncu otonom lambası', 'Çatı', 'Otonom durum', 'Çevredekiler aracın otonom olduğunu görür'],
    ], [3.6, 3.6, 4.2, 4.6], size=9)
    b.h2('Yazılımsal Güvenlik')
    b.tablo_ekle('Güvenlik senaryoları', ['Senaryo', 'Tespit', 'Tepki süresi (hedef)', 'Otomatik aksiyon'], [
        ['Yaya yola çıkıyor', 'YOLO + LiDAR takip, TTC < 2 s', '< 150 ms', 'Tam fren, tam duruş'],
        ['LiDAR verisi kesildi', 'Yayın izleyici', '300 ms', 'Kontrollü duruş'],
        ['Jetson kilitlendi', 'Kartlarda CAN zaman aşımı', '100 ms', 'Gaz 0, fren hedefi, kavrama açık'],
        ['Araç kartı–SEM-G4 bağlantısı koptu', 'SEM-G4 UART bekçisi', '200 ms', 'Motor köprüsü kapanır'],
        ['Sürücü fren/gaz pedalına bastı', 'Pedal sensörleri', '< 50 ms', 'Otonom durum biter (MANUEL)'],
        ['Şerit ve harita kaybı', 'Şerit güveni + NDT skoru', '< 100 ms', 'Yavaşla, durumu sürerse duruş'],
        ['Fren basıncı oluşmuyor', 'Hedef–ölçüm farkı', '300 ms', 'Otonom biter, sürücü uyarılır'],
        ['Acil durdurma (fiziksel/UMS)', 'Donanım zinciri', '< 100 ms (K1)', 'Bütün enerji kesilir'],
    ], [4, 4.2, 3, 4.8], size=9)
    b.h2('Mekanik ve Operasyonel Güvenlik')
    b.madde([
        'Devrilme koruması: ön ve ana halka, 700 N yükte en düşük SF 1,29; kask ile borular arasında ≥ 125 mm boşluk.',
        'Sürücü: FIA 8853-2016 5 noktalı kemer, kaynaklı kemer kulakları, motor bölmesinde alüminyum + seramik yünü yangın bariyeri.',
        'Akü: LFP kimyası, çelik tepsi, saydam kutu, BMS sıcaklık kesmesi.',
        'Testler: her sürüşten önce kontrol listesi (acil durdurmalar, fren basıncı, kavrama, sensör sağlığı); ilk otonom denemeler kapalı alanda, 10 km/sa sınırıyla ve dışarıda bir gözlemciyle yapılır.',
    ])

    # 10 -----------------------------------------------------------------
    b.h1('Test')
    b.p('Testler iki gruba ayrılır: (1) tasarım aşamasında yapılan **hesap ve simülasyon doğrulamaları** (tamamlandı), (2) üretimden '
        'sonra yapılacak **fiziksel testler** (planlandı). Her fiziksel test bir kayıt formuyla belgelenecek; sonuçlar KTR teslimine kadar '
        'ölçüm değerleriyle bu bölüme işlenecektir. Hesap sonuçları fiziksel test sonucu olarak sunulmamıştır.')
    b.h2('Tamamlanan Tasarım Doğrulamaları (Hesap ve Simülasyon)')
    b.tablo_ekle('Tamamlanan doğrulamalar', ['Doğrulama', 'Yöntem', 'Sonuç', 'Neden yapıldı'], [
        ['Şase dayanımı', 'Kiriş elemanlı FEM, 7 yük durumu', 'En düşük SF 1,26 (3g çukur), 1,29 (700 N)', 'Devrilme ve darbe güvenliği'],
        ['Göbek ve porya', 'Katı elemanlı FEA', 'En düşük SF 1,94', 'Yarış yüklerinde teker kopmaması'],
        ['Süspansiyon kinematiği', 'Hardpoint tabanlı çözücü', 'Bump steer 0,0006°, yalpa merkezi 49 mm', 'Sensör kararlılığı ve sürüş'],
        ['Direksiyon boşlukları', 'Kilit × yaylanma ızgarası', 'En küçük boşluk 32,9 mm', 'Teker–salıncak teması olmaması'],
        ['Montaj çakışması', '303 parça hacim kontrolü', 'Çakışma yok', 'Üretimde montaj hatasını önlemek'],
        ['Sürüş dinamiği', 'MuJoCo', 'Fren 30→0 km/sa 1,01 s (0,85 g); dönüş 10,15 m', 'Fren ve kontrol parametreleri'],
        ['SEM-G4', 'SPICE, birim testleri, sanal sürüş', '20/22, 612/612, 41/41; MOSFET ≤ 34 °C', 'Sürücü korumalarının doğruluğu'],
        ['Ekran görünürlüğü', 'Göz ışını taraması', 'Aktif alanın %100’ü görünür', 'Otonom durum uyarısının okunması'],
    ], [3, 3.8, 5, 4.2], size=9)
    b.h2('Planlanan Donanım Testleri')
    b.tablo_ekle('Donanım test planı', ['Kod', 'Test', 'Yöntem', 'Başarı ölçütü'], [
        ['T-S1', 'Şase boyut kontrolü', 'Fikstürde 8 hardpoint ölçümü', '±1 mm (kulaklar ±0,5 mm)'],
        ['T-S2', 'Şase burulma rijitliği', 'Arka sabit, öne 500 N·m, komparatör', '≥ 472 N·m/° (hesabın %80’i)'],
        ['T-S3', 'Devrilme yükü', 'Halkalara 700 N', 'Kalıcı sehim yok'],
        ['T-K1', 'Süspansiyon kinematiği', 'Coilover sökülü ±25 mm, kamber/toe ölçümü', 'Hesap ±0,2°'],
        ['T-K3', 'Direksiyon kolon torku', 'Duran araçta el dinamometresi', 'Step motor seçimi için ölçüm'],
        ['T-F1', 'Fren hat basıncı', '260 N pedal, manometre', 'Ön ≥ 52 bar'],
        ['T-F2', 'Otonom fren', 'Hedef basınç adımları', '±2 bar, < 300 ms'],
        ['T-D1…D4', 'SEM-G4 devreye alma', 'Akım sınırlı kaynak, teker havada, korumalar, verim', 'Raylar ±%3, verim ≥ %97'],
        ['T-P1', 'Acil durdurma zinciri', 'Her kontağı ayrı açma, tel çıkarma, UMS', 'K1 < 100 ms açılır'],
        ['T-C1', 'CAN omurgası', 'Bütün düğümler, %50 yük, kablo çıkarma', 'Hata sayacı 0; zaman aşımı aksiyonları doğru'],
        ['T-A1', 'Direksiyon aktüatörü', 'Açı adımları, kavrama açma', '±0,5°, kilitten kilide ≤ 1,5 s'],
    ], [1.6, 3.6, 5.8, 5], size=9)
    b.h2('Planlanan Otonom Sürüş Testleri')
    b.tablo_ekle('Otonom test planı', ['Test', 'Ortam', 'Başarı ölçütü', 'Tarih'], [
        ['Şerit takibi, düz ve viraj', 'Okul pisti, işaretli şerit', 'Ortalama yanal hata ≤ 0,15 m, şerit dışına çıkma yok', 'Mayıs 2027'],
        ['Lokalizasyon', 'Haritalı pist, 5 tur', 'NDT konum hatası ≤ 0,2 m (RTK referansla)', 'Mayıs 2027'],
        ['Tabela ve ışık', 'Gerçek tabelalar, 3 ışık koşulu', 'Doğru aksiyon ≥ %95, kırmızıda geçiş 0', 'Mayıs 2027'],
        ['Yaya / dinamik engel', 'Manken ve yavaş hareketli hedef', '2 m önünde güvenli duruş, tepki ≤ 150 ms', 'Haziran 2027'],
        ['Statik engel ve slalom', '5 koni, 2 engel', 'Konilere temas yok', 'Haziran 2027'],
        ['Durak ve park', 'İşaretli durak ve park alanı', 'Durakta ≤ 0,5 m, parkta alan içinde', 'Haziran 2027'],
        ['Uçtan uca görev turu', 'Bütün görevler art arda', '5 tekrarda ≥ 4 başarı', 'Haziran–Temmuz 2027'],
        ['Hata enjeksiyonu', 'Sensör kablosu çıkarma, düğüm öldürme', 'Tablo 7.6’daki aksiyonlar', 'Haziran 2027'],
    ], [4, 3.8, 5.6, 2.6], size=9)
    b.h2('Test Videosu Planı')
    b.p('2026’da elendiğimiz aşama için ayrı bir plan hazırladık. Video, şartnamedeki her görevi kesintisiz ve doğrulanabilir biçimde '
        'göstermek üzere kurgulanır: her sahne en az üç kez çekilir, en iyi kesintisiz çekim kullanılır, görüntüye araç içi kayıt (RViz/ekran) '
        've hız göstergesi eklenir. Asıl çekimden iki hafta önce tam prova yapılır. [[2027 şartnamesindeki test videosu gereksinimleri '
        'yayımlanınca sahne listesi bunlara göre düzenlenecek.]]')
    b.tablo_ekle('Test videosu sahne listesi (taslak)', ['Sahne', 'Gösterilen yetenek', 'Kanıt'], [
        ['1. Araç tanıtımı ve güvenlik', 'Acil durdurmalar, UMS, otonom lambası', 'Dış kamera, K1 sesi, ekran'],
        ['2. Otonom kalkış ve şerit takibi', 'Düz yol ve viraj', 'Dış + araç içi kamera, RViz kaydı'],
        ['3. Tabela ve ışık', 'Dur, yön tabelaları, kırmızı-yeşil ışık', 'Kamera görüntüsü + tespit kutuları'],
        ['4. Yaya ve engel', 'Dinamik engelde duruş, statik engelden kaçış', 'İki açıdan dış kamera'],
        ['5. Durak ve park', 'Yolcu indir/bindir, park', 'Üstten kamera'],
        ['6. Slalom', 'Koni geçitleri', 'Üstten/yandan kamera'],
        ['7. Sürücü müdahalesi', 'Pedal ile devralma, otonomun bitişi', 'Araç içi kamera, ekran'],
    ], [4.5, 6, 5.5])
    b.h2('Test Sonuçlarına Göre İyileştirmeler')
    b.p('[[Fiziksel testler tamamlandıkça ölçülen değerler, hesapla farklar ve yapılan iyileştirmeler buraya eklenecek.]] '
        'Şimdiden belirlenen iyileştirme alanları: (1) 3g çukur durumunda SF 1,26 olan kaynak düğümleri ilk sürüşte uzama ölçerle '
        'izlenecek; (2) motorun diferansiyelle birlikte süzülmede dönmesinin kaybı ölçülecek; (3) step motor ve fren motoru ürün seçimleri '
        'ölçülen kolon torku ve tepki sürelerine göre kesinleşecek.')

    # 11 -----------------------------------------------------------------
    b.h1('Referanslar')
    refs = [
        'TEKNOFEST. (2027). Robotaksi-Binek Otonom Araç Yarışması Şartnamesi ve Kritik Tasarım Raporu Şablonu. https://www.teknofest.org',
        'Shell Eco-marathon. (2027). Official Rules, Chapter I and Chapter IV (Autonomous Driving Competition). https://www.shellecomarathon.com',
        'OİB VACCİNO. (2026). Vaccino Teknik Rapor Cilt 1: Mekanik Sistemler (VCN-RPT-001) ve Cilt 2: Elektrik ve Elektronik (VCN-RPT-002). Takım içi belge.',
        'OİB VACCİNO. (2026). Robotaksi 2026 Özgün Araç Kritik Tasarım Raporu. TEKNOFEST.',
        'Macenski, S., Foote, T., Gerkey, B., Lalancette, C., & Woodall, W. (2022). Robot Operating System 2: Design, architecture, and uses in the wild. Science Robotics, 7(66).',
        'Jocher, G., Chaurasia, A., & Qiu, J. (2023). Ultralytics YOLO. https://github.com/ultralytics/ultralytics',
        'Lee, S., Lim, H., & Myung, H. (2022). Patchwork++: Fast and robust ground segmentation solving partial under-segmentation using 3D point cloud. IEEE/RSJ IROS.',
        'Xu, W., Cai, Y., He, D., Lin, J., & Zhang, F. (2022). FAST-LIO2: Fast direct LiDAR-inertial odometry. IEEE Transactions on Robotics, 38(4), 2053–2073.',
        'Biber, P., & Straßer, W. (2003). The normal distributions transform: A new approach to laser scan matching. IEEE/RSJ IROS.',
        'Moore, T., & Stouch, D. (2016). A generalized extended Kalman filter implementation for the Robot Operating System. Intelligent Autonomous Systems 13, Springer.',
        'Poggenhans, F., et al. (2018). Lanelet2: A high-definition map framework for the future of automated driving. IEEE ITSC.',
        'Werling, M., Ziegler, J., Kammel, S., & Thrun, S. (2010). Optimal trajectory generation for dynamic street scenarios in a Frenét frame. IEEE ICRA.',
        'Dolgov, D., Thrun, S., Montemerlo, M., & Diebel, J. (2010). Path planning for autonomous vehicles in unknown semi-structured environments. IJRR, 29(5).',
        'Coulter, R. C. (1992). Implementation of the Pure Pursuit path tracking algorithm. Carnegie Mellon University, CMU-RI-TR-92-01.',
        'Rajamani, R. (2012). Vehicle Dynamics and Control (2nd ed.). Springer.',
        'Milliken, W. F., & Milliken, D. L. (1995). Race Car Vehicle Dynamics. SAE International.',
        'Todorov, E., Erez, T., & Tassa, Y. (2012). MuJoCo: A physics engine for model-based control. IEEE/RSJ IROS.',
        'The Aluminum Association. (2020). Aluminum Design Manual.',
        'NVIDIA. (2023). Jetson AGX Orin Series Technical Brief / Data Sheet.',
        'Stereolabs. (2023). ZED 2i Datasheet. https://www.stereolabs.com',
        'Hesai Technology. JT128 Product Specifications. https://www.hesaitech.com',
        'STMicroelectronics. STM32G474 ve STM32F103 Reference Manuals.',
        'Kuhn, H. W. (1955). The Hungarian method for the assignment problem. Naval Research Logistics Quarterly, 2(1-2), 83–97.',
    ]
    for i, r in enumerate(refs, 1):
        par = b.p(f'[{i}] {r}', size=11, align=0)
        par.paragraph_format.left_indent = docx_cm(0.8); par.paragraph_format.first_line_indent = docx_cm(-0.8)

from docx.shared import Cm as docx_cm
