"""Teklif resimleri (1 Ocak 2027): amortisör (Nam Oto) ve kremayer (Başkent). uv run --with matplotlib python3 araclar/teklif_resimleri.py
Değerler: out/susp_kinematik_v5.json; yükler FEA 3 g; yay 96,3 N/mm; kütle out/v13/kutle_v13.json."""
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt, numpy as np
from matplotlib.patches import Rectangle as R, Circle, Polygon
plt.rcParams["font.family"] = "DejaVu Sans"; K, G, T = "#1a2230", "#4a5262", "#b91c1c"
def sayfa(bas, alt):
    f = plt.figure(figsize=(8.27, 11.69)); f.text(.07, .955, bas, fontsize=17, weight="bold", color=K); f.text(.07, .935, alt, fontsize=9.5, color=G); return f
def olc(a, p, q, t, tp, r=0):
    a.annotate("", q, p, arrowprops=dict(arrowstyle="<|-|>", color=T, lw=1.2, mutation_scale=11)); a.text(*tp, t, color=T, fontsize=11, weight="bold", ha="center", va="center", rotation=r, bbox=dict(fc="white", ec="none", pad=1.2))
def uz(a, *l):
    for p, q in l: a.plot([p[0], q[0]], [p[1], q[1]], color=T, lw=.7)
def tablo(f, y, S, w=(.34, .52), h=.0235):
    for i, (x, v) in enumerate(S):
        yy = y - i * h; f.patches.append(R((.07, yy - h * .32), .86, h, transform=f.transFigure, fc="#f3f5f8" if i % 2 == 0 else "white", ec="none", zorder=-1)); f.text(.08, yy, x, fontsize=9.6, color=K, weight="bold"); f.text(.08 + w[0], yy, v, fontsize=9.6, color=K)
# ---------------- amortisör
f = sayfa("Yaylı amortisör (coilover) teklif resmi · 4 adet", "OİB VACCİNO Takımı · 1 Ocak 2027 · Ölçüler mm · Resim ölçekli değildir, yazılı ölçü geçerlidir")
a = f.add_axes([.06, .575, .88, .335]); a.set_aspect("equal"); a.axis("off"); a.set_xlim(-38, 262); a.set_ylim(-62, 58); C = "#c9ced6"
a.add_patch(R((0, -5), 190, 10, fc="#9aa3af", ec=K, lw=.8)); a.add_patch(R((18, -17), 62, 34, fc=C, ec=K, lw=.9)); a.add_patch(R((158, -24), 7, 48, fc=C, ec=K, lw=.9)); a.add_patch(R((34, -24), 7, 48, fc=C, ec=K, lw=.9)); a.add_patch(R((146, -9), 12, 18, fc="#374151", ec=K, lw=.8))
x = np.linspace(41, 158, 15)
for i in range(14): a.plot([x[i], x[i + 1]], [-25 if i % 2 else 25, 25 if i % 2 else -25], color=K, lw=4.6, solid_capstyle="round"); a.plot([x[i], x[i + 1]], [-25 if i % 2 else 25, 25 if i % 2 else -25], color="#e5b94f", lw=3.2, solid_capstyle="round")
for c in (0, 190): a.add_patch(Circle((c, 0), 11, fc=C, ec=K, lw=1)); a.add_patch(Circle((c, 0), 5, fc="white", ec=K, lw=1)); a.plot([c - 15, c + 15], [0, 0], color=G, lw=.5, ls="-."); a.plot([c, c], [-15, 15], color=G, lw=.5, ls="-.")
uz(a, ((0, -12), (0, -48)), ((190, -12), (190, -48))); olc(a, (0, -45), (190, -45), "190 (tam açık, göz merkezleri arası)", (95, -45)); uz(a, ((70, 27), (70, 27)), ((158, 24), (178, 24)), ((158, -24), (178, -24)))
a.text(95, 47, "Yay dış çapı en çok Ø55", color=T, fontsize=11, weight="bold", ha="center"); a.annotate("", (95, 28), (95, 43), arrowprops=dict(arrowstyle="-|>", color=T, lw=1)); a.annotate("Lastik takoz", (152, -9), (128, -34), color=K, fontsize=9.5, ha="center", arrowprops=dict(arrowstyle="-", color=K, lw=.7), bbox=dict(fc="white", ec="none", pad=1)); a.annotate("Ön yük ayar halkası", (37, 24), (20, 44), color=K, fontsize=9.5, ha="center", arrowprops=dict(arrowstyle="-", color=K, lw=.7))
a.add_patch(R((224, -11), 22, 22, fc=C, ec=K, lw=1)); a.plot([218, 252], [0, 0], color=G, lw=.6, ls="-."); [a.plot([224, 246], [s * 5, s * 5], color=K, lw=.7, ls="--") for s in (1, -1)]; uz(a, ((224, 11), (224, 28)), ((246, 11), (246, 28)), ((246, 5), (258, 5)), ((246, -5), (258, -5)), ((224, 11), (211, 11)), ((224, -11), (211, -11)))
olc(a, (224, 25), (246, 25), "22", (235, 33)); a.text(235, -21, "Delik Ø10 (M10)\nGöz dışı en çok Ø22", color=T, fontsize=9.5, weight="bold", ha="center", va="top"); a.text(235, 47, "Göz (iki uç aynı)", fontsize=10, ha="center", color=K)
f.text(.07, .548, "İstenen değerler", fontsize=13, weight="bold", color=K)
tablo(f, .522, [("Adet", "4 (2 ön, 2 arka), dördü aynı"), ("Tam açık boy", "190 mm"), ("En kısa boy", "162 mm; bunun altına inmemeli"), ("Çalışma stroku", "28 mm; lastik takoz 168 mm'de devreye girsin"), ("Araç dururken boy", "yaklaşık 179 mm (ön yük ayarıyla tutturulacak)"), ("Yay sertliği", "96 N/mm (550 lb/in), doğrusal"), ("Ön yük ayarı", "yaklaşık 0–15 mm, dişli halkalı"), ("Dururken yük", "ön yaklaşık 1,45 kN · arka yaklaşık 1,85 kN (amortisör başına)"), ("En yüksek darbe yükü", "6,3 kN (arka, 3 g çukur); takozla karşılanabilir"), ("Sönüm", "0,1 m/s hızda yaklaşık 0,7 kN; önerinize açığız"), ("Göz genişliği ve delik", "22 mm (+0 / −0,3) · Ø10, M10 cıvataya boşluksuz"), ("Göz yapısı", "metal burç ya da küresel mafsal (lastik burç olmasın)"), ("Ağırlık", "mümkün olan en hafif; lütfen teklifte yazın")])
f.text(.07, .195, "Araç", fontsize=13, weight="bold", color=K); f.text(.07, .125, "Tek kişilik elektrikli şehir aracı. Sürücüyle yaklaşık 260 kg, çift salıncaklı süspansiyon.\nAmortisör tekerin yaklaşık 0,30 (ön) ve 0,34 (arka) katı hareket eder. \nKullanım: asfalt pist, en çok 45 km/s. Değerler kendi tasarımımızdan hesaplandı; prototip henüz denenmedi.", fontsize=9.8, color=K, linespacing=1.6)
f.text(.07, .07, "Değiştirmenizi önerdiğiniz değer varsa lütfen belirtin.\nBağlantı kulaklarımız henüz üretilmedi, göz ölçüsünü size göre uyarlayabiliriz.", fontsize=9, color=G); f.savefig("rapor/v13/teklif/Vaccino_amortisor_teklif_resmi.pdf"); f.savefig("/tmp/claude-0/s/908144012002/scratchpad/t1.png", dpi=110)
# ---------------- kremayer
f = sayfa("Ortadan milli kremayer · ölçü ve bilgi isteği", "OİB VACCİNO Takımı · 1 Ocak 2027 · Ölçüler mm · Ürün: Mini boy süper güçlü kramayer takımı (KREMAYER)")
a = f.add_axes([.06, .60, .88, .31]); a.set_aspect("equal"); a.axis("off"); a.set_xlim(-620, 620); a.set_ylim(-235, 250)
a.add_patch(R((-90, -24), 180, 48, fc=C, ec=K)); a.add_patch(R((-15, 24), 30, 55, fc="#9aa3af", ec=K)); a.text(0, 92, "Direksiyon mili (ortada)", ha="center", fontsize=9.5)
for s in (1, -1):
    a.add_patch(Polygon([(s * 90, -20), (s * 200, -13), (s * 200, 13), (s * 90, 20)], fc="#4b5563", ec=K)); a.add_patch(R((min(s * 214, s * 500), -6), 286, 12, fc=C, ec=K)); a.add_patch(R((min(s * 440, s * 505), -11), 65, 22, fc="#e5b94f", ec=K)); a.add_patch(Circle((s * 213.7, 0), 13, fc="white", ec=K, lw=1.4)); a.add_patch(Circle((s * 551.8, 0), 17, fc=C, ec=K)); a.add_patch(R((min(s * 505, s * 536), -5), 31, 10, fc=C, ec=K)); a.add_patch(Circle((s * 551.8, 0), 6, fc="white", ec=K))
uz(a, ((-213.7, -14), (-213.7, -118)), ((213.7, -14), (213.7, -118)), ((-551.8, -18), (-551.8, -198)), ((551.8, -18), (551.8, -198)), ((213.7, 14), (213.7, 150)), ((551.8, 18), (551.8, 150)))
olc(a, (-213.7, -108), (213.7, -108), "A (400–540)", (0, -108)); olc(a, (-551.8, -188), (551.8, -188), "1103,5: rot başı merkezleri arası, araç düz giderken", (0, -188)); olc(a, (213.7, 140), (551.8, 140), "B", (383, 140)); a.annotate("Ara kovan (bizim parçamız)\nM14×1,5 → M10 rot başı", (-472, 12), (-400, 170), fontsize=9.5, ha="center", arrowprops=dict(arrowstyle="-", color=K, lw=.7))
f.text(.07, .572, "Aracımıza uyması için gereken", fontsize=13, weight="bold", color=K)
tablo(f, .546, [("Rot başından rot başına", "1103,5 mm (ürün sayfasında 60–90 cm yazıyor)"), ("A, iç mafsal arası", "400–540 mm; en iyisi 427"), ("Rot kolu", "düz kol, dış ucu M14×1,5 dişli, konik rot başı olmadan"), ("Strok", "ortadan her yana 40 mm; fazlası sınırlanacak"), ("Montaj", "ön tekerlerin önünde, mil arkaya doğru"), ("Yük", "rot başına en çok yaklaşık 2–4 kN")])
f.text(.07, .385, "Sizden öğrenmek istediklerimiz", fontsize=13, weight="bold", color=K)
for i, t in enumerate(("A ölçüsü kaç mm? (iki iç mafsalın merkezleri arası, kutu ortadayken)", "Toplam strok kaç mm? Milin bir turunda kremayer kaç mm gidiyor?", "Gövdenin boyu, bağlantı deliklerinin çapı ve aralığı, mil ekseninin deliklere göre yeri?", "Milin çapı, kama / diş sayısı ve çıkış açısı?", "İç mafsal merkezinden dişli ucun sonuna kadar rot kolu boyu kaç mm?", "Kolu A = 427 için yaklaşık 295 mm boyda, son 50 mm'si M14×1,5 dişli yapar mısınız?", "Kutunun ve rot kollarının ağırlığı, fiyatı ve teslim süresi?", "Ölçülü teknik resim ya da STEP dosyası gönderebilir misiniz?")):
    f.text(.08, .357 - i * .026, f"{i + 1}.", fontsize=10, color=T, weight="bold"); f.text(.108, .357 - i * .026, t, fontsize=10, color=K)
f.text(.07, .11, "B, rot kolunun iç mafsal merkezinden rot başı merkezine gerçek boyudur:\nA = 427 için 348,5 mm (kol hafif eğik durur).\nResim şematiktir; gövde biçimi sizin ürününüze göre değişir.", fontsize=9, color=G, linespacing=1.6); f.savefig("rapor/v13/teklif/Vaccino_kremayer_olcu_istegi.pdf"); f.savefig("/tmp/claude-0/s/908144012002/scratchpad/t2.png", dpi=110)
