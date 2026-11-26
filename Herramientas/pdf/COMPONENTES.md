# Componentes HTML para los PDF de estudio

Los PDF no son una conversión del `.md`. Cada módulo de `Material_Estudio_Personalizado/` es la
**maqueta**, y a partir de ella se arma a mano un documento HTML diseñado para imprimir, en
`PDF/fuentes/NN_Tema.html`. Ese HTML enlaza `../../Herramientas/pdf/plantilla.css` y se imprime con:

```text
cd Herramientas/pdf
node imprimir.mjs ../../PDF/fuentes/NN_Tema.html ../../PDF/NN_Tema.pdf
```

`imprimir.mjs` colorea el código (`asm`, `c`), dibuja los diagramas Mermaid y numera las páginas.

## Estilo "libro" (piloto v4, módulo 01)

Desde el piloto v4 el HTML ya no se arma a mano: lo genera `md_a_html.py` a partir del `.md` y lo
viste `plantilla_libro.css`. El PDF no muestra las anotaciones de maquetación del `.md`:

- `> **Visual — tipo:** …` → `<figure>` numerada, con un epígrafe corto (se corta la parte que
  explica cómo se elaboró el visual).
- `> **Fuente (...):** …` → nota al pie del bloque (`span.fuente`), en gris y chica.
- `> Verificado …` → sello verde de una línea (`span.sello`).
- Docente, libro, no oficial, ⚑ preguntado → tarjetas de color con ícono.
- El Anexo C (auditoría, verificaciones y faltantes) no se imprime: queda en el `.md`.
- Las soluciones llevan insignias de color según su tipo: (a) oficial, (b) OpenFING, (c) propia.
- En los diagramas Mermaid las decisiones `{"…"}` se dibujan como hexágonos para que el
  diagrama no se achique.

**Ilustraciones calculadas.** Un comentario `<!-- ilustracion: <tipo> <args> -->` dentro del
bloque de un visual reemplaza su tabla o su bloque de texto por un SVG que `ilustraciones.py`
calcula a partir de los datos (no se dibuja a mano, así que no puede discrepar de la cuenta):

| Tipo | Ejemplo | Dibuja |
|---|---|---|
| `pesos` | `pesos 1011,11 2` | dígitos con su peso y su aporte |
| `divisiones` | `divisiones 653 5` | escalera de divisiones con los restos y la lectura de abajo hacia arriba |
| `multiplicaciones` | `multiplicaciones 0,61 2 5` | multiplicaciones sucesivas de la fracción |
| `agrupacion` | `agrupacion 1101101110000110,10100011 4` | grupos de bits y su dígito en base 2ᵏ |
| `suma` | `suma 1010110101101101 0110111100001100 2` | suma en columnas con la fila de acarreos |

**Uso** (requiere `pip install markdown-it-py beautifulsoup4` y `npm ci` en esta carpeta):

```text
cd Herramientas/pdf
python3 md_a_html.py ../../Material_Estudio_Personalizado/01_Sistemas_de_Numeracion.md ../../PDF/fuentes/01_Sistemas_de_Numeracion.html
node imprimir.mjs ../../PDF/fuentes/01_Sistemas_de_Numeracion.html ../../PDF/01_Sistemas_de_Numeracion.pdf
```

`md_a_html.py` informa cuántas figuras, ilustraciones y enlaces rotos hay (tiene que dar 0 enlaces
rotos). En Linux, la ruta del navegador se pasa con la variable `CHROME`
(`CHROME=/ruta/a/chrome node imprimir.mjs …`); sin ella se usa el Chrome de Windows.

## Edición de estudio: PDF "Aprender" y "Practicar"

Por pedido de Iván (26/11/2026), el PDF tipo libro resultaba demasiado denso. Por eso, cada módulo
piloto tiene además una **edición de estudio** en dos PDF. Se escribe en
`PDF/ediciones/NN_Tema/aprender.md` y `practicar.md`, derivados del `.md` del módulo, y se arma con
`edicion_a_html.py` + `plantilla_estudio.css`. El marcado (Idea clave, El docente, Figura, Paso a
paso, Ojo, Probá vos, Control, Preguntado en, Para profundizar, Origen y notas `[^n]` con las
fuentes, que se juntan al final de cada capítulo) está en
`Proyecto/Verificaciones/01_Sistemas_de_Numeracion/plan_edicion_estudio.md`, sec. 3.

```text
pip install markdown-it-py mdit_py_plugins beautifulsoup4
python3 edicion_a_html.py ../../PDF/ediciones/01_Sistemas_de_Numeracion/aprender.md ../../PDF/fuentes/01_Sistemas_de_Numeracion_aprender.html
node imprimir.mjs ../../PDF/fuentes/01_Sistemas_de_Numeracion_aprender.html ../../PDF/01_Sistemas_de_Numeracion_aprender.pdf
```

Además: `tipografias/` (Source Serif 4, OFL) se carga con `@font-face`; `partir_parrafos` parte los
párrafos largos sin tocar las palabras; `enlazar_referencias` convierte "capítulo N" y los punteros de
solución en enlaces; el índice llega hasta los h3. Las reglas de formato están en
`plan_edicion_estudio.md`, sec. 6.

`imprimir.mjs` lee `<html data-escala="0.81">` y lo aplica como escala de impresión (las ediciones de
estudio la usan para dar la letra aprobada por Iván: 11,4 pt de la plantilla × 0,81), y avisa si algo
sobresale del ancho útil, porque Chrome achica entonces todo el documento.

`check_ediciones_01.py` comprueba que la edición no agregue citas, cuentas ni números que no estén en
el `.md` del módulo.

Lo que sigue describe los componentes del estilo v3 (`plantilla.css`), que siguen vigentes para los
módulos no migrados.

## Qué se traslada del `.md` y qué no

- El texto, las tablas, el código, las citas y las fuentes pasan al HTML **sin cambiar el contenido**.
- Las líneas `> **Visual — <tipo>:** …` **no se imprimen**: son instrucciones. Se reemplazan por
  el visual real (tabla, diagrama Mermaid, SVG, figura) dentro de un `<figure>` con su `<figcaption>`.
- Los `<div class="bloque">` del `.md` se conservan: la plantilla impide que se corten entre páginas.
- El frontmatter YAML no se imprime; sus datos van a la portada.

## Estructura del documento

```html
<!doctype html>
<html lang="es">
<head>
  <meta charset="utf-8">
  <title>01 · Sistemas de numeración</title>
  <link rel="stylesheet" href="../../Herramientas/pdf/plantilla.css">
</head>
<body>
  <div class="portada">…</div>
  <nav class="indice">…</nav>            <!-- índice general con enlaces -->
  <section class="parte" id="parte-i">  <!-- cada parte empieza en página nueva -->
    <h1>Parte I · Teoría</h1>
    <nav class="indice">…</nav>          <!-- índice de la parte -->
    <h2 id="s1">1. …</h2>
    …
  </section>
</body>
</html>
```

## Componentes

| Uso | Marcado |
|---|---|
| Portada | `<div class="portada"><div class="curso">…</div><h1>…</h1><p class="bajada">…</p><div class="datos">Última revisión …</div></div>` |
| Índice | `<nav class="indice"><ol><li><a href="#s1">1. …</a><ol><li><a href="#s1-1">1.1 …</a></li></ol></li></ol></nav>` |
| Bloque que no se corta | `<div class="bloque">…</div>` |
| Lo que dijo el docente | `<div class="tarjeta docente"><span class="etiqueta">Lo que dijo el docente · Clase 02 (2022) · p004 00:15:07</span><p><q>cita literal</q></p></div>` |
| Del libro | `<div class="tarjeta libro"><span class="etiqueta">Del libro · Stallings 8e, sec. 19.3, pág. 19-3</span><p>…</p></div>` |
| Material no oficial | `<div class="tarjeta no-oficial"><span class="etiqueta">Material no oficial · archivo, pág. N</span><p>…</p></div>` |
| ⚑ Preguntado | `<div class="tarjeta preguntado"><span class="etiqueta">⚑ Preguntado en examen julio 2024, P3</span><p>… <a href="#ej-…">ver ejercicio</a></p></div>` |
| Fuente de un párrafo o bloque | `<span class="fuente">Notas 2026 v4.6, págs. 3–5</span>` |
| Figura | `<figure><!-- tabla, svg o pre.mermaid --><figcaption><span class="num">Figura 3.</span> Qué muestra. <span class="fuente">origen</span></figcaption></figure>` |
| Diagrama Mermaid | `<pre class="mermaid">stateDiagram-v2 …</pre>` dentro de un `<figure>` |
| Tabla de verdad | `<table class="verdad">…</table>` |
| Tabla de cuentas | `<table class="numerica">…</table>` |
| Código | `<pre><code class="language-asm">…</code></pre>` o `language-c`, multilínea y con `&lt;`, `&gt;`, `&amp;` escapados |
| Cuenta paso a paso | `<pre class="cuenta">…</pre>` |
| Ejercicio | `<div class="ejercicio" id="ej-p0-4"><span class="origen">Práctico 0 (2026), Ej. 4 · en OpenFING</span>…</div>` |
| Solución | `<div class="solucion" id="sol-p0-4"><span class="origen">…</span><span class="tipo oficial">oficial</span>…</div>` con `tipo` = `oficial`, `openfing`, `propia`, `no-oficial` o `no-verificada` |
| Siglas | `<table class="siglas">…</table>` en el anexo final |

## Reglas

- Ningún contenido nuevo: el HTML solo puede contener lo que está en el `.md` (y los visuales que el
  `.md` declara, dibujados a partir de la fuente que indica).
- Los `id` del HTML son cortos y estables (`s1`, `s1-2`, `ej-p0-4`, `sol-p0-4`). Todos los enlaces
  internos apuntan a un `id` existente.
- Una figura por visual declarado, numeradas en orden.
