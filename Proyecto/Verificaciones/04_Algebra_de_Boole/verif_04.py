#!/usr/bin/env python3
"""Verificación del módulo 04 (Álgebra de Boole): cada propiedad, tabla, Σ/Π, simplificación y
mapa de Karnaugh que usa la edición de estudio se comprueba con la tabla de verdad completa
(boole.py). Las simplificaciones se comparan con TODOS los mínimos en dos niveles exactos.
Salida: verif_04_salida.txt"""
import sys
from pathlib import Path
from boole import equivalentes, minimos, minimos_pos, unos

AQUI = Path(__file__).resolve().parent
lineas, fallas = [], 0


def ok(cond, texto):
    global fallas
    lineas.append(("OK   " if cond else "FALLA ") + texto)
    fallas += 0 if cond else 1


def igual(e1, e2, vs, texto, x=()):
    ok(equivalentes(e1, e2, vs, x), f"{texto}: {e1} = {e2}")


def es_minimo(m, vs, sol, texto, x=()):
    todos = minimos(m, vs, x)
    norm = lambda s: sorted(s)
    ok(norm(sol) in [norm(t) for t in todos], f"{texto}: {' + '.join(sol)} es mínimo · mínimos: "
       + " | ".join(" + ".join(t) for t in todos))


def seccion(t):
    lineas.append(f"\n== {t}")


# ------------------------------------------------------------------ Notas 04
seccion("Notas 04 v4.4: axiomas y propiedades (págs. 2-5) en el modelo binario")
for e1, e2, n in [("a+(b c)", "(a+b)(a+c)", "5a"), ("a(b+c)", "ab+ac", "5b"), ("a a'", "0", "6"),
                  ("a+a'", "1", "6"), ("a+a", "a", "idempotencia"), ("a a", "a", "idempotencia"),
                  ("a+1", "1", "neutros cruzados"), ("a 0", "0", "neutros cruzados"),
                  ("a''", "a", "complemento de complemento"), ("a+ab", "a", "absorción"),
                  ("a(a+b)", "a", "absorción"), ("a+a'b", "a+b", "pág. 5"), ("a(a'+b)", "ab", "pág. 5"),
                  ("(a+b)'", "a'b'", "De Morgan"), ("(ab)'", "a'+b'", "De Morgan"),
                  ("(a+b+c)'", "a'b'c'", "De Morgan 3 variables"), ("(abc)'", "a'+b'+c'", "De Morgan 3 variables")]:
    igual(e1, e2, "abc", n)

pasos = [("(a+a)·1", "idempotencia, paso 1 (3b)"), ("(a+a)·(a+a')", "idempotencia, paso 2 (6)"),
         ("a+(a·a')", "idempotencia, paso 3 (5a)"), ("a+0", "idempotencia, paso 4 (6)")]
for e, n in pasos:
    igual(e, "a+a", "a", n)
for e, n in [("a+(a+a')", "neutros cruzados, paso 1 (6)"), ("(a+a)+a'", "neutros cruzados, paso 2 (asociativa)"),
             ("a+a'", "neutros cruzados, paso 3 (idempotencia)")]:
    igual(e, "a+1", "a", n)
igual("f·f'", "0", "f", "propiedad 1 (pág. 11)")
igual("f+f'", "1", "f", "propiedad 2 (pág. 11)")

seccion("Notas pág. 8: conectivas binarias y XOR")
tabla = {"OR": "a+b", "AND": "ab", "XOR": "a^b", "NOR": "(a+b)'", "NAND": "(ab)'", "Equiv.": "(a^b)'"}
cols = {"OR": "0111", "AND": "0001", "XOR": "0110", "NOR": "1000", "NAND": "1110", "Equiv.": "1001"}
for k, e in tabla.items():
    ok("".join(str(int(i in unos(e, "ab"))) for i in range(4)) == cols[k], f"columna {k} = {cols[k]}")
ok(16 == 2 ** (2 ** 2), "hay 16 funciones de dos variables")
igual("a^b", "a'b+ab'", "ab", "definición XOR")
for e1, e2, n in [("a^(b^c)", "(a^b)^c", "asociativa"), ("a^b", "b^a", "conmutativa"),
                  ("a(b^c)", "ab^ac", "distributiva"), ("a^0", "a", "4"), ("a^1", "a'", "5"),
                  ("a^a", "0", "6")]:
    igual(e1, e2, "abc", f"XOR {n}")

seccion("Notas págs. 8-9: Σ, Π y suma de productos canónicos")
vs = "abc"
ok(unos("a'b'c+ab'c'+ab'c+abc", vs) == {1, 4, 5, 7}, "tabla pág. 8: f = Σ(1,4,5,7)")
ok(set(range(8)) - {1, 4, 5, 7} == {0, 2, 3, 6}, "tabla pág. 8: f = Π(0,2,3,6)")
igual("(a·c)+(a·b')+(a'·b'·c)", "a'b'c+ab'c'+ab'c+abc", vs, "expresión pág. 8 con paréntesis")
igual("ac+ab'+a'b'c", "a'b'c+ab'c'+ab'c+abc", vs, "expresión pág. 8 (barras leídas de la imagen)")
ok(unos("a'b'c+a'bc+ab'c'", vs) == {1, 3, 4}, "tabla pág. 9: f = a'b'c + a'bc + ab'c' = Σ(1,3,4)")
igual("(a+b+c)(a+b'+c)(a'+b+c')(a'+b'+c)(a'+b'+c')", "a'b'c+a'bc+ab'c'", vs,
      "pág. 10 (método dual, sumas canónicas de los ceros 0,2,5,6,7)")

seccion("Notas pág. 10: operadores lógicamente completos")
igual("(a'+b')'", "ab", "ab", "AND con OR y NOT")
N = lambda x, y: f"(({x})({y}))'"
igual(N("a", "a"), "a'", "ab", "NAND: a#a = a'")
igual(N(N("a", "b"), N("a", "b")), "ab", "ab", "NAND: (a#b)#(a#b) = ab")
igual(N(N("a", "a"), N("b", "b")), "a+b", "ab", "NAND: (a#a)#(b#b) = a+b")

seccion("Notas pág. 11: propiedades para simplificar y ejemplos f1, f2")
for e1, e2, n in [("g f+g' f", "f", "3"), ("g f+f", "f", "4"), ("f+f' g", "f+g", "5")]:
    igual(e1, e2, "fg", f"propiedad {n}")
igual("g·x+g·x'", "g", "gx", "propiedad 3 con x la variable que cambia entre celdas vecinas")
f1 = "a'bc+a'bc'+abc'"
igual("(a'bc+a'bc')+(a'bc'+abc')", f1, vs, "f1: el término del medio usado dos veces (idempotencia)")
igual("(a'·b)+(b·c')", f1, vs, "f1 resultado")
igual(f1, "a'b+bc'", vs, "f1")
es_minimo(unos(f1, vs), vs, ["a'b", "bc'"], "f1")
f2 = "a'b'c+ab'c+ab'c'+a'bc"
ok(unos(f2, vs) == {1, 3, 4, 5}, "f2 = Σ(1,3,4,5) (coincide con el mapa de la pág. 13)")
pasos = ["b'c+ab'c'+a'bc", "b'(c+ac')+a'bc", "b'(c+a)+a'bc", "c(b'+a'b)+ab'", "c(a'+b')+ab'",
         "ab'+a'c+b'c"]
for i, p in enumerate(pasos):
    igual(p, f2, vs, f"f2 paso {i + 1}")
es_minimo(unos(f2, vs), vs, ["a'c", "ab'"], "f2 (pág. 11 y pág. 13)")
ok(len(minimos(unos(f2, vs), vs)) == 1, "f2 tiene un único mínimo; b'c sobra (es el consenso)")

seccion("Notas págs. 12-14: diagramas de Karnaugh")
v4 = "abcd"   # índice = a b c d (a más significativo); mapa con filas cd y columnas ab
f3 = unos("a'c'd'+a'c'd+abc'd+a'bc'd", v4)
ok(f3 == {0, 1, 4, 5, 13}, "f3: celdas marcadas = {0,1,4,5,13}")
es_minimo(f3, v4, ["a'c'", "bc'd"], "f3")
f4 = {0, 1, 5, 8, 10, 12, 14}
ok(unos("a'b'c'd'+a'b'c'd+a'bc'd+ab'c'd'+ab'cd'+abc'd'+abcd'", v4) == f4, "f4: celdas marcadas")
es_minimo(f4, v4, ["ad'", "a'b'c'", "a'c'd"], "f4")
v5 = "abcde"
f5 = {2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31}
notas5 = ["b'de", "ab'c'e", "abce", "a'c'de", "a'cd'e", "a'b'c'd"]
igual("+".join(notas5), "+".join("".join(v + ("" if (k >> (4 - j)) & 1 else "'") for j, v in enumerate(v5))
                                  for k in sorted(f5)), v5, "5 variables: la expresión de las Notas cubre el mapa")
todos5 = minimos(f5, v5)
lineas.append("     mínimos de 5 variables: " + " | ".join(" + ".join(t) for t in todos5))
ok(len(todos5[0]) == 6, "5 variables: el mínimo tiene 6 términos, como el de las Notas")
lit = lambda s: sum(c.isalpha() for c in "".join(s))
ok(lit(notas5) == lit(todos5[0]), f"5 variables: mismo número de literales ({lit(notas5)})")

# ------------------------------------------------------------------ Taller 3 y Práctico 3
seccion("Taller 3 (2026), Parte A")
ok(unos("x+z'", "xyz") == {0, 2, 4, 5, 6, 7}, "Ej. 1: x + z' vale 1 en 0,2,4,5,6,7 (orden x y z; el complemento de z se leyó de la imagen de la letra)")
es_minimo({0, 2, 4, 5, 6, 7}, "xyz", ["x", "z'"], "Ej. 1")
m = set(range(16)) - {6, 7, 14, 15}
es_minimo(m, "xyzw", ["y'", "z'"], "Ej. 2 b) agrupando unos")
ok(minimos_pos(m, "xyzw") == [["(y'+z')"]], "Ej. 2 b) agrupando ceros: (y'+z'), igual que y' + z' por De Morgan")
es_minimo({0, 2, 4, 6, 9, 11, 13, 15, 17, 21, 25, 27, 29, 30, 31}, "xyzwt", ["yt", "x'y't'", "xw't", "xyzw"], "Ej. 3")
seccion("Práctico 3 (2025)")
es_minimo({0, 1, 4, 5, 16, 17, 20, 21}, "abcde", ["b'd'"], "Ej. 14 a)")
for e1, e2, n in [("a+1", "1", "1 a"), ("a 0", "0", "1 b"), ("a+ab", "a", "1 c"), ("a(a+b)", "a", "1 d"),
                  ("a+a'b", "a+b", "1 e"), ("ab'+a'b+a'b'", "a'+b'", "2 a"),
                  ("(a+b'+ab)(ab+bc'+a'c)", "ab+a'b'c", "2 b")]:
    igual(e1, e2, "abc", f"Ej. {n}")
ok(unos("x'y'z+xy'z'+xy'z+xyz'", "xyz") == {1, 4, 5, 6}, "Ej. 3 a): f = x'y'z + xy'z' + xy'z + xyz'")
g = {0, 1, 4, 6, 8, 9, 12, 14}
ok(unos("w'x'y'z'+w'x'y'z+w'xy'z'+w'xyz'+wx'y'z'+wx'y'z+wxy'z'+wxyz'", "wxyz") == g, "Ej. 3 b): ocho productos canónicos")
ok(unos("a'b'c'+a'b'c+ab'c'+ab'c", "abc") == {0, 1, 4, 5}, "Ej. 3 c): Π(2,3,6,7) = Σ(0,1,4,5) = a'b'c' + a'b'c + ab'c' + ab'c")
es_minimo(unos("ab'(a+b')c'+b", "abc"), "abc", ["b", "ac'"], "Ej. 4 a)")
es_minimo(unos("a+b+(a'+b+c)'", "abc"), "abc", ["a", "b"], "Ej. 4 b)")
es_minimo(unos("bc+da+c+dc(ab+dc)", "abcd"), "abcd", ["c", "ad"], "Ej. 4 c)")
pol = "xy'z'+xyzw'+y'z+xyw+xyz'w'"
ok(sorted(unos(pol, "wxyz")) == [1, 4, 5, 6, 7, 9, 12, 13, 14, 15], "Ej. 5: póliza 22 = Σ(1,4,5,6,7,9,12,13,14,15) con orden w x y z")
es_minimo(unos(pol, "wxyz"), "wxyz", ["x", "y'z"], "Ej. 5")
c1 = "(((ab)')((((bc')')d)'))'"      # circuito izquierdo: NAND(a,b), NAND(b,c'), NAND(·,d), NAND final
c2 = "((ab+b'd+cd)')'"                   # circuito derecho: AND(a,b), AND(b',d), AND(c,d), NOR y NOT
igual(c1, "ab+b'd+cd", "abcd", "Ej. 7: circuito izquierdo")
igual(c2, "ab+b'd+cd", "abcd", "Ej. 7: circuito derecho")
igual("ab+d(b'+c)", "ab+b'd+cd", "abcd", "Ej. 7: forma factorizada")
ok(len(minimos({0, 1, 5, 8, 10, 12, 14}, "abcd")) == 2, "Ej. 6: f4 de las Notas tiene dos mínimos (sirve de ejemplo)")
es_minimo([4, 7, 10, 11, 15, 18, 22, 23, 25, 26, 27, 29, 30, 31], "abcde", ["cde", "bc'd", "a'b'cd'e'", "ade'", "abe"], "Ej. 14 b)")
c_unos = set(range(32)) - {0, 2, 5, 7, 8, 10, 13, 24, 26, 29, 31}
es_minimo(c_unos, "abcde", ["c'e", "ce'", "a'bde", "ab'"], "Ej. 14 c) en suma de productos")
lineas.append("     Ej. 14 c) en producto de sumas: " + " | ".join("".join(t) for t in minimos_pos(c_unos, "abcde")))
d = [0, 1, 3, 5, 10, 11, 14, 15, 16, 17, 18, 19, 21, 26, 27, 30, 31]
es_minimo(d, "abcde", ["c'de", "b'd'e", "b'c'd'", "bd", "ac'd"], "Ej. 14 d)")
e = [2, 3, 4, 5, 6, 8, 9, 12, 13, 14, 15, 18, 19, 22, 25, 27, 31]
es_minimo(e, "abcde", ["b'de'", "b'c'd", "bc'd'e", "a'cd'", "a'bd'", "a'bc", "abde"], "Ej. 14 e)")

seccion("Pasos intermedios de las soluciones de Practicar (cada uno igual a la expresión de la que sale)")
L2B = "(a+b'+ab)(ab+bc'+a'c)"
for e, t, n in [
        ("((a+a·b)+b')·(a·b+b·c'+a'·c)", L2B, "Ej. 2 b) reordenar"), ("(a+b')·(a·b+b·c'+a'·c)", L2B, "Ej. 2 b) absorción"),
        ("a·a·b+a·b·c'+a·a'·c+b'·a·b+b'·b·c'+b'·a'·c", L2B, "Ej. 2 b) distributiva"),
        ("a·b+a·b·c'+0+0+0+a'·b'·c", L2B, "Ej. 2 b) complemento"), ("a·b+a·b·c'+a'·b'·c", L2B, "Ej. 2 b) neutro"),
        ("ab(c+c')", "ab", "Ej. 2 b) factor común"), ("c+c'", "1", "complemento"), ("b'·b", "0", "complemento"),
        ("a·b'+a'·(b+b')", "ab'+a'b+a'b'", "Ej. 2 a) distributiva"), ("a·b'+a'·1", "ab'+a'b+a'b'", "Ej. 2 a) complemento"),
        ("a'+a·b'", "a'+b'", "Ej. 2 a) paso final"), ("(a+a')·(a+b)", "a+a'b", "Ej. 1 e) distributiva 5a"),
        ("(a·a)·a'", "a·0", "Ej. 1 b) asociativa"), ("a·(a·a')", "a·0", "Ej. 1 b) complemento"),
        ("x+x'y", "x+y", "propiedad a + a'b"), ("x''", "x", "complemento de complemento"),
        ("a(a+b')", "a", "Ej. 4 a) absorción"), ("ab'c'+b", "ab'(a+b')c'+b", "Ej. 4 a)"),
        ("a+b+ab'c'", "a+b+(a'+b+c)'", "Ej. 4 b) De Morgan"), ("a+ab'c'", "a", "Ej. 4 b) absorción"),
        ("a''+b''", "a+b", "OR con NAND"), ("((bc')'·d)'", "bc'+d'", "Ej. 7 compuerta intermedia"),
        ("(b'+a'c)'", "b·(a'c)'", "Ej. 7 De Morgan"), ("b·(a'c)'", "b(a+c')", "Ej. 7 De Morgan"),
        ("(x+z')", "x+z'", "Taller 3 Ej. 1, agrupando ceros"), ("f g+f'g", "g", "propiedad 3 (cita de la solución del Parcial 2011)")]:
    igual(e, t, "abcdxyzfg", n)

# ------------------------------------------------------------------ salida
salida = "\n".join(lineas) + f"\n\nTotal: {sum(l.startswith('OK') for l in lineas)} OK, {fallas} FALLA\n"
(AQUI / "verif_04_salida.txt").write_text(salida, encoding="utf-8")
print(salida[-2000:])
sys.exit(1 if fallas else 0)
