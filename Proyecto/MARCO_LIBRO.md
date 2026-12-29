# Marco del libro único (V7)

**Decidido por Iván:** 06/12/2026, 02:42–02:44 (hora de Uruguay). **Examen objetivo:** 15/12/2026, 13:00.
**Reemplaza a V6** (`MARCO_V6.md`, 8 documentos abreviados), que queda como antecedente: Iván lo encontró demasiado resumido para ser didáctico.

## 1. Qué es

Un **solo documento** (PDF + EPUB) con todo el material del curso, en `Material_Estudio_Libro/`. Tiene un capítulo por Nota de Teórico, en el orden del curso: 01–14, X86, 15, 16, 19, 18, SUP (20 capítulos; no hay Nota 17; la 00 queda fuera). Formato largo, con la Nota y las clases como base y aportes de docentes, bibliografía, prácticos, parciales y exámenes.

## 2. Criterios mínimos (Iván, 06/12/2026 02:43)

1. **Debe tener todo el material para resolver cualquiera de los parciales y exámenes del catálogo** (`Material_Curso/Pruebas_anteriores/`).
2. **Debe tener toda la información mencionada en las Notas**, aunque sea copiada y pegada.

Cómo se cumplen:

- **Nota completa.** Cada capítulo incluye el texto íntegro de su Nota (secciones, definiciones, ejemplos, tablas como tablas reales y figuras recortadas del PDF original con su pie). Se marca con la referencia de página de la Nota. No se resume ni se omite contenido de la Nota.
- **Cobertura del catálogo.** Cada capítulo cierra con la tabla "Del catálogo" que lista todas las preguntas y problemas del tema en parciales y exámenes (origen exacto) e indica la sección del libro que da el método. Se resuelven completos los representativos de cada tipo; los demás quedan referenciados con su solución oficial. Un tipo de ejercicio del catálogo sin método en el libro es un defecto.

## 3. Estructura de cada capítulo

1. **En el examen:** apariciones del tema en el catálogo y objetivos del programa 2026.
2. **La Nota, completa:** texto de la Nota con recuadros de aportes intercalados donde aclaran:
   - `::: docente` — clase OpenFING (curso, año, número de clase y marca temporal);
   - `::: libro` — Mano 3.ª, Stallings 8.ª, CS:APP 3.ª (capítulo y página impresa); H&P marcado como complementario;
   - `::: ojo` — errores frecuentes y erratas detectadas.
3. **Método paso a paso** para cada tipo de ejercicio del catálogo.
4. **Ejercicios resueltos:** consigna real completa antes de la solución, origen exacto, solución marcada oficial o propia, verificada (script, C compilado, traza 8086, tabla de verdad).
5. **Del catálogo:** tabla de cobertura (criterio 1).
6. **Resumen** del capítulo y **fuentes**.

## 4. Producción

<<<<<<< HEAD
- Fuentes: `Material_Estudio_Libro/capitulos/<ID>_<Nombre>.md`; orden en `orden.txt`; metadatos en `libro.yaml`; figuras en `Material_Estudio_Libro/figuras/`.
- **PDF final (pedido de Iván, 06/12 02:48): se genera con la herramienta de PDF de Claude (ReportLab), no con el motor HTML del repo:** `python3 Herramientas/libro/md_a_pdf.py Material_Estudio_Libro` → `Arquitectura_de_Computadoras_Libro.pdf`. Pandoc solo lee el Markdown (AST) y dibuja las figuras Mermaid (PNG). Tipografías Noto Sans y Lato, con DejaVu para símbolos.
- EPUB: `Herramientas/v6/construir_libro.sh` (Pandoc).
- Herramientas del libro: `Herramientas/libro/nota_a_md.py` (borrador Markdown de una Nota desde el PDF), `recorte.sh` (recorte de figuras del PDF de la Nota) y `catalogo.py` (arranque de cada pregunta del catálogo → `Proyecto/Catalogo/arranques.tsv`).
=======
- Fuentes: `Material_Estudio_Libro/capitulos/<ID>_<Nombre>/capitulo.md`; orden en `orden.txt`; metadatos en `libro.yaml`; recursos en subcarpetas de cada capítulo.
- Generador: `Herramientas/v6/construir_libro.sh Material_Estudio_Libro` → `Arquitectura_de_Computadoras_Libro.pdf` y `.epub` (estilo Libro aprobado el 28/11).
>>>>>>> origin/main
- Los capítulos se redactan por **peso en exámenes** (15–16, X86, 06–09, 19, 04–05, 07–08–10–11, 01–03, 12–14–18–SUP) para que, si no se llega a todo, lo que falte sea lo que menos puntos da. El libro se regenera y entrega después de cada capítulo; los capítulos pendientes aparecen marcados "en preparación".
- Siguen vigentes las reglas de `CLAUDE.md`: no inventar, origen exacto, verificar, registrar discrepancias. El trabajo lo hace la sesión principal sin subagentes (pedido de Iván del 26/11 por costo).

## 5. Organización por capítulo (06/12/2026)

Por decisión de Iván, cada capítulo tiene una carpeta autónoma y un único Markdown canónico, que debe comenzar como conversión fiel de la Nota o Notas oficiales. Primero convertir y cotejar; guardar esa base en Git antes de enriquecerla. No redactar un resumen sustitutivo. Los recursos (tablas, ilustraciones, diagramas, máquinas de estado, circuitos, código y verificaciones) se guardan en sus respectivas subcarpetas. Ver [estructura y procedimiento](../Material_Estudio_Libro/README.md). Las versiones anteriores son cantera únicamente después del cotejo de la Nota.
