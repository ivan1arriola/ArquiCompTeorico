# Componentes HTML para los PDF de estudio

Los PDF no son una conversión del `.md`. Cada módulo de `Material_Estudio_Personalizado/` es la
**maqueta**, y a partir de ella se arma a mano un documento HTML diseñado para imprimir, en
`PDF/fuentes/NN_Tema.html`. Ese HTML enlaza `../../Herramientas/pdf/plantilla.css` y se imprime con:

```text
cd Herramientas/pdf
node imprimir.mjs ../../PDF/fuentes/NN_Tema.html ../../PDF/NN_Tema.pdf
```

`imprimir.mjs` colorea el código (`asm`, `c`), dibuja los diagramas Mermaid y numera las páginas.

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
