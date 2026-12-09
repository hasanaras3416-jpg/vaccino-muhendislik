// HTML → PDF (A4) ve isteğe bağlı sayfa önizlemeleri. Kullanım: node araclar/html_pdf.js giris.html cikis.pdf [onizleme_klasoru sayfa_sayisi]
const { chromium } = require('playwright');
(async () => {
  const [, , giris, cikis, onizleme, n] = process.argv;
  const br = await chromium.launch(); const pg = await br.newPage();
  await pg.goto('file://' + require('path').resolve(giris)); await pg.waitForTimeout(800);
  await pg.pdf({ path: cikis, format: 'A4', printBackground: true, preferCSSPageSize: true });
  if (onizleme) {
    await pg.setViewportSize({ width: 794, height: 1123 });
    const sayfalar = await pg.$$('section.sayfa');
    for (let i = 0; i < sayfalar.length; i++) await sayfalar[i].screenshot({ path: `${onizleme}/onizleme_${String(i + 1).padStart(2, '0')}.png` });
  }
  await br.close();
})();
