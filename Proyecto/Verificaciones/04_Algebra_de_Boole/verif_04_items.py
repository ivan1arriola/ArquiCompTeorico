#!/usr/bin/env python3
"""Verificación de las soluciones oficiales de los ítems de parciales y exámenes del módulo 04 (plan §8):
cada resultado oficial se compara con la tabla de verdad de la letra y con todos los mínimos exactos.
Salida: verif_04_items_salida.txt"""
import sys
from pathlib import Path
from boole import equivalentes, minimos, minimos_pos, unos

AQUI = Path(__file__).resolve().parent
L, fallas = [], 0


def ok(c, t):
    global fallas
    L.append(("OK   " if c else "FALLA ") + t); fallas += 0 if c else 1


def minimo(m, vs, sol, t, x=()):
    todos = minimos(m, vs, x)
    ok(sorted(sol) in [sorted(s) for s in todos], f"{t}: {' + '.join(sol)} es mínimo · mínimos: " + " | ".join(" + ".join(s) for s in todos))


def sec(t): L.append(f"\n== {t}")


sec("Examen feb. 2026, Pregunta 1 (EX 2026/solExAC202602.pdf)")
f = "(ab'+d)(a'e'+c)+c'e+c'ad+cad'e"
m = unos(f, "abcde")
tabla = {"000": "0111", "001": "0011", "010": "0111", "011": "0011", "100": "0111", "101": "1111", "110": "0111", "111": "0111"}
ok(all("".join(str(int(int(k + format(de, "02b"), 2) in m)) for de in range(4)) == v for k, v in tabla.items()),
   "la tabla oficial (pág. 3) coincide con la letra")
L.append(f"     unos: {sorted(m)}")
minimo(m, "abcde", ["d", "c'e", "ab'c", "ae"], "resultado oficial (pág. 4)")

sec("Examen jul. 2026, Pregunta 1 (EX 2026/solExAC202607.pdf): primos de 5 bits")
primos = [n for n in range(32) if n > 1 and all(n % d for d in range(2, n))]
ok(primos == [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31], "primos representables en 5 bits: 2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31")
minimo(set(primos), "abcde", ["b'de", "ab'c'e", "abce", "a'c'de", "a'cd'e", "a'b'c'd"], "resultado oficial (pág. 5); es el mapa de 5 variables de las Notas")

sec("Examen jul. 2025, Pregunta 3 (EX 2025/solExAC202507.pdf): compuertas con NAND")
N = lambda x, y: f"(({x})({y}))'"
ok(equivalentes(N("a", "a"), "a'", "ab"), "NOT: a#a = a'")
ok(equivalentes(N(N("a", "b"), N("a", "b")), "ab", "ab"), "AND: (a#b)#(a#b) = ab")
ok(equivalentes(N(N("a", "a"), N("b", "b")), "a+b", "ab"), "OR: (a#a)#(b#b) = a+b")
ok(not equivalentes(N(N("a", "a"), N("b", "b")), "ab", "ab"), "errata: el último paso escrito '= a.b' es falso; vale a + b")

sec("Examen feb. 2025, Pregunta 4 (EX 2025/solExAC202502.pdf)")
minimo({0, 1, 2, 7, 8, 9, 10, 13, 14, 15}, "abcd", ["b'd'", "b'c'", "bcd", "abd", "abc"], "resultado oficial (pág. 4)")

sec("Parcial 2024, Pregunta 2 (PA 2024/solPrimerParcialAC2024.pdf)")
m = unos("ab+a'bc'", "abc")
ok(m == {2, 6, 7}, "f = ab + a'bc' vale 1 en 2, 6, 7")
ok(equivalentes("a'bc'+abc'+abc", "ab+a'bc'", "abc"), "a) a'bc' + abc' + abc")
minimo(m, "abc", ["ab", "bc'"], "b) mínimo en suma de productos")
ok(minimos_pos(m, "abc") in ([["(b)", "(a+c')"]], [["(a+c')", "(b)"]]), "c) agrupando ceros: b(a + c') · obtenido: " + str(minimos_pos(m, "abc")))
ok(equivalentes("b(a+c')", "ab+bc'", "abc"), "c) b(a + c') = ab + bc'")

sec("Examen feb. 2024, Pregunta 2 (EX 2024/solExAC202402.pdf)")
ok(equivalentes("((a+b)' (bc))'", "1", "abc"), "((a+b)'·bc)' = 1 para toda entrada")
ok(equivalentes("(a+b)+(bc)'", "a+b+b'+c'", "abc"), "De Morgan: (a+b) + (bc)' = a + b + b' + c'")
S = "((ab)'')'+(ac)')' + ((a+b)' (bc))'"   # figura: NOR(NOT(NAND(a,b)), NAND(a,c)) OR NAND(NOR(a,b), AND(b,c))
ok(equivalentes("((ab)+(ac)')'+((a+b)'(bc))'", "1", "abc"), "S completa (lectura de la figura) = 1")

sec("Examen jul. 2023, Pregunta 4 (EX 2023/solExAC202307.pdf)")
m = {0, 3, 5, 6, 9, 10, 12, 15}
ok(unos("x'y'z'w'+x'y'zw+x'yz'w+x'yzw'+xyz'w'+xyzw+xy'z'w+xy'zw'", "xyzw") == m, "los ocho canónicos son 0,3,5,6,9,10,12,15")
ok(all(bin(a ^ b).count("1") != 1 for a in m for b in m), "ninguno es vecino de otro: no hay grupos de 2")
minimo(m, "xyzw", ["x'y'z'w'", "x'y'zw", "x'yz'w", "x'yzw'", "xyz'w'", "xyzw", "xy'z'w", "xy'zw'"], "el mínimo son los ocho canónicos")
ok(equivalentes("x^y^z^w", "(x^y^z^w)", "xyzw") and unos("(x^y^z^w)'", "xyzw") == m, "es la paridad par de 4 bits (observación propia)")

sec("Examen dic. 2022, Pregunta 4 y Examen dic. 2011, Pregunta 1: NAND lógicamente completo")
ok(equivalentes("(a'b')'", "a+b", "ab"), "OR: NOT(NOT a AND NOT b) = a OR b")

sec("Examen jul. 2020, Pregunta 3 (EX 2020/solExAC202007.pdf)")
m = unos("a'bc'+a'c+abcd+bc'", "abcd")
ok(m == {2, 3, 4, 5, 6, 7, 12, 13, 15}, "unos: 2,3,4,5,6,7,12,13,15 (tabla oficial)")
minimo(m, "abcd", ["bc'", "bd", "a'c"], "resultado oficial (pág. 4)")

sec("Examen jul. 2019, Pregunta 2 b) (EX 2019/solExAC201907.pdf)")
minimo({0, 1, 2, 4, 5, 6, 8, 10, 11, 12, 14, 15}, "abcd", ["a'c'", "ac", "d'"], "resultado oficial (pág. 5)")

sec("Examen jul. 2018, Pregunta 1 (EX 2018/solExAC201807.pdf)")
f = {0, 2, 6, 7, 10, 12, 14}
minimo(f, "xywz", ["wz'", "x'y'z'", "xyz'", "x'yw"], "f (pág. 4)")
ok(set(range(16)) - {1, 3, 4, 5, 8, 9, 11, 13, 15} == f, "g = Π(1,3,4,5,8,9,11,13,15) vale 1 en los mismos puntos que f: g = f")

sec("Examen feb. 2017, Pregunta 1 y Parcial 2011, Pregunta 2: mayoría de 3")
m = {k for k in range(8) if bin(k).count("1") >= 2}
ok(m == {3, 5, 6, 7}, "M = Σ(3,5,6,7)")
minimo(m, "abc", ["ab", "ac", "bc"], "M mínima")

sec("Examen jul. 2017, Pregunta 1 (EX 2017/solExAC201707.pdf)")
ok(equivalentes("ab+ac+bc", "ab+bc+ac", "abc"), "circuito (figura): AND(a,b), AND(a,c), AND(b,c) y OR: g = ab + ac + bc")
ok(equivalentes("bc+ab+ab'c+a'bc", "ab+bc+ac", "abc"), "f = bc + ab + ab'c + a'bc es igual a g = ab + bc + ac")

sec("Examen jul. 2016, Pregunta 3 (EX 2016/solExAC201607.pdf)")
minimo({0, 2, 4, 7}, "abcd", ["a'c'd'", "a'b'd'", "a'bcd"], "resultado oficial (pág. 4)")

sec("Examen jul. 2013, Pregunta 2 (EX 2013/solExAC220130729.pdf)")
ok(unos("((a'+b)^c')^a", "abc") == {1, 3, 5, 6}, "tabla oficial: F = Σ(1,3,5,6)")

sec("Parcial 2015 (PA solParcial2015.pdf): el mínimo no es único")
m = {0, 1, 3, 4, 7}
for s in (["b'c'", "bc", "a'b'"], ["b'c'", "bc", "a'c"]):
    minimo(m, "abc", s, "solución oficial")

salida = "\n".join(L) + f"\n\nTotal: {sum(l.startswith('OK') for l in L)} OK, {fallas} FALLA\n"
(AQUI / "verif_04_items_salida.txt").write_text(salida, encoding="utf-8")
print(salida)
sys.exit(1 if fallas else 0)
