# Ajustes al plan v4 del módulo 01 (26/11/2026)

Complementa `plan_v4.md`. Decisiones de la sesión principal (Opus) antes de delegar la redacción al agente `redactor` (Sonnet). El reparto lo fijó Iván el 26/11/2026: Haiku lee, Sonnet escribe y Opus analiza y cuida la calidad.

## 1. Verificación de partida

- `verif_01_v4.py` contiene los 301 casos de `verif_01_v3.py` más los casos nuevos del piloto. Comando: `python3 -I verif_01_v4.py > verif_01_v4_salida.txt`. Resultado: **353 OK, 0 discrepancias**.
- Todo número nuevo que aparezca en el módulo v4 tiene que estar en ese script. Si la redacción necesita un número que no está, se agrega al script antes de escribirlo.

## 2. Hallazgos de la búsqueda de aritmética directa (explorador, 26/11/2026)

Revisados por Opus contra los PDF:

| Hallazgo | Uso en el módulo 01 |
|---|---|
| **Examen diciembre 2023 (19 de diciembre de 2023), Pregunta 1 a):** "Considere las siguientes tiras de bits: 1010 1101 0110 1101 y 0110 1111 0000 1100. a) Calcule la suma de ambos números interpretándolos como entero sin signo de 16 bits. Indique si el resultado es representable." Respuesta oficial en el mismo archivo, pág. 1: `1 0001 1100 0111 1001`, "El resultado consta de 17 bits (hay carry), por lo cual no es representable." Archivo: `Material_Curso/Pruebas_anteriores/Letras y soluciones - Exámenes Anteriores-20261125/2023/solExAC202312-2.pdf`. Instrucciones: "No puede utilizar material ni calculadora." | Ejercicio real de **suma binaria sin signo**: cubre el objetivo 3 en base 2. Va como ⚑ en la sec. 7, letra en III.4, solución (a) oficial en S.5 y práctica guiada de la suma en columnas. La parte b) (complemento a 2) es del módulo 03 y no se incluye. La idea de "representable en 16 bits" se nombra y se remite al módulo 03. |
| Mano 3e, Problem 3-15 (impresa 90, PDF 109): resta de binarios sin signo **por complemento a 2 del sustraendo**. | Usa complemento a 2: se asigna al módulo 03. Solo se registra en el Anexo C. |
| Notas 03 2026 v5, pág. 9, sec. 3.4.1, Ejemplo 1: imprime `74 = 01001000` y `99 = 01100001`; lo correcto es `01001010` y `01100011` (verificado). | Errata para el módulo 03. Se registra en el Anexo C del 01 y en la memoria de trabajo. No se usa en el 01. |
| OpenFING: solo menciones de la suma binaria al explicar XOR (Clase 02 (2014) p030, Clase 02 (2022) p016). | No son ejercicios. No se usan. |

Acarreos de la suma del examen diciembre 2023 (verificados, del bit 15 al bit 0): `1110 1111 0000 1100`. El acarreo que sale del bit 15 es 1: por eso el resultado tiene 17 bits.

## 3. Correcciones técnicas T1–T4 (redacción exigida)

- **T1:** el criterio de parada de las multiplicaciones sucesivas es que el **residuo fraccionario** vale 0. En `0,50 × 2 = 1,00` el producto vale 1 y el residuo vale 0. Corregir en la sec. 5.2 (tabla de criterios), en el paso 4 de II.3, en el flujo de II.3 y en S.1 b).
- **T2:** en la sec. 3.2 explicar que "cortar cuando el cociente es menor que b" (Notas, PRES25) y "seguir hasta cociente 0" (Clase 02 (2022) p004, OF20 p001–p002) dan los mismos dígitos: una división más del último cociente `Nₙ < b` da `Nₙ = b·0 + Nₙ`, o sea cociente 0 y el mismo dígito como resto. Caso N = 0: el numeral es `0` (lectura propia, verificada). Verificado para b = 2..16 y N = 0..4999.
- **T3:** el Ej. 7 del Práctico 0 se resuelve **con aritmética de base 3** (desarrollo verificado abajo). El decimal queda solo como control.
- **T4:** en la sec. 5, la regla "si no es finito es periódico" vale para **números racionales**; todas las fracciones del curso lo son.

### Clasificación de resultados (sec. 5)

- **Finita:** el residuo fraccionario llega a 0 (ej. `0,25 = 0,01₂`).
- **Periódica exacta:** el desarrollo no termina, pero se identificó el período y se lo marcó; la expresión vale exactamente el número (ej. `16,16 = 10,‾28F5C‾₁₆`, verificado que vale 4/25 en la parte fraccionaria).
- **Aproximada:** se cortó con residuo no nulo, sin marcar período (ej. `0,001010001₂` para 0,16: error positivo y menor que `2⁻⁹`, verificado).

## 4. Ej. 7 en base 3 (resolución propia verificada)

Todas las cuentas son en base 3; los subíndices se omiten dentro del bloque.

```text
(1)  12·x = 2·y + 200,2
(2)  2·x − 20 = 10·y

Paso 1. Igualar los coeficientes de y. En (1) es 2 y en (2) es 10 (= 3).
        Multiplico (1) por 10 (la base: corre la coma un lugar):
        120·x = 20·y + 2002
        Multiplico (2) por 2 (tabla de base 3: 2·2 = 11, 2·20 = 110, 2·10 = 20):
        11·x − 110 = 20·y

Paso 2. Restar: 120·x − 11·x = 2002 − 110
        120 − 11   = 102     (resta en columnas con un préstamo en la primera columna)
        2002 − 110 = 1122    (préstamos en la segunda y tercera columna)
        102·x = 1122

Paso 3. x = 1122 / 102 = 11      (control: 102·11 = 102 + 1020 = 1122)

Paso 4. De (2): 10·y = 2·11 − 20 = 22 − 20 = 2   ⇒   y = 2 / 10 = 0,2
        (dividir por la base corre la coma un lugar a la izquierda)

Comprobación en base 3:
  (1)  12·11 = 202 ;  2·0,2 = 1,1 ;  200,2 + 1,1 = 202        ✔
  (2)  2·11 − 20 = 2 ;  10·0,2 = 2                            ✔

Control decimal (solo control): x = 4, y = 2/3.
```

## 5. Práctica guiada con ayuda decreciente

Todas las ayudas se rotulan "Ayuda didáctica sobre una consigna real". No se cambian los datos.

1. **Ejemplo resuelto completo:** Práctico 0 Ej. 4 a) `11,25` (OpenFING (2020) p001–p005) y 4 b) `16,16` (ya en II.3).
2. **Parcialmente resuelto:** Ej. 4 c) `0,0001` a base 2. Se dan los primeros productos (`0,0002`, `0,0004`, `0,0008`, `0,0016`) y la pista de que los productos siguen duplicándose hasta `0,8192 × 2 = 1,6384`, el primer 1, en la cifra 14. El estudiante completa las cifras 15 y 16 y la base 16. La solución completa queda en S.3.
3. **Solo pistas:** Ej. 4 d) `−10,25`: el signo se escribe delante (OF20 (2020) p011); `10 = 8 + 2`; `0,25` ya apareció en a).
4. **Pistas para la práctica autónoma:** Ej. 1 d) (dividir entre 16 dos veces; el resto 13 es `D`) y Ej. 2 f) (potencias de 16: 4096, 256, 16, 1).
5. **Suma binaria en columnas (objetivo 3):** el método de II.5 aplicado a la suma del examen diciembre 2023 P1 a) queda como ejercicio autónomo (letra en III.4); la pista dice que hay que anotar los acarreos y mirar si sale un acarreo del bit 15.

## 6. Mapa de actividades (Parte III) y simulacro

- Tabla única al principio de la Parte III con: ejercicio, origen, objetivo (1, 2 o 3), dificultad (★ a ★★★, criterio propio declarado: ★ un solo método; ★★ varios métodos o criterio de parada; ★★★ razonamiento con incógnitas o demostración) y uso (autoevaluación, guiada, autónoma, simulacro).
- **III.0 Autoevaluación:** Práctico 0 preguntas a), b), c); examen julio 2024 P3 a); Taller 0 "Cambio de base" 2 b), c), d) y 3 b). Se responden sin mirar; las respuestas están en el Anexo S.
- **Simulacro con preguntas reales de exámenes anteriores:** examen julio 2022 P4, examen julio 2024 P3 y examen diciembre 2023 P1 a). Condición: sin material ni calculadora, como dicen las instrucciones de esos tres exámenes (pág. 1). No se inventa un tiempo: no está en las fuentes.

## 7. Restricciones para la redacción

- No se cambia ninguna consigna, cita literal, fuente ni número verificado del v3.
- Las citas largas o repetidas del docente y los recuadros de libros y de material no oficial que no sostienen el razonamiento pasan a un bloque **"Profundización"** al final de su sección. No se borran.
- Se reemplazan las referencias a `verif_01.py` / `verif_01.txt` por `Proyecto/Verificaciones/01_Sistemas_de_Numeracion/verif_01_v4.py` y `verif_01_v4_salida.txt`.
- `FALTANTES` pasa a ser **Anexo C · Auditoría, verificaciones, erratas y faltantes**, con todo el contenido anterior más lo de este archivo.
- `ultima_revision` con la hora de Uruguay. En este contenedor el reloj está en UTC: usar `TZ=America/Montevideo date "+%Y-%m-%d %H:%M"`.
- No se toca ningún otro módulo.
