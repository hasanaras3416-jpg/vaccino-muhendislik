"""Ön rotil v11 açıklama sayfası (A3 yatay PNG + PDF). Görüntüler: src/on_kose_v11.py modellerinin snapshot'ları.
Çalıştır: python3 rapor/on_rotil_v11/sayfa.py"""
import base64, subprocess
from pathlib import Path
D = Path(__file__).resolve().parent; ROOT = D.parent.parent
def im(f): return "data:image/png;base64," + base64.b64encode((D / f).read_bytes()).decode()

ESKI = '''<svg viewBox="0 0 360 300" class="sema">
 <text x="180" y="22" class="b" text-anchor="middle">v10: cıvata x ekseninde</text>
 <line x1="180" y1="84" x2="180" y2="238" class="kp"/><text x="186" y="236" class="k">kingpin ekseni</text>
 <rect x="128" y="120" width="12" height="90" rx="2" class="cat"/><rect x="220" y="120" width="12" height="90" rx="2" class="cat"/>
 <text x="96" y="232" class="k">salıncak çatalı</text>
 <rect x="148" y="135" width="64" height="60" rx="6" class="por"/><text x="180" y="230" class="k" text-anchor="middle"></text>
 <circle cx="180" cy="165" r="15" class="yat"/>
 <line x1="110" y1="165" x2="250" y2="165" class="civ"/><text x="252" y="161" class="k">M10 (x)</text>
 <text x="236" y="112" class="k">porya gözü + GE 10 E</text>
 <path d="M146 62 A36 11 0 1 0 214 62" class="ok" style="stroke:#b91c1c"/><polygon points="214,62 205,57 206,68" fill="#b91c1c"/>
 <text x="180" y="44" class="k" style="fill:#b91c1c" text-anchor="middle">direksiyon (kingpin etrafında)</text>
 <text x="180" y="262" class="b" style="fill:#b91c1c" text-anchor="middle">Yatak eğilmek zorunda: 23,5° gerekir</text>
 <text x="180" y="280" class="k" style="fill:#b91c1c" text-anchor="middle">GE 10 E en fazla 12° · göz çatala ≈1,9°'de değer</text>
</svg>'''

YENI = '''<svg viewBox="0 0 360 300" class="sema">
 <text x="180" y="22" class="b" text-anchor="middle">v11: cıvata kingpin yönünde</text>
 <line x1="180" y1="84" x2="180" y2="240" class="kp"/><text x="186" y="238" class="k">kingpin = cıvata ekseni</text>
 <path d="M226 92 H262 V214 H226" class="por" style="fill:none;stroke-width:9"/>
 <rect x="134" y="92" width="96" height="12" rx="3" class="pors"/><rect x="134" y="202" width="96" height="12" rx="3" class="pors"/>
 <text x="268" y="150" class="k">porya</text><text x="268" y="164" class="k">çatalı</text>
 <rect x="146" y="134" width="68" height="38" rx="4" class="yuva"/>
 <rect x="60" y="141" width="86" height="24" rx="4" class="yuva"/><text x="60" y="188" class="k">salıncak + yuva</text>
 <circle cx="180" cy="153" r="13" class="yat"/><text x="96" y="128" class="k">GE 10 E</text>
 <rect x="173" y="104" width="14" height="36" class="bur"/><rect x="173" y="166" width="14" height="36" class="bur"/>
 <text x="196" y="125" class="k">ara burç</text>
 <line x1="180" y1="78" x2="180" y2="232" class="civ"/>
 <path d="M150 64 A30 9 0 1 0 210 64" class="ok" style="stroke:#15803d"/><polygon points="210,64 201,59 202,70" fill="#15803d"/>
 <text x="180" y="44" class="k" style="fill:#15803d" text-anchor="middle">direksiyon: cıvata etrafında, sınırsız</text>
 <text x="180" y="262" class="b" style="fill:#15803d" text-anchor="middle">Yatak yalnız yaylanmada eğilir: ≈ ±6–7°</text>
 <text x="180" y="280" class="k" style="fill:#15803d" text-anchor="middle">sınır 12° · yuva–plaka payı 4 mm (≈16°'de temas)</text>
</svg>'''

html = f'''<!DOCTYPE html><html lang="tr"><head><meta charset="utf-8"><style>
@page {{ size: 420mm 297mm; margin: 0 }}
* {{ box-sizing: border-box; margin: 0 }}
body {{ font-family: Inter, sans-serif; color: #111214; background: #f5f4f0; width: 1680px; padding: 40px 48px }}
h1 {{ font: 700 34px "Inter Display", Inter; letter-spacing: -.02em }}
.alt {{ color: #5d6168; font-size: 15px; margin: 6px 0 22px; max-width: 1300px; line-height: 1.5 }}
.ust {{ font: 600 12px "JetBrains Mono", monospace; letter-spacing: .14em; text-transform: uppercase; color: #9a7b33; margin-bottom: 10px }}
.g3 {{ display: grid; grid-template-columns: repeat(3, 1fr); gap: 16px }}
.g4 {{ display: grid; grid-template-columns: repeat(4, 1fr); gap: 14px }}
.kart {{ background: #fff; border: 1px solid #dcd9d1; border-radius: 10px; padding: 10px; display: flex; flex-direction: column }}
.kart img {{ width: 100%; height: 300px; object-fit: contain; background: #eceff2; border-radius: 6px }}
.g4 .kart img {{ height: 250px; object-fit: cover }}
.kart b {{ font-size: 15px; margin-top: 8px }} .kart span {{ font-size: 13px; color: #5d6168; margin-top: 2px; line-height: 1.4 }}
.satir {{ display: grid; grid-template-columns: 1fr 1fr 1.05fr; gap: 16px; margin-top: 22px }}
.sema {{ width: 100%; height: auto; background: #fff; border: 1px solid #dcd9d1; border-radius: 10px }}
.sema text {{ font-family: Inter; }} .b {{ font-size: 13px; font-weight: 700 }} .k {{ font-size: 11px; fill: #33363b }}
.kp {{ stroke: #6d28d9; stroke-width: 1.5; stroke-dasharray: 6 4 }} .cat {{ fill: #f59e0b }} .por {{ fill: #94a3b8; stroke: #64748b }}
.pors {{ fill: #94a3b8 }} .yuva {{ fill: #f59e0b }} .yat {{ fill: #e5e7eb; stroke: #6b7280; stroke-width: 2 }} .bur {{ fill: #a3a3a3 }}
.civ {{ stroke: #27272a; stroke-width: 6; stroke-linecap: round }} .ok {{ fill: none; stroke-width: 2.2 }}
.r {{ fill: #b91c1c; stroke: #b91c1c }} .g {{ fill: #15803d; stroke: #15803d }} text.r, text.g {{ stroke: none }} .okuc {{ stroke: none }}
.not {{ background: #0c0d0f; color: #ecebe6; border-radius: 10px; padding: 18px 20px; font-size: 13.5px; line-height: 1.55 }}
.not b {{ color: #cbb98b }} .not ul {{ padding-left: 18px; margin-top: 6px }} .not li {{ margin: 3px 0 }}
.dip {{ margin-top: 16px; font-size: 11px; color: #8a877f }}
</style></head><body>
<div class="ust">Vaccino · ön köşe v11 · 12 Aralık 2026</div>
<h1>Ön rotiller: cıvata kingpin yönüne döndü, teker artık tam dönüyor</h1>
<p class="alt">GE 10 E küresel yatak (SKF) kalıyor; yalnızca yönü değişti. Yatak salıncağın ucundaki kaynaklı yuvaya preslenir, poryada iki plakalı bir çatal onu üstten ve alttan sarar, M10 cıvata kingpin ekseni boyunca geçer. Direksiyon dönüşü artık yatağın kendi ekseni etrafında. Rotil noktaları, kaster ve KPI v10 ile aynı: kinematik değişmedi.</p>
<div class="g3">
 <div class="kart"><img src="{im('ust_sag.png')}"><b>Tam sağa · sol teker dışta 20,7°</b><span>Kremayer stroku −47 mm. Üstten görünüş: aracın önü aşağıda, araç içi solda; lastik gizli.</span></div>
 <div class="kart"><img src="{im('ust_duz.png')}"><b>Düz</b><span>Salıncaklar, coilover ve rot; porya çatalları rotil uçlarında.</span></div>
 <div class="kart"><img src="{im('ust_sol.png')}"><b>Tam sola · sol teker içte 23,6°</b><span>Kremayer stroku +47 mm (tasarım ±48). Salıncaklar yerinde, porya döndü.</span></div>
</div>
<div class="g4" style="margin-top:16px">
 <div class="kart"><img src="{im('rotil_ust_duz.png')}"><b>Üst rotil · düz</b><span>Turuncu: salıncak yuvası. Gri: porya çatalı, üstte somun.</span></div>
 <div class="kart"><img src="{im('rotil_ust_sol.png')}"><b>Üst rotil · tam sol</b><span>Çatal cıvata ekseni etrafında döndü; yuva yerinde.</span></div>
 <div class="kart"><img src="{im('rotil_alt_duz.png')}"><b>Alt rotil · düz</b><span>C biçimli çatal: iki plaka + dış köprü + porya koluna bağlantı.</span></div>
 <div class="kart"><img src="{im('rotil_alt_sol.png')}"><b>Alt rotil · tam sol</b><span>Köprü salıncak bacaklarının karşı tarafında: dönüşte çarpmaz.</span></div>
</div>
<div class="satir">
 {ESKI}
 {YENI}
 <div class="not"><b>Kontroller</b> [Ölçüm, CAD]
 <ul><li>Düz, tam sol ve tam sağ konumlarda tam köşe çakışma kontrolü: <b>0</b> (36 parça).</li>
 <li>Kremayer stroku ±47 mm (v5 tasarımı ±48): rot geometrisi tutarlı.</li>
 <li>Yatakta direksiyon için eğim: 0° (dönüş cıvata ekseni etrafında).</li></ul>
 <b style="display:block;margin-top:10px">Henüz yapılmadı</b>
 <ul><li>Yaylanma (±25 mm) ile direksiyonun birlikte taranması: eğim ≈ ±6–7° [hesap, yaklaşık], CAD'de doğrulanacak.</li>
 <li>Yeni çatalın ve yuvanın FEA'sı (v10 porya SF 3,4; yeni kollar hesaplanacak).</li>
 <li>Üretim çizimleri ve tam araç (v11) montajı.</li></ul>
 <b style="display:block;margin-top:10px">Parçalar</b>
 <ul><li>SKF GE 10 E × 2 (alt, üst) · M10×55 10.9 cıvata + nyloc · Ø14 ara burç × 4</li>
 <li>Salıncak ucu: Ø27×20 yuva (yatak yatağı Ø19, segman ile)</li></ul></div>
</div>
<div class="dip">Model: src/on_kose_v11.py (on_kose_v11_duz / _sol / _sag) · Görsellerde lastik ve kollu merkez gizli, jant gösterim için. Arka köşeler değişmedi (direksiyon yok).</div>
</body></html>'''
(D / "on_rotil_v11.html").write_text(html, encoding="utf-8")
js = """const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1680,height:1188},deviceScaleFactor:1.5});
await p.goto('file://'+process.argv[2]);await p.waitForTimeout(400);await p.screenshot({path:process.argv[3],fullPage:true});
await p.pdf({path:process.argv[4],width:'420mm',height:'297mm',printBackground:true,scale:0.94});await b.close();})();"""
(D / "_bas.js").write_text(js)
subprocess.run(["node", str(D / "_bas.js"), str(D / "on_rotil_v11.html"), str(D / "on_rotil_v11.png"), str(D / "on_rotil_v11.pdf")], check=True)
(D / "_bas.js").unlink()
print("tamam")
