"""Vaccino teknik rapor ŞABLONU (içi boş) — Cilt 1/Cilt 2 ile aynı altyapı (rapor_ortak.py): kapak, onay/revizyon/dağıtım
tabloları, içindekiler, üst/alt bilgi (belge no · rev · tarih · sayfa), başlık stilleri, tablo, şekil yeri, not kutusu.
Çalıştır: python3 araclar/rapor_sablon.py  →  rapor/sablon/Vaccino_Rapor_Sablonu.pdf"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from rapor_ortak import *

META = dict(baslik="Teknik Rapor · [Cilt / Konu]", alt="[Raporun kapsamı: alt sistemler, analizler, üretim ...]",
            no="VCN-RPT-0XX", rev="A", tarih="[gg Ay yyyy]")
ONAY = [["Hazırlayan", "[Ekip / kişi]", "[gg.aa.yyyy]", ""], ["Kontrol", "[Ekip / kişi]", "", ""], ["Onay", "[Ad Soyad · Takım Kaptanı]", "", ""]]
REV = [["A", "[gg.aa.yyyy]", "İlk yayın: [kapsam]"], ["", "", ""]]
DAG = [["Takım içi (mekanik, elektronik, yazılım)", "Tasarım referansı, üretim ve test"], ["[Dağıtım]", "[Amaç]"]]

def yer(cap, h=55):
    """Boş şekil yeri (kesik çerçeve)."""
    t = Table([[P("[Şekil buraya: görsel / grafik / çizim]", "small")]], colWidths=[170 * mm], rowHeights=[h * mm])
    t.setStyle(TableStyle([("BOX", (0, 0), (-1, -1), 0.6, colors.HexColor("#b8bec8")), ("ALIGN", (0, 0), (-1, -1), "CENTER"),
                           ("VALIGN", (0, 0), (-1, -1), "MIDDLE"), ("BACKGROUND", (0, 0), (-1, -1), colors.HexColor("#fafbfc"))]))
    return KeepTogether([t, P(cap, "cap")])

def bolum(no, ad, alt):
    h = [H1(f"{no}. {ad}"), P("[Bölümün amacı ve kısa özeti: ne yapıldı, ne sonuç çıktı, hangi karar alındı.]")]
    for i, a in enumerate(alt, 1):
        h += [H2(f"{no}.{i} {a}"), P("[Metin. Sayısal değerlerin kaynağını belirtin: [Ölçüm] hesap/simülasyon, [VARSAYIM] tahmin, [Beyan] üretici/ekip bilgisi.]")]
    return h

def hikaye():
    h = [NextPageTemplate("normal")] + kapak_icerik(META, ONAY, REV, DAG) + [PageBreak()]
    h += [P("İçindekiler", "h1")] + icindekiler()[1:] + [PageBreak()]
    h += [H1("0. Özet"), P("[Raporun bir sayfalık özeti. Ana sonuçlar ve kararlar.]"),
          tablo([["Konu", "Sonuç", "Ölçüt / Kural", "Durum"], ["[ ]", "[ ]", "[ ]", "✓ / ✗"], ["[ ]", "[ ]", "[ ]", ""], ["[ ]", "[ ]", "[ ]", ""]],
                [45, 50, 50, 33]),
          Spacer(1, 4 * mm), NOT("<b>Önemli not:</b> [Okuyucunun mutlaka bilmesi gereken kısıt, açık nokta ya da karar.]"), PageBreak()]
    h += bolum(1, "Girdiler, kabuller ve kabul ölçütleri", ["Girdiler", "Varsayımlar", "Kabul ölçütleri"])
    h += [tablo([["Girdi", "Değer", "Kaynak"], ["[ ]", "[ ]", "[Ölçüm / VARSAYIM / Beyan]"], ["[ ]", "[ ]", ""], ["[ ]", "[ ]", ""]], [60, 50, 68]),
          Spacer(1, 3 * mm),
          tablo([["Durum", "Ölçüt", "Kaynağı"], ["[Yük durumu]", "[SF ≥ …]", "[şartname maddesi / mühendislik uygulaması]"], ["[ ]", "[ ]", "[ ]"]], [60, 40, 78]),
          PageBreak()]
    h += bolum(2, "Tasarım", ["Yerleşim ve geometri", "Malzeme ve parçalar"])
    h += [yer("Şekil 2.1 — [Açıklama]"), tablo([["Parça", "Malzeme", "Ölçü", "Adet", "Kütle (kg)"], ["[ ]", "[ ]", "[ ]", "[ ]", "[ ]"], ["[ ]", "", "", "", ""]],
                                              [50, 40, 40, 18, 30]), PageBreak()]
    h += bolum(3, "Analiz ve testler", ["Yöntem", "Sonuçlar", "Doğrulama"])
    h += [yer("Şekil 3.1 — [Grafik / FEA sonucu]", 60),
          tablo([["Yük durumu", "En büyük gerilme (MPa)", "Güvenlik faktörü", "Yer değiştirme (mm)", "Sonuç"],
                 ["[ ]", "[ ]", "[ ]", "[ ]", "✓ / ✗"], ["[ ]", "", "", "", ""]], [42, 36, 32, 36, 32]), PageBreak()]
    h += bolum(4, "Şartname uyumu", ["Kontrol listesi"])
    h += [tablo([["Madde", "Şart", "Bizdeki karşılığı", "Durum"], ["[ ]", "[ ]", "[ ]", "✓"], ["[ ]", "", "", ""], ["[ ]", "", "", ""]], [18, 62, 70, 28]), PageBreak()]
    h += bolum(5, "Üretim, maliyet ve takvim", ["Üretim yöntemi", "Maliyet", "Takvim"])
    h += [tablo([["Kalem", "Tedarikçi / yöntem", "Miktar", "Birim fiyat", "Toplam"], ["[ ]", "[ ]", "[ ]", "[ ]", "[ ]"], ["", "", "", "Toplam", "[ ]"]],
                [50, 45, 22, 30, 31]), PageBreak()]
    h += bolum(6, "Riskler, açık noktalar ve sonraki adımlar", ["Riskler", "Açık noktalar", "Sonraki adımlar"])
    h += B(["[Madde 1]", "[Madde 2]", "[Madde 3]"])
    h += [H1("Ekler"), P("[Ek A: Teknik çizimler · Ek B: Hesap çıktıları · Ek C: Kaynaklar]")]
    return h

if __name__ == "__main__":
    yol = ROOT / "rapor" / "sablon" / "Vaccino_Rapor_Sablonu.pdf"
    yap(yol, META, hikaye()); print(yol)
