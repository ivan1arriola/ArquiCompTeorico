# Diagnóstico inicial del módulo 01 (versión v3) — piloto del Estilo v4

- **Archivo auditado:** `Material_Estudio_Personalizado/01_Sistemas_de_Numeracion.md`, versión del commit `4b20cad` (Estilo v3, `ultima_revision: 2026-11-25 16:08`).
- **Fecha del diagnóstico:** 2026-11-25. Lo hizo la sesión principal (Opus), leyendo el módulo y contrastándolo con el §9.1 de `Proyecto/MARCO_DIDACTICO_V4.md`.
- **Verificación reproducible de partida:** `verif_01_v3.py` (el script de la versión v3, que estaba en un directorio temporal de sesión) se copió a esta carpeta y se ejecutó desde acá: `python -I verif_01_v3.py`. Salida en `verif_01_v3_salida.txt`: **301 OK, 0 discrepancias**. Esa cifra cubre cálculos, no la redacción ni el método.

## 1. Errores técnicos

| # | Dónde | Problema | Corrección prevista |
|---|---|---|---|
| T1 | Parte I §5.2 (tabla de criterios) y Parte II §II.3, paso 4 | El criterio de parada dice "el producto da 0". Es incorrecto: en `0,50 × 2 = 1,00` el producto es 1 y lo que se anula es el **residuo fraccionario**. | Reformular: se para cuando el residuo fraccionario es 0. |
| T2 | Parte I §3.2 (tabla de 653 → base 5) | Mezcla dos criterios de corte: "cortar cuando el cociente es menor que b" (Notas) y "seguir hasta cociente 0" (Clase 02 (2022), OpenFING 2020), sin decir que son equivalentes. No trata el caso N = 0. | Explicar la equivalencia (el último cociente menor que b es el último dígito; una división más da cociente 0 y ese mismo dígito como resto). Tratar N = 0 como caso límite, marcado como lectura propia. |
| T3 | Parte II §II.6 y Anexo S, Ej. 7 del Práctico 0 | La letra pide "trabajando en base 3". El desarrollo resuelve en decimal y recién comprueba en base 3. | Desarrollar la eliminación con aritmética de base 3. Dejar el decimal solo como control. |
| T4 | Parte I §5 (introducción) | La regla "cuando no es finito, es periódico" vale para racionales. No se dice. | Aclarar que vale para fracciones racionales (todas las del curso lo son). |

## 2. Problemas pedagógicos (respecto del marco v4)

- No hay **guía de aprendizaje**: conocimientos previos, mapa conceptual, ruta de estudio ni matriz de objetivos con evidencia y estado.
- La teoría sigue el orden de las Notas, pero no **activa conocimientos previos**: no parte del decimal conocido para llegar a la generalización.
- No distingue de forma explícita **valor**, **numeral** (la escritura en una base) y **patrón de bits** con ancho fijo. Esa distinción prepara el módulo 03.
- **No hay práctica guiada con ayuda decreciente.** Hay ejemplos resueltos (Parte II) y ejercicios autónomos (Parte III), pero no hay pasos intermedios: ejercicio parcialmente resuelto, pistas.
- Los ejercicios de la Parte III no indican **dificultad estimada** ni **objetivo cubierto**.
- No hay **autoevaluación** (recuperación sin mirar) ni **simulacro** con preguntas reales.
- No hay **cierre de repaso**: guía de selección del algoritmo, tabla de potencias y correspondencias, errores críticos.
- No se distinguen las **capas de lectura** (esencial, comprensión profunda, profundización). Los recuadros de libros y de material no oficial interrumpen el recorrido principal.
- Falta un visual de **pesos posicionales**.

## 3. Problemas editoriales y de trazabilidad

- La verificación vivía en un directorio temporal. Ya se movió a esta carpeta.
- No hay **Anexo C** de auditoría: las verificaciones y erratas están repartidas entre "Faltantes", notas de verificación y el Anexo B.
- Hay varias citas del docente seguidas para un mismo punto (§3.2, §6.1), que se pueden mover a profundización.

## 4. Fortalezas que se conservan

- Las fuentes están bien identificadas y las citas del docente son textuales (comprobado con un script contra las transcripciones).
- Todas las consignas son reales, y el Ej. 4 del Práctico 0, resuelto en OpenFING, está incluido.
- Hay visuales derivados de las Notas: escaleras de divisiones, tablas de multiplicaciones, agrupación de bits y Tabla 1.
- Las erratas de las fuentes están detectadas y conservadas: Notas pág. 6 (`3123.7630₈`), Bryant 2.1 A y B, Stallings Tabla 19.1.
- Las soluciones van separadas de las letras y cada una declara su tipo.

## 5. Rúbrica inicial (marco v4, §10)

| Criterio | Máx. | Puntos | Justificación |
|---|---:|---:|---|
| Cobertura de objetivos oficiales | 15 | 12 | Los 3 objetivos tienen teoría y ejercicios. Falta matriz con evidencia y estado. La aritmética directa en base 2 tiene poca práctica real. |
| Exactitud matemática y técnica | 15 | 10 | Errores T1 a T4. Los cálculos están bien (301 OK). |
| Claridad pedagógica desde cero | 15 | 11 | La prosa explica el porqué, pero no activa conocimientos previos y no distingue valor, numeral y patrón de bits. |
| Progresión del aprendizaje | 10 | 6 | No hay ruta de estudio ni paso del ejemplo resuelto a la práctica autónoma. |
| Calidad de ejemplos y demostraciones | 10 | 8 | Los ejemplos son reales y están bien desarrollados. |
| Calidad y pertinencia de visuales | 10 | 7 | Los visuales son correctos. Falta el de pesos posicionales y el mapa conceptual. |
| Práctica guiada y autónoma | 10 | 4 | No hay práctica guiada. Los ejercicios no tienen dificultad ni objetivo. |
| Preparación para evaluaciones | 5 | 4 | Lo preguntado está marcado y hay preguntas de examen. No hay simulacro. |
| Integración y transferencia | 5 | 3 | Hay un puente con el Lab 1. Las conexiones con los módulos 03 y 11 son mínimas. |
| Trazabilidad y reproducibilidad | 5 | 3 | Las fuentes son excelentes, pero la verificación no estaba en el repositorio. |
| **Total** | **100** | **68** | |
