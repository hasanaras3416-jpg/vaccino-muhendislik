"""python3 araclar/v13_sase_idare_etiket.py KLASOR CIKTI.png"""
import sys; from PIL import Image, ImageDraw, ImageFont
K, C = sys.argv[1:3]; F = lambda n, b=False: ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans%s.ttf" % ("-Bold" if b else ""), n)
o = Image.open(f"{K}/sase_capraz.png").convert("RGB"); d = ImageDraw.Draw(o, "RGBA"); K1 = (28, 34, 44)
d.text((60, 44), "Vaccino V13 – Aracın şasesi", font=F(46, True), fill=K1); d.text((62, 104), "OİB VACCİNO · Alüminyum, kaynaklı · Bilgisayar modeli", font=F(24), fill=(70, 78, 92))
def et(kx, ky, bas, alt, uc, renk):
    w = int(max(d.textlength(bas, F(25, True)), max(d.textlength(a, F(20)) for a in alt))) + 40; h = 50 + 27 * len(alt)
    px = min(max(uc[0], kx), kx + w); py = ky if uc[1] < ky else (ky + h if uc[1] > ky + h else ky + h // 2)
    if ky <= uc[1] <= ky + h: px = kx if uc[0] < kx else kx + w
    d.line([(px, py), uc], fill=K1, width=3); d.ellipse([uc[0] - 8, uc[1] - 8, uc[0] + 8, uc[1] + 8], fill=renk, outline=(255, 255, 255), width=2)
    d.rounded_rectangle([kx, ky, kx + w, ky + h], 10, fill=(255, 255, 255, 238), outline=(200, 205, 212)); d.rounded_rectangle([kx, ky, kx + 10, ky + h], 5, fill=renk); d.text((kx + 24, ky + 9), bas, font=F(25, True), fill=K1)
    for i, a in enumerate(alt): d.text((kx + 24, ky + 43 + 27 * i), a, font=F(20), fill=(62, 70, 84))
M, T, G = (62, 118, 178), (232, 138, 60), (150, 156, 166)
et(330, 215, "Üst kafes", ["Sürücüyü koruyan boru yapı.", "Devrilmede yükü bu taşır."], (800, 247), G)
et(1300, 800, "Alt şase", ["Aracın ana taşıyıcısı.", "Bütün parçalar buna bağlanır."], (1180, 742), M)
et(700, 905, "Süspansiyon bağlantıları", ["Tekerleklerin şaseye bağlandığı yerler."], (585, 893), T)
et(1555, 640, "Arka bölüm", ["Motor, akü ve arka tekerlekler."], (1450, 545), M)
et(40, 480, "Ön bölüm", ["Pedallar, fren ve direksiyon."], (290, 716), M)
et(1080, 330, "Kabin", ["Sürücü koltuğu ve kapılar."], (1010, 600), G) if False else None
x0, y0 = 1440, 44; d.rounded_rectangle([x0, y0, 1880, y0 + 78], 12, fill=(28, 34, 44, 235))
for i, (a, b) in enumerate((("2,83 m", "uzunluk"), ("1,01 m", "kabin genişliği"), ("34,6 kg", "ağırlık (hesap)"))): x = x0 + 74 + 146 * i; d.text((x, y0 + 26), a, font=F(24, True), fill="white", anchor="mm"); d.text((x, y0 + 56), b, font=F(15), fill=(190, 198, 210), anchor="mm")
o.save(C)
