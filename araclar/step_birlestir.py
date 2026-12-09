"""Birden çok STEP (AP214) dosyasını tek dosyada birleştirir: her dosyanın DATA bölümündeki varlık numaraları (#n) çakışmayacak
şekilde kaydırılır, hepsi tek DATA bölümüne yazılır. Sonuç: aynı koordinattaki alt montajlar tek dosyada (birden çok kök ürün; CAD
programları hepsini birlikte açar). Akışla çalışır (belleğe almaz). Tırnak içindeki metinlere dokunulmaz.
Kullanım: python3 araclar/step_birlestir.py cikti.step girdi1.step girdi2.step ..."""
import sys, re
from datetime import datetime

cikti, girdiler = sys.argv[1], sys.argv[2:]
NUM = re.compile(r"#(\d+)")
def kaydir(satir, ofset, tirnak):
    """Tırnak dışındaki #n'leri #(n+ofset) yapar; satırlar arası tırnak durumunu taşır."""
    out, parca, i = [], [], 0
    for ch in satir:
        if ch == "'":
            if not tirnak: out.append(NUM.sub(lambda m: f"#{int(m.group(1)) + ofset}", "".join(parca))); parca = []
            else: out.append("".join(parca)); parca = []
            out.append(ch); tirnak = not tirnak
        else: parca.append(ch)
    kalan = "".join(parca)
    out.append(kalan if tirnak else NUM.sub(lambda m: f"#{int(m.group(1)) + ofset}", kalan))
    return "".join(out), tirnak

ofset, toplam_urun, enb = 0, 0, 0
with open(cikti, "w", encoding="utf-8", newline="\n") as w:
    w.write("ISO-10303-21;\nHEADER;\nFILE_DESCRIPTION(('Vaccino v10 tam arac (birlestirilmis)'),'2;1');\n")
    w.write(f"FILE_NAME('Vaccino_v10_TAM','{datetime.now().strftime('%Y-%m-%dT%H:%M:%S')}',('OIB VACCINO'),('OIB VACCINO'),"
            "'Open CASCADE STEP processor 8.0 + araclar/step_birlestir.py','build123d','');\n")
    w.write("FILE_SCHEMA(('AUTOMOTIVE_DESIGN { 1 0 10303 214 1 1 1 1 }'));\nENDSEC;\nDATA;\n")
    for g in girdiler:
        veri, tirnak, enb = False, False, 0
        with open(g, encoding="utf-8", errors="replace") as r:
            for satir in r:
                if not veri:
                    if satir.startswith("DATA;"): veri = True
                    continue
                if not tirnak and satir.startswith("ENDSEC;"): break
                s, tirnak = kaydir(satir, ofset, tirnak)
                m = re.match(r"#(\d+)\s*=", satir)
                if m and not tirnak: enb = max(enb, int(m.group(1)))
                elif m: enb = max(enb, int(m.group(1)))
                if satir.lstrip().startswith("#") and "= PRODUCT(" in satir: toplam_urun += 1
                w.write(s)
        print(f"{g}: varlık {enb}, ofset {ofset}")
        ofset += enb
    w.write("ENDSEC;\nEND-ISO-10303-21;\n")
print("toplam varlık", ofset, "ürün", toplam_urun)
