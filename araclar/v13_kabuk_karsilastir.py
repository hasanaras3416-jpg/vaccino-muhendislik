from PIL import Image, ImageDraw, ImageFont; import os, sys
R = "tasarim/gt3d/render"; G = ["gt_on_34", "gt_yan", "gt_ust_34", "gt_arka_34", "gt_on"]; A = [("v10", "V12 (bugünkü): 1222 mm, çerçeve sığmaz"), ("v13/etek", "1) Ayrı yan etek: 1274 mm (önerilmez)"), ("v13/genis", "2) Alt gövde açılır: 1288 mm (öneri)")]
w, h = 800, 450; F = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 22); M = Image.new("RGB", (3 * w, len(G) * h + 40), "white"); d = ImageDraw.Draw(M)
for i, (k, b) in enumerate(A):
    d.text((i * w + 12, 8), b, fill="black", font=F)
    for j, g in enumerate(G):
        p = f"{R}/{k}/{g}.png"
        if os.path.exists(p): M.paste(Image.open(p).convert("RGB").resize((w, h)), (i * w, 40 + j * h))
M.save(f"{R}/v13/karsilastirma.png"); print(M.size)
