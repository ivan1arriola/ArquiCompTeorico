# Ítems de pruebas del módulo 04: letras y soluciones oficiales transcritas

Transcripción de las letras y de las soluciones oficiales (plan §8), con los complementos leídos de la imagen de cada página y escritos con apóstrofo. Cada resultado está comprobado en [verif_04_items_salida.txt](verif_04_items_salida.txt) (35 OK). Las figuras de circuitos están recortadas de la letra en `PDF/ediciones/04_Algebra_de_Boole/figuras/`.

Prefijos: EX = `Material_Curso/Pruebas_anteriores/Letras y soluciones - Exámenes Anteriores-20261125/`, PA = `Material_Curso/Pruebas_anteriores/Letras y soluciones - Parciales Anteriores-20261125/`. Páginas del PDF.

## Examen feb. 2026, Pregunta 1 — EX `2026/solExAC202602.pdf`
- Letra (pág. 1): "Escriba la tabla de verdad y minimice utilizando Karnaugh la siguiente expresión booleana de cinco variables: f(a, b, c, d, e) = (a·b' + d)·(a'·e' + c) + c'·e + c'·a·d + c·a·d'·e"
- Solución (págs. 3–4): tabla de 32 filas; por bloques de `abc` (columnas de = 00, 01, 10, 11): 000→0111, 001→0011, 010→0111, 011→0011, 100→0111, 101→1111, 110→0111, 111→0111. Mapas a=0 y a=1. Resultado: `f = d + c'e + ab'c + ae` .

## Examen jul. 2026, Pregunta 1 — EX `2026/solExAC202607.pdf`
- Letra (pág. 1): "Utilizando mapas de Karnaugh, diseñe un circuito combinatorio que reciba como entrada un número de 5 bits en representación binaria y devuelva si el número es primo (1) o no (0)."
- Solución (págs. 4–5): "Los números primos representables en 5 bits son 2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31". Tabla `abcde`; mapas a=0 y a=1; `f = b'de + ab'c'e + abce + a'c'de + a'cd'e + a'b'c'd`; circuito con seis AND y una OR. Es el mismo mapa y la misma expresión que el ejemplo de 5 variables de las Notas pág. 14.

## Examen jul. 2025, Pregunta 3 — EX `2025/solExAC202507.pdf`
- Letra (pág. 1): "Construir las compuertas AND, OR y NOT únicamente con compuertas NAND."
- Solución (págs. 4–5), # = NAND: NOT `a#a = (a·a)' = a'`; AND `(a#b)#(a#b) = (a#b)' = ((a·b)')' = a·b`; OR `(a#a)#(b#b) = ((a#a)·(b#b))' = (a#a)' + (b#b)' = a·a + b·b`, y el último paso dice "= a.b". **Errata:** debe decir `a + b` (la figura de la misma solución está rotulada a + b). Circuitos: NOT = NAND(a,a); AND = NAND(NAND(a,b), NAND(a,b)); OR = NAND(NAND(a,a), NAND(b,b)).

## Examen feb. 2025, Pregunta 4 — EX `2025/solExAC202502.pdf`
- Letra (pág. 1): "Minimice utilizando Karnaugh la función de 4 variables Σ(0, 1, 2, 7, 8, 9, 10, 13, 14, 15)."
- Solución (pág. 4): tabla y mapa `cd\ab` con cinco grupos: `f = b'd' + b'c' + bcd + abd + abc`. Hay cuatro mínimos (verif_04_items): difieren en cómo se cubren las celdas 13 y 14; la solución da uno.

## Parcial 2024, Pregunta 2 — PA `2024/solPrimerParcialAC2024.pdf`
- Letra (pág. 1): "Dada la función f(a, b, c) = ab + a'bc' a) Dar la expresión booleana como suma de productos canónicos. b) Dar la expresión mínima en dos niveles, aplicando Karnaugh. c) Dar la expresión mínima en dos niveles, aplicando Karnaugh, pero agrupando ceros (producto de sumas)."
- Solución (págs. 3–4): tabla con f = 1 en 010, 110, 111. a) `f = a'bc' + abc' + abc`. b) `f = ab + bc'`. c) `f = b(a + c')`.

## Examen feb. 2024, Pregunta 2 — EX `2024/solExAC202402.pdf`
- Letra (pág. 1): "Calcule una expresión booleana mínima en dos niveles usando solamente compuertas OR, AND y NOT para la salida S dada por el siguiente circuito:" (figura: `figuras/examen_2024_02_preg2.png`). Lectura de la figura: S = NOR(NOT(NAND(a,b)), NAND(a,c)) + NAND(NOR(a,b), AND(b,c)).
- Solución (pág. 3): tabla con S = 1 en las 8 filas. "la expresión booleana mínima en dos niveles no incluye conectivas binarias y es f(a,b,c)=1". Justificación: `((a+b)'·bc)' = (a+b)'' + (bc)' = a + b + b' + c' = 1 (neutro del OR)`. **Nota:** la solución lo llama "neutro del OR"; en las Notas el neutro del OR es 0 (axioma 3) y lo que se usa es `b + b' = 1` (axioma 6) y `x + 1 = 1` (neutros cruzados). El resultado es correcto.

## Examen jul. 2023, Pregunta 4 — EX `2023/solExAC202307.pdf`
- Letra (pág. 2): "Escriba una expresión booleana de cuatro variables, que contenga ocho términos canónicos y que no sea minimizable."
- Solución (pág. 2): mapa `xy\zw` en damero (unos en 0, 3, 5, 6, 9, 10, 12, 15): "No hay agrupamientos de 2 o más celdas posibles". `f = x'y'z'w' + x'y'zw + x'yz'w + x'yzw' + xyz'w' + xyzw + xy'z'w + xy'zw'`.

## Examen dic. 2022, Pregunta 4 — EX `2022/solExAC202212.pdf` (misma letra que Examen dic. 2011, Pregunta 1 — EX `2011/solExArqComp20111223.pdf`, sol. págs. 1–2)
- Letra (pág. 1): "Partiendo de la expresión de suma de productos canónicos de una función booleana, explique por qué la compuerta NAND se considera un conjunto logicamente completo. Justifique detalladamente."
- Solución (pág. 4): NOT a = a NAND a = NOT(a AND a) = NOT(a). AND: NOT(NAND(a,b)) = NOT(NOT(a AND b)) = a AND b. OR: NOT(NOT(a) AND NOT(b)) = a OR b (De Morgan). (La de 2011 usa la notación # de las Notas.)

## Examen jul. 2020, Pregunta 3 — EX `2020/solExAC202007.pdf`
- Letra (pág. 1): "Utilice el metodo de Karnaugh para minimizar la función de 4 variables definida por la expresión: f(a, b, c, d) = a'bc' + a'c + abcd + bc'"
- Solución (págs. 3–4): unos en 2, 3, 4, 5, 6, 7, 12, 13, 15; mapa `ab\cd`; `f = bc' + bd + a'c`.

## Examen jul. 2019, Pregunta 2 — EX `2019/solExAC201907.pdf`
- Letra (pág. 1): "a) Explique para qué se utilizan los diagramas de Karnaugh en la construcción de circuitos. b) Minimice la siguiente función booleana: f(a,b,c,d) = σ(0,1,2,4,5,6,8,10,11,12,14,15)"
- Solución (págs. 4–5): a) explicación en texto. b) mapa `ab\cd`; `F = a'c' + ac + d'`.

## Examen jul. 2018, Pregunta 1 — EX `2018/solExAC201807.pdf`
- Letra (pág. 1): "Minimice las siguientes expresiones booleanas utilizando mapas de Karnaugh: f(x,y,w,z) = Σ(0,2,6,7,10,12,14) g(x,y,w,z) = Π(1,3,4,5,8,9,11,13,15)"
- Solución (pág. 4): `f = wz' + x'y'z' + xyz' + x'yw`; `g = f` (los ceros de g son justo los puntos donde f vale 0).

## Examen feb. 2017, Pregunta 1 — EX `2017/solExAC201702.pdf`
- Letra (pág. 1): "Expresar la función mayoría de tres variables en notación Σ (sigma = suma de productos canónicos) y minimizarla utilizando Karnaugh."
- Solución (pág. 3): `M = Σ(3, 5, 6, 7)`; mapa; `M = ab + ac + bc`.

## Examen jul. 2017, Pregunta 1 — EX `2017/solExAC201707.pdf`
- Letra (pág. 1): "Demuestre que la expresión f = bc + ab + ab'c + a'bc y el siguiente circuito representan la misma función booleana." (figura: `figuras/examen_2017_07_preg1.png`: AND(a,b), AND(a,c), AND(b,c) y una OR).
- Solución (pág. 4): el circuito es `g = ab + bc + ac`; tablas de f y de g iguales: 1 en 011, 101, 110, 111.

## Examen jul. 2016, Pregunta 3 — EX `2016/solExAC201607.pdf`
- Letra (pág. 1): "Minimice la siguiente expresión booleana utilizando mapas de Karnaugh F(A,B,C,D) = Σ(0,2,4,7)"
- Solución (págs. 3–4): tabla y mapa `ab\cd`; `F = a'c'd' + a'b'd' + a'bcd`.

## Examen jul. 2013, Pregunta 2 — EX `2013/solExAC220130729.pdf`
- Letra (pág. 1): "¿Cuál es el propósito de utilizar los diagramas de Karnaugh en la construcción de circuitos? ¿Cuál es la tabla de verdad para la función implementada por el siguiente circuito?" (figura: `figuras/examen_2013_07_preg2.png`: `F = ((A' + B) ⊕ C') ⊕ A`).
- Solución (pág. 2): propósito en texto; tabla A B C → F: 000:0, 001:1, 010:0, 011:1, 100:0, 101:1, 110:1, 111:0.

## Parcial 2015 — PA `solParcial2015.pdf`
- Letra (pág. 1): "Demuestre que la minimización con mapas Karnaugh no es única."
- Solución (pág. 1): mapa `a\bc` con unos en 0, 1, 3, 4, 7: "se puede minimizar como f = b'c' + bc + a'b' o como f = b'c' + bc + a'c".

## Parcial 2011, Pregunta 2 — PA `solParcial2011.pdf`
- Letra (pág. 1): "Describa el método de Karnaugh y ejemplifique minimizando la función mayoría de tres variables."
- Solución (pág. 3): descripción del método; M = 1 en 011, 101, 110, 111; `M = ab + ac + bc`.

## Práctico 3 (2025), Ej. 4 c) y Ej. 7 — OpenFING `Material_Curso/OpenFING/Practico_2020/2020_practico_03_ej04_ej07_ej11.md`
- Ej. 4 c): en el video (letra 2020) el docente lee "BC más DA más C" y concluye `F = AD + C` (bloque 00:10:14–00:15:13) y lo comprueba con la tabla (bloque 00:15:14–00:20:14). La letra 2025 agrega `dc(ab+dc)`, que no cambia el resultado: `bc + da + c + dc(ab+dc) = c + ad` (verif_04).
- Ej. 7 (figura: `figuras/practico3_ej7.png`): el ejercicio empieza en el bloque 00:15:14–00:20:14; en el bloque 00:20:16–00:25:18 los dos circuitos llegan a `AB + B'D + CD`. Lectura de la figura: izquierdo NAND(NAND(a,b), NAND(NAND(b,c'), d)); derecho NOT(NOR(AND(a,b), AND(b',d), AND(c,d))). Ambos = `ab + b'd + cd` (verif_04).
