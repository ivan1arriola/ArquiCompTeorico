// Imprime a PDF un documento HTML diseñado a partir de un módulo (Estilo v3).
// Uso: node imprimir.mjs <entrada.html> <salida.pdf>
import { readFile } from "node:fs/promises";
import { createRequire } from "node:module";
import path from "node:path";
import { pathToFileURL } from "node:url";
import puppeteer from "puppeteer-core";
import hljs from "highlight.js/lib/core";
import x86asm from "highlight.js/lib/languages/x86asm";
import c from "highlight.js/lib/languages/c";

hljs.registerLanguage("asm", x86asm);
hljs.registerLanguage("c", c);

const require = createRequire(import.meta.url);
// Ruta del navegador: variable de entorno CHROME, o Chrome de Windows por defecto.
const CHROME = process.env.CHROME || "C:/Program Files/Google/Chrome/Application/chrome.exe";

const [entrada, salida] = process.argv.slice(2);
if (!entrada || !salida) {
  console.error("Uso: node imprimir.mjs <entrada.html> <salida.pdf>");
  process.exit(1);
}

const navegador = await puppeteer.launch({ executablePath: CHROME, headless: true, args: process.env.CHROME ? ["--no-sandbox"] : [] });
try {
  const pagina = await navegador.newPage();
  await pagina.goto(pathToFileURL(path.resolve(entrada)).href, { waitUntil: "load" });

  // Colorea el código: el texto se resalta en Node y se reinserta en la página.
  const bloques = await pagina.$$eval("pre > code[class*='language-']", (codigos) =>
    codigos.map((codigo) => ({
      lenguaje: codigo.className.match(/language-(\w+)/)[1],
      texto: codigo.textContent,
    })),
  );
  const resaltados = bloques.map(({ lenguaje, texto }) =>
    hljs.getLanguage(lenguaje) ? hljs.highlight(texto, { language: lenguaje }).value : null,
  );
  await pagina.$$eval(
    "pre > code[class*='language-']",
    (codigos, html) => codigos.forEach((codigo, i) => {
      if (html[i] !== null) {
        codigo.innerHTML = html[i];
        codigo.classList.add("hljs");
      }
    }),
    resaltados,
  );
  await pagina.addStyleTag({ path: require.resolve("highlight.js/styles/github.min.css") });

  // Dibuja los diagramas Mermaid antes de imprimir.
  if (await pagina.$("pre.mermaid")) {
    await pagina.addScriptTag({ path: require.resolve("mermaid/dist/mermaid.min.js") });
    await pagina.evaluate(async () => {
      mermaid.initialize({
        startOnLoad: false,
        theme: "base",
        fontFamily: "Inter, Segoe UI, Arial",
        flowchart: { useMaxWidth: false, wrappingWidth: 240, nodeSpacing: 30, rankSpacing: 34, padding: 10 },
        themeVariables: {
          primaryColor: "#e8f0fa",
          primaryBorderColor: "#1f5fa8",
          primaryTextColor: "#1b2333",
          lineColor: "#1f5fa8",
          secondaryColor: "#e9f5ee",
          tertiaryColor: "#fcf3e3",
          fontSize: "13px",
        },
      });
      await mermaid.run({ querySelector: "pre.mermaid" });
    });
  }

  // Aviso: si algo sobresale del ancho útil, Chrome achica todo el documento al imprimir y la
  // letra queda más chica que la definida en la plantilla. 635 px = A4 menos 21 mm de margen.
  // Escala de impresión: el HTML puede pedirla con <html data-escala="0.81"> (las ediciones de
  // estudio la usan para que la letra salga del tamaño que se aprobó). El ancho útil de
  // maquetación pasa a ser 635 / escala.
  const escala = Number(await pagina.evaluate(() => document.documentElement.dataset.escala || 1));
  await pagina.setViewport({ width: Math.round(635 / escala), height: 1123 });
  await pagina.emulateMediaType("print");
  const sobran = await pagina.evaluate(() => {
    const ancho = document.documentElement.clientWidth;
    return [...document.querySelectorAll("body *:not(.portada):not(.portada *)")]
      .filter((el) => el.getBoundingClientRect().right > ancho + 2 && el.getBoundingClientRect().width > 20)
      .slice(0, 5)
      .map((el) => `${el.tagName.toLowerCase()}.${el.className.baseVal ?? el.className}: ${el.textContent.slice(0, 40).replace(/\s+/g, " ")}`);
  });
  if (sobran.length) console.warn("AVISO: sobresalen del ancho útil (se achica toda la página):", sobran);
  await pagina.pdf({
    path: salida,
    printBackground: true,
    preferCSSPageSize: true,
    scale: escala,
    displayHeaderFooter: true,
    headerTemplate:
      '<div style="width:100%;font-size:7.5pt;color:#8a94a6;text-align:right;' +
      'padding-right:17mm;font-family:Inter,Segoe UI,Arial"><span class="title"></span></div>',
    footerTemplate:
      '<div style="width:100%;font-size:8pt;color:#5b6576;text-align:center;">' +
      '<span class="pageNumber"></span> / <span class="totalPages"></span></div>',
  });
  console.log(`PDF generado: ${salida}`);
} finally {
  await navegador.close();
}
