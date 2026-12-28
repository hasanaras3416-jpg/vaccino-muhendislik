"""python3 araclar/gobek_patlat_etiket.py KLASOR CIKTI"""
import sys, json; from PIL import Image, ImageDraw, ImageFont
K, C = sys.argv[1:3]; F = lambda n, b=False: ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans%s.ttf" % ("-Bold" if b else ""), n); SY = (28, 34, 44); GR = (74, 82, 96)
def kutu(d, x, y, no, ad, alt, uc, sag=2380):
    w = int(max(d.textlength(ad, F(25, True)) + (44 if no else 0), *(d.textlength(a, F(19)) for a in alt))) + 30; h = 46 + 25 * len(alt); x = max(20, min(int(x - w / 2), sag - w)); ust = uc[1] > y + h
    p = (min(max(uc[0], x + 14), x + w - 14), y + h if ust else y); d.line([p, tuple(uc)], fill=SY, width=3); d.ellipse([uc[0] - 7, uc[1] - 7, uc[0] + 7, uc[1] + 7], fill=(232, 110, 30), outline="white", width=2)
    d.rounded_rectangle([x, y, x + w, y + h], 9, fill=(255, 255, 255, 240), outline=(200, 205, 212)); tx = x + 15
    if no: d.ellipse([x + 11, y + 7, x + 45, y + 41], fill=(232, 110, 30)); d.text((x + 28, y + 24), str(no), font=F(19, True), fill="white", anchor="mm"); tx = x + 54
    d.text((tx, y + 9), ad, font=F(25, True), fill=SY)
    for i, a in enumerate(alt): d.text((x + 15, y + 44 + 25 * i), a, font=F(19), fill=GR)
E_ = dict(on=("Ön göbek: patlatılmış görünüm", [
    ("KM6", 210, 720, 4, "Kilit somunu", ["Hepsini sıkar,", "tırnaklı pul gevşetmez"], "alt"), ("disk_somun", 330, 300, 3, "Disk cıvataları", ["4 adet"], "ust"), ("disk_tasiyici", 500, 860, 3, "Disk taşıyıcı", ["Diski mile bağlar"], "alt"), ("kama", 620, 170, 3, "Kama", ["Fren kuvvetini", "mile aktarır"], "ust"), ("fren_diski", 745, 720, 3, "Fren diski", ["7 inç, tekerle döner"], "alt"),
    ("kaliper_PS1", 885, 860, 5, "Kaliper", ["Diski sıkar, 2 × M8"], "alt"), ("porya", 960, 150, 0, "Porya (sabit gövde)", ["Salıncaklara bağlı, dönmez"], "ust"), ("rulman_DAC35720033", 1165, 730, 1, "Rulman", ["Poryaya preslenir"], "alt"), ("segman", 1262, 410, 1, "Segman", ["Rulmanı kilitler"], "ust"), ("saplama", 1345, 860, 2, "Saplamalar", ["4 × M10"], "alt"), ("gobek_flansi", 1480, 290, 2, "Göbek flanşı", ["Rulmanın içinde döner"], "orta"),
    ("kollu_merkez", 1640, 985, 6, "Kollu merkez", ["Janta 5 cıvata"], "alt"), ("bijon", 1850, 420, 6, "Bijon somunları", ["Teker bunlarla sökülür"], "ust"), ("lastik", 2200, 90, 6, "Jant ve lastik", ["16 inç"], "ust")]),
  arka=("Arka göbek: patlatılmış görünüm", [
    ("P8", 230, 690, 4, "Dış saplama (aks ucu)", ["Motorun gücünü getirir"], "orta"), ("P13", 330, 290, 4, "Pimler", ["4 adet, fren kuvveti"], "ust"), ("disk_tasiyici", 545, 830, 3, "Disk taşıyıcı", ["Diski mile bağlar"], "alt"), ("fren_diski", 640, 180, 3, "Fren diski", ["7 inç"], "ust"), ("kaliper_PS1", 810, 730, 6, "Kaliper", ["Diski sıkar, 2 × M8"], "alt"), ("porya", 1000, 150, 0, "Porya (sabit gövde)", ["Salıncaklara bağlı, dönmez"], "ust"),
    ("rulman_DAC35720033", 1130, 830, 1, "Rulman", ["Poryaya preslenir"], "alt"), ("segman", 1215, 400, 1, "Segman", ["Rulmanı kilitler"], "ust"), ("saplama", 1310, 730, 2, "Saplamalar", ["4 × M10"], "alt"), ("gobek_flansi", 1420, 280, 2, "Göbek flanşı", ["İçi kamalı, aks ucu geçer"], "orta"), ("kollu_merkez", 1590, 960, 7, "Kollu merkez", ["Janta 5 cıvata"], "alt"), ("bijon", 1755, 430, 7, "Bijon somunları", ["Teker bunlarla sökülür"], "ust"), ("lastik", 2050, 90, 7, "Jant ve lastik", ["16 inç"], "ust"), ("P9", 2270, 850, 5, "Aks somunu + pul", ["Hepsini sıkar,", "kopilyayla kilitli"], "alt")]))
for ad, (b, L) in E_.items():
    o = Image.open(f"{K}/patlat_{ad}.png").convert("RGB"); d = ImageDraw.Draw(o, "RGBA"); J = json.load(open(f"{K}/patlat_{ad}.json")); d.text((40, 28), b, font=F(42, True), fill=SY); d.text((42, 82), "Sol: aracın içi · Sağ: tekerlek · Numaralar takma sırası · Bilgisayar modeli", font=F(22), fill=GR)
    J["porya"]["ust"] = [J["porya"]["ust"][0] - 32, J["porya"]["ust"][1] + 22]
    if "P13" in J: J["P13"]["ust"] = [470, 512]                # pimin üstü (kutunun üstü disk somununa denk geliyor)
    for g, x, y, no, a, t, yon in L: kutu(d, x, y, no, a, t, J[g][yon])
    o.save(f"{C}/Vaccino_V13_gobek_{ad}_patlatilmis.png")
A = [("Rulmanı poryaya presle", "Segmanı kanalına tak."), ("Flanşı rulmana geçir", "Pres yaparken iç bileziği destekle."), ("Diskli taşıyıcıyı mile tak", "Kamayı yerine koymayı unutma."), ("Kilit somununu sık", "Pulun tırnağını kıvır."), ("Kaliperi bağla", "2 × M8; diske sürtme kontrolü."), ("Tekeri tak", "4 bijon somununu çapraz sık.")]
W, H, U = 900, 640, 120; o = Image.new("RGB", (W * 3 + 40, 110 + 2 * (H + U) + 30), "white"); d = ImageDraw.Draw(o, "RGBA"); d.text((40, 26), "Ön göbek nasıl toplanır?", font=F(46, True), fill=SY)
for i, (a, b) in enumerate(A):
    x, y = 10 + (i % 3) * (W + 10), 110 + (i // 3) * (H + U); o.paste(Image.open(f"{K}/adim_{i + 1}.png").convert("RGB"), (x, y)); d.ellipse([x + 18, y + H + 20, x + 88, y + H + 90], fill=(232, 110, 30)); d.text((x + 53, y + H + 55), str(i + 1), font=F(38, True), fill="white", anchor="mm"); d.text((x + 106, y + H + 16), a, font=F(33, True), fill=SY); d.text((x + 106, y + H + 62), b, font=F(25), fill=GR)
o.save(f"{C}/Vaccino_V13_gobek_montaj_adimlari.png")
