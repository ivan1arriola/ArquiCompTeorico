// Imprime a PDF el HTML de un documento V6 con el Chromium de Playwright.
// Uso: node imprimir.cjs <entrada.html> <salida.pdf> "<título corriente>"
const { chromium } = require("playwright");
const path = require("path");

(async () => {
  const [entrada, salida, titulo = ""] = process.argv.slice(2);
  const navegador = await chromium.launch();
  const pagina = await navegador.newPage({ viewport: { width: 650, height: 1100 } });
  await pagina.goto("file://" + path.resolve(entrada), { waitUntil: "load" });
  await pagina.evaluate(() => document.fonts.ready);
  await pagina.emulateMedia({ media: "print" });
  // Aviso si algo sobresale del ancho útil (Chrome achicaría la página entera).
  const anchoUtil = (210 - 38) / 25.4 * 96;
  const sobran = await pagina.evaluate((ancho) =>
    [...document.querySelectorAll("table, pre, figure img, svg")]
      .filter((e) => e.getBoundingClientRect().width > ancho + 2)
      .map((e) => e.tagName + ": " + e.textContent.slice(0, 40)), anchoUtil);
  if (sobran.length) console.warn("AVISO, sobresale del ancho útil:", sobran);
  const esc = (t) => t.replace(/[&<>]/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;" }[c]));
  await pagina.pdf({
    path: salida,
    preferCSSPageSize: true,
    printBackground: true,
    outline: true,
    tagged: true,
    displayHeaderFooter: true,
    headerTemplate: `<div style="width:100%;font:7.5pt Lato,sans-serif;color:#52636a;padding:0 19mm;display:flex;justify-content:space-between"><span>Arquitectura de Computadoras · FING</span><span>${esc(titulo)}</span></div>`,
    footerTemplate: `<div style="width:100%;font:8pt Lato,sans-serif;color:#143946;text-align:center"><span class="pageNumber"></span></div>`,
  });
  await navegador.close();
  console.log("PDF:", salida);
})();
