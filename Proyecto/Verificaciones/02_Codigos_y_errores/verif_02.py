#!/usr/bin/env python3
"""Verificación de las cuentas de la edición de estudio del módulo 02 (códigos y errores).
Orden de bits de Hamming (7,4): a4 a3 a2 p3 a1 p2 p1 (posición 7 a 1). Salida: verif_02_salida.txt"""
from itertools import combinations, product
ok = fallas = 0
def chk(nombre, obtenido, esperado):
    global ok, fallas
    if obtenido == esperado: ok += 1; print("OK  ", nombre, "=", obtenido)
    else: fallas += 1; print("FALLA", nombre, "obtenido", obtenido, "esperado", esperado)

def codificar(d):  # d = 'a4a3a2a1'
    a4, a3, a2, a1 = map(int, d)
    p1, p2, p3 = a4 ^ a2 ^ a1, a4 ^ a3 ^ a1, a4 ^ a3 ^ a2
    return f"{a4}{a3}{a2}{p3}{a1}{p2}{p1}"
def sindrome(w):
    a4, a3, a2, p3, a1, p2, p1 = map(int, w)
    s0, s1, s2 = p1 ^ a4 ^ a2 ^ a1, p2 ^ a4 ^ a3 ^ a1, p3 ^ a4 ^ a3 ^ a2
    return s2 * 4 + s1 * 2 + s0
def corregir(w):
    s = sindrome(w)
    if s == 0: return w, 0
    l = list(w); i = 7 - s; l[i] = "1" if l[i] == "0" else "0"
    return "".join(l), s
def datos(w): return w[0] + w[1] + w[2] + w[4]
def dist(a, b): return sum(x != y for x, y in zip(a, b))

# Distancia (Notas 2.3)
chk("distancia 01101 / 10110", dist("01101", "10110"), 4)
chk("XOR bit a bit 01101 ^ 10110", "".join(str(int(x) ^ int(y)) for x, y in zip("01101", "10110")), "11011")
# Redundancia (Notas 2.2): 16 objetos, 4 bits vs 6 bits
chk("2^4 y 2^6", (2**4, 2**6), (16, 64))
# Bits de redundancia (Notas 2.4)
tabla = {4: 3, 8: 4, 16: 5, 32: 6, 64: 7, 128: 8}
for k, p in tabla.items():
    mn = next(q for q in range(1, 20) if 2**q >= q + k + 1)
    chk(f"p mínimo para k={k}", mn, p)
chk("16 bits: 2^5 >= 5+16+1", (2**5, 5 + 16 + 1), (32, 22))
chk("k=4: 2^3 >= 3+4+1", (2**3, 3 + 4 + 1), (8, 8))
for k, p in tabla.items(): chk(f"código completo p+k para k={k}", p + k, {4: 7, 8: 12, 16: 21, 32: 38, 64: 71, 128: 136}[k])
for k, p in tabla.items(): print("     p/k =", f"{100*p/k:.2f}".replace(".", ","), f"% para k={k}")
# 2 de 5 (Notas 2.6)
dos_de_5 = ["01100", "11000", "10100", "10010", "10001", "01010", "01001", "00110", "00101", "00011"]
validas = ["".join(t) for t in product("01", repeat=5) if "".join(t).count("1") == 2]
chk("2 de 5: son 10 palabras con dos unos", sorted(validas), sorted(dos_de_5))
chk("2 de 5: distancia mínima", min(dist(a, b) for a, b in combinations(dos_de_5, 2)), 2)
chk("2 de 5: 11100 no es válida (3 unos)", "11100" in dos_de_5, False)
chk("2 de 5: 10010 es válida y está a distancia 2 de 10100", ("10010" in dos_de_5, dist("10100", "10010")), (True, 2))
# Hamming: distancia mínima 3, SECDED 4
H = [codificar("".join(t)) for t in product("01", repeat=4)]
chk("Hamming(7,4): 16 palabras", len(set(H)), 16)
chk("Hamming(7,4): distancia mínima", min(dist(a, b) for a, b in combinations(H, 2)), 3)
HG = [w + str(w.count("1") % 2) for w in H]
chk("Hamming(7,4)+paridad global: distancia mínima", min(dist(a, b) for a, b in combinations(HG, 2)), 4)
chk("Hamming(7,4): corrige todo error de 1 bit", all(corregir("".join("1" if (i == j) != (c == "1") else "0" for j, c in enumerate(w)))[0] == w for w in H for i in range(7)), True)
# Cobertura del síndrome (tabla de las Notas 2.7)
chk("síndrome: el bit i del síndrome cubre las posiciones con ese bit en 1", {s: [p for p in range(1, 8) if p >> s & 1] for s in range(3)}, {0: [1, 3, 5, 7], 1: [2, 3, 6, 7], 2: [4, 5, 6, 7]})
# Ejemplos reales
chk("Práctico 1 (2026) Ej. 1.2: 1001", codificar("1001"), "1001100")
chk("Examen dic. 2014 P2.2: 1001", codificar("1001"), "1001100")
chk("Examen jul. 2025 P2 c): 0110", codificar("0110"), "0110011")
chk("Examen jul. 2025 P2 c): 1010", codificar("1010"), "1010010")
chk("Taller 1 Ej. 3 c): 01101010 en dos paquetes", codificar("0110") + codificar("1010"), "01100111010010")
res = []
for w in ["1001000", "0000000", "1110100", "0001111"]:
    c, s = corregir(w); res.append((s, c, datos(c)))
chk("Práctico 1 (2026) Ej. 2: síndromes", [r[0] for r in res], [3, 0, 7, 4])
chk("Práctico 1 (2026) Ej. 2: palabras corregidas", [r[1] for r in res], ["1001100", "0000000", "0001100", "0001111"][:2] + ["0110100", "0000111"])
chk("Práctico 1 (2026) Ej. 2: dígitos BCD", [int(r[2], 2) for r in res], [9, 0, 7, 1])
c, s = corregir("0000101"); chk("Parcial 2017 P1: 0000101", (s, datos(c), int(datos(c), 2)), (2, "0001", 1))
for hexa, (s_, pq) in {0x12: (7, "1010"), 0x3D: (5, "0101"), 0x52: (0, "1010")}.items():
    w = format(hexa, "07b"); c, s = corregir(w); chk(f"Examen dic. 2021 P2: 0x{hexa:02X} = {w}", (s, datos(c)), (s_, pq))
c, s = corregir("1011110"); chk("Examen jul. 2026 P4 a): 1011110", (s, c, datos(c)), (7, "0011110", "0011"))
chk("Examen jul. 2026 P4 b): detecta e < d = 2 errores", 3 - 1, 2)
# Paridad
chk("paridad par de 1011 (tres unos)", sum(map(int, "1011")) % 2, 1)
chk("paridad simple: distancia 2", min(dist(a + str(a.count("1") % 2), b + str(b.count("1") % 2)) for a, b in combinations(["".join(t) for t in product("01", repeat=4)], 2)), 2)
# Práctico 1 (2026) pregunta teórica a): una paridad no dice qué bit falló
base = "11010101" + "1"
chk("código de ejemplo (datos 11010101 + paridad par)", base, "110101011")
def ok_par(w): return w.count("1") % 2 == 0
alterados = ["".join("1" if (i == j) != (c == "1") else "0" for j, c in enumerate(base)) for i in range(9)]
chk("paridad par: el código de ejemplo es válido", ok_par(base), True)
chk("paridad par: cada una de las 9 alteraciones de un bit se detecta", all(not ok_par(w) for w in alterados), True)
chk("paridad par: las 9 alteraciones dan el mismo aviso (no localizan el bit)", len({w.count("1") % 2 for w in alterados}), 1)
chk("paridad par: dos bits alterados no se detectan", ok_par("".join("1" if (i in (0, 1)) != (c == "1") else "0" for i, c in enumerate(base))), True)
# Checksum (Notas 2.8)
msg = "Hola!!"
bits = [format(ord(c), "08b") for c in msg]
chk("ASCII de Hola!!", bits, ["01001000", "01101111", "01101100", "01100001", "00100001", "00100001"])
s = sum(int(b, 2) for b in bits)
chk("suma sin recortar", format(s, "b"), "111000110")
chk("checksum módulo 2^8", format(s % 256, "08b"), "11000110")
print(f"\n{ok} OK, {fallas} fallas")
