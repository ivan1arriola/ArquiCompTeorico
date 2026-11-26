# Auditoría de la edición de estudio del módulo 01 (Aprender / Practicar)

Fecha: 26/11/2026. Redactó el `redactor` (Sonnet) según [plan_edicion_estudio.md](plan_edicion_estudio.md); auditó la sesión principal (Opus).

## Pruebas ejecutadas

| Prueba | Resultado |
|---|---|
| `check_ediciones_01.py`: citas, líneas de cuentas y números de 3+ cifras contra el `.md` v4 y las transcripciones | 93 citas, 230 líneas de cuentas, 981 números; 18 casos marcados para revisar a mano |
| Revisión a mano de los 18 casos | Todos están en el `.md` v4 con otro formato: `653.61` / `653,61`, la demostración de agrupar (sec. 6.2), `3123.7630₈` (sec. 6.3), `0.213₈` y su polinomio auxiliar (sec. 4.1), Bryant 2.4 (sec. 7 y II.5), las potencias base 9/3 y 16/4 (R.3), los rótulos de los bloques y las bajadas de portada (texto propio, no datos). Ninguno es un dato nuevo. |
| `edicion_a_html.py` | Aprender: 12 capítulos, 132 notas ubicadas, 5 ilustraciones, 0 enlaces rotos. Practicar: 7 capítulos, 29 notas, 1 ilustración, 0 enlaces rotos. |
| Impresión y revisión visual | Aprender 41 págs., Practicar 23 págs. (antes: un PDF de 54 págs.). |

Los cálculos no se volvieron a verificar porque se copiaron del `.md` v4 (354 OK en `verif_01_v4_salida.txt`); `check_ediciones_01.py` comprueba que las cuentas sean las mismas.

## Decisiones

- Las 4 líneas "Verificado con cálculo exacto" de Practicar pasaron a notas al pie.
- Se dejaron fuera de la edición: la matriz de objetivos, la ruta y las capas, el mapa de actividades, los Anexos B y C, el material no oficial de los bloques de profundización, y los ejemplos del Taller 0 en el cap. 6 de Aprender (adelantaban la solución de "Cambio de base" 2 y 3).
- El `.md` v4 sigue siendo la fuente de verdad; la edición se regenera desde `PDF/ediciones/`.

## Cambios por la revisión de Iván (26/11/2026)

Detalle y reglas en [plan_edicion_estudio.md](plan_edicion_estudio.md), sec. 6.

- Letra más grande, tipografía incluida en el repo y sin renglones en las cuentas.
- Bloques de texto que eran tablas pasados a tablas Markdown (Aprender: conteo en cuatro bases, potencias de 2, atajos, Tabla 1, agrupación, posición y dígito de `A2Fh`, multiplicaciones de `16,16`; Practicar: tablas de adición y multiplicación de base 5 vacías y completas, multiplicaciones sucesivas de `0,0001` y de `16,16`).
- Enumeraciones pasadas a listas y partición automática de párrafos largos (`edicion_a_html.py`, función `partir_parrafos`); comprobado que las palabras son las mismas antes y después.
- Índices con tercer nivel y referencias cruzadas como enlaces (250 en Aprender, más de 150 en Practicar).
- Letras de Mano, Stallings y Bryant traducidas al español.
- `check_ediciones_01.py` sigue dando los mismos 18 casos de formato, ya revisados a mano.
