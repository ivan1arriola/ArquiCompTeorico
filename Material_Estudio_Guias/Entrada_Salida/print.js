const { chromium } = require('playwright');
(async () => {
  const b = await chromium.launch();
  const p = await b.newPage();
  await p.goto('file://' + process.argv[2]);
  await p.pdf({ path: process.argv[3], format: 'A4', printBackground: true,
    displayHeaderFooter: true,
    headerTemplate: '<div style="font-size:7px;width:100%;padding:0 14mm;color:#667;font-family:Liberation Sans;display:flex;justify-content:space-between"><span>ARQUITECTURA DE COMPUTADORAS · FING / UDELAR</span><span>E/S E INTERRUPCIONES · C Y 8086</span></div>',
    footerTemplate: '<div style="font-size:7px;width:100%;padding:0 14mm;color:#667;font-family:Liberation Sans;display:flex;justify-content:space-between"><span>Notas 15 y 16 (2026) · prácticos 9 y 10 · soluciones oficiales</span><span>Página <span class="pageNumber"></span> de <span class="totalPages"></span></span></div>',
    margin: { top: '16mm', bottom: '15mm', left: '14mm', right: '14mm' } });
  await b.close();
})();
