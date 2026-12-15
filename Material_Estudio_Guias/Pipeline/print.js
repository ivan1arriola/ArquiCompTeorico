const { chromium } = require('playwright');
(async () => {
  const b = await chromium.launch();
  const p = await b.newPage();
  await p.goto('file://' + process.argv[2]);
  await p.pdf({ path: process.argv[3], format: 'A4', printBackground: true,
    displayHeaderFooter: true,
    headerTemplate: '<div style="font-size:7px;width:100%;padding:0 14mm;color:#667;font-family:Liberation Sans;display:flex;justify-content:space-between"><span>ARQUITECTURA DE COMPUTADORAS · FING / UDELAR</span><span>PIPELINE · GUÍA CORREGIDA</span></div>',
    footerTemplate: '<div style="font-size:7px;width:100%;padding:0 14mm;color:#667;font-family:Liberation Sans;display:flex;justify-content:space-between"><span>Nota 18 (v4.3c) · OpenFING 2022 clase 19 · soluciones oficiales</span><span>Página <span class="pageNumber"></span> de <span class="totalPages"></span></span></div>',
    margin: { top: '16mm', bottom: '15mm', left: '14mm', right: '14mm' } });
  await b.close();
})();
