// Convierte bloques Mermaid a SVG con el Chromium de Playwright.
// Uso: node mermaid_svg.cjs <dir_salida> <archivo1.mmd> [<archivo2.mmd> ...]
// Las etiquetas se dibujan como <text> (sin foreignObject) para que también se vean en EPUB.
const { chromium } = require("playwright");
const fs = require("fs");
const path = require("path");
const MERMAID = path.join(__dirname, "../pdf/node_modules/mermaid/dist/mermaid.min.js");

(async () => {
  const [salida, ...entradas] = process.argv.slice(2);
  const nav = await chromium.launch();
  const p = await nav.newPage();
  await p.setContent("<html><body></body></html>");
  await p.addScriptTag({ path: MERMAID });
  await p.evaluate(() => mermaid.initialize({
    startOnLoad: false, theme: "base", htmlLabels: false, fontFamily: "Lato, sans-serif",
    flowchart: { useMaxWidth: false, htmlLabels: false, curve: "basis", nodeSpacing: 34, rankSpacing: 40 },
    state: { useMaxWidth: false, htmlLabels: false },
    themeVariables: { primaryColor: "#e8f0f2", primaryBorderColor: "#176875", primaryTextColor: "#143946",
      lineColor: "#143946", secondaryColor: "#f8f3ea", tertiaryColor: "#f2f6f7", fontSize: "13px" },
  }));
  for (const f of entradas) {
    const src = fs.readFileSync(f, "utf8");
    const id = "g" + path.basename(f, ".mmd").replace(/[^a-zA-Z0-9]/g, "");
    const svg = await p.evaluate(async ([i, s]) => (await mermaid.render(i, s)).svg, [id, src]);
    fs.writeFileSync(path.join(salida, path.basename(f, ".mmd") + ".svg"), svg);
    // Copia PNG (3x) para el PDF de ReportLab, que no interpreta el CSS del SVG.
    const q = await nav.newPage({ deviceScaleFactor: 3 });
    await q.setContent(`<html><body style="margin:0;background:#fff">${svg}</body></html>`);
    await q.locator("svg").first().screenshot({ path: path.join(salida, path.basename(f, ".mmd") + ".png") });
    await q.close();
  }
  await nav.close();
})();
