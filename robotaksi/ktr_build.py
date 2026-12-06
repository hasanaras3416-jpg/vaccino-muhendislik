import sys, subprocess, os, re
from ktr_motor import Belge
import ktr_icerik
SABLON, CIKTI = sys.argv[1], sys.argv[2]
ALAN = {'TAKIM ADI:': 'TAKIM ADI: OİB VACCİNO', 'TAKIM ID:': 'TAKIM ID: ……………', 'BAŞVURU ID:': 'BAŞVURU ID: ……………'}
def kur(sayfalar):
    b = Belge(SABLON, ALAN); ktr_icerik.yaz(b)
    b.toc_doldur(sayfalar or ['…'] * len(b.basliklar)); b.kaydet(CIKTI); return b
b = kur(None)
d = os.path.dirname(os.path.abspath(CIKTI))
subprocess.run(['soffice', '--headless', '--convert-to', 'pdf', '--outdir', d, CIKTI], capture_output=True)
pdf = CIKTI[:-5] + '.pdf'
n = int(re.search(r'Pages:\s+(\d+)', subprocess.run(['pdfinfo', pdf], capture_output=True, text=True).stdout).group(1))
metin = [subprocess.run(['pdftotext', '-f', str(i), '-l', str(i), '-layout', pdf, '-'], capture_output=True, text=True).stdout for i in range(1, n + 1)]
norm = lambda s: re.sub(r'\s+', ' ', s).strip()
sayfalar = []; bas = 3
for lv, t in b.basliklar:
    bul = next((i + 1 for i in range(bas, n) if norm(t) in norm(metin[i])), None)
    sayfalar.append(bul or '?'); bas = (bul - 1) if bul else bas
print('sayfa sayısı', n, list(zip([t for _, t in b.basliklar], sayfalar))[:6])
kur(sayfalar)
subprocess.run(['soffice', '--headless', '--convert-to', 'pdf', '--outdir', d, CIKTI], capture_output=True)
print(subprocess.run(['pdfinfo', pdf], capture_output=True, text=True).stdout.split('Pages:')[1].split()[0])
