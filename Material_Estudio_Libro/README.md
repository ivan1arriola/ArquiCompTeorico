# Libro V7 — organización por capítulo

Cada carpeta contiene un único Markdown canónico (`capitulo.md`), un manifiesto `fuentes.json` con las rutas y blobs de las Notas de Teórico originales y subcarpetas de recursos. El PDF original permanece intacto en Material_Curso.

| Carpeta | Uso |
|---|---|
| tablas/ | CSV de tablas extraídas o verificadas; tabla legible también en el Markdown |
| ilustraciones/ | Figuras, fotografías y recortes del original, con página de origen |
| diagramas/ | Diagramas vectoriales extraídos y fuentes editables Mermaid/SVG |
| maquinas_de_estado/ | Fuentes editables de máquinas de estado y tablas de transición |
| circuitos/ | Esquemas lógicos y eléctricos, preferentemente editables |
| codigo/ | C, ASM, ejemplos y programas ejecutables |
| verificaciones/ | Resultados, trazas, pruebas y auditoría de fidelidad |

## Flujo obligatorio

1. Convertir las Notas a Markdown (sin enriquecer ni resumir). Ejecutar desde la raíz: `python -m pip install -r Herramientas/v6/requisitos_conversion.txt`, luego `python Herramientas/v6/convertir_notas.py --solo-plan` y `python Herramientas/v6/convertir_notas.py`. Se puede limitar con `--capitulo 15`. El conversor no sobrescribe capítulos ya convertidos o enriquecidos.
2. Revisar visualmente cada página original: títulos, párrafos, fórmulas, símbolos, tablas, figuras, pies, referencias cruzadas y código. Los recortes automáticos son candidatos, no una clasificación certificada; moverlos a la categoría correcta y corregir enlaces. Registrar el cotejo en verificaciones/. No inventar contenido ilegible. Confirmar el estado en fuentes.json y guardar el Markdown base en un commit independiente.
3. Enriquecer **el mismo capitulo.md** con aportes docentes, bibliográficos, métodos, errores, consignas reales y soluciones verificadas, sin borrar contenido de la Nota. Identificar lo añadido y su fuente exacta. Conservar la trazabilidad por página; para X86 respetar las cuatro fuentes.
4. Cubrir todo el catálogo de evaluaciones, verificar y actualizar memoria de trabajo. Generar el libro con `Herramientas/v6/construir_libro.sh Material_Estudio_Libro` y revisar PDF y EPUB.

## Estado inicial

Las veinte carpetas están preparadas, con sus fuentes oficiales identificadas por ruta y SHA. La extracción automática inicial y una segunda pasada corregida se ejecutaron mediante GitHub Actions en la rama del PR #4. El informe [auditoria_extraccion.json](auditoria_extraccion.json) acredita 516 páginas, 130 tablas candidatas, 955 recortes candidatos y 282 alertas de heurística. Cada página tiene referencia visual y texto bruto en verificaciones/. No se ha completado el cotejo ni el enriquecimiento. No ejecutar nuevamente el workflow temporal sobre capítulos modificados.
