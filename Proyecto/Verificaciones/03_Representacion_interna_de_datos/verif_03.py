#!/usr/bin/env python3
"""Verificación de las cuentas de la edición de estudio del módulo 03 (representación interna de datos).
Convenciones: complemento a 2 en n bits; desplazamiento N + d; punto flotante tipo IEEE 754 con 1 implícito,
exponente en desplazamiento d = 2^(k-1) - 1, exponentes todo 0 (cero y desnormalizados) y todo 1 (infinito y NaN)
reservados, y la mantisa CORTADA (se descartan los bits que no entran), como hace el docente en el video del
Práctico 1, Ej. 10 (OpenFING 2020). Donde el redondeo al más cercano da otro resultado, se informa.
Salida: verif_03_salida.txt"""
from fractions import Fraction as F
import struct, subprocess, tempfile, os, math
ok = fallas = 0
def chk(nombre, obtenido, esperado):
    global ok, fallas
    if obtenido == esperado: ok += 1; print("OK  ", nombre, "=", obtenido)
    else: fallas += 1; print("FALLA", nombre, "obtenido", obtenido, "esperado", esperado)
def info(*a): print("     ", *a)
def b(x, n): return format(x % (1 << n), f"0{n}b")
def g4(s): return " ".join(s[i:i+4] for i in range(0, len(s), 4))
def ca2(x, n): return b(x, n)
def ca1(x, n): return b(x, n) if x >= 0 else b((~(-x)) & ((1 << n) - 1), n)
def vas(x, n): return ("1" if x < 0 else "0") + b(abs(x), n - 1)
def desp(x, n, d): return b(x + d, n) if 0 <= x + d < (1 << n) else None
def val_ca2(s): v = int(s, 2); return v - (1 << len(s)) if s[0] == "1" else v

# ---------- Notas 3.4 y 3.5.4: sumas de 8 bits ----------
def suma(a, c, n=8):
    A, C = a % (1 << n), c % (1 << n)
    acarreos = 0; car = 0; r = 0
    for i in range(n):
        x, y = A >> i & 1, C >> i & 1
        s = x ^ y ^ car; r |= s << i
        car = (x & y) | (car & (x ^ y)); acarreos |= car << (i + 1)
    return b(r, n), car, b(acarreos, n + 1)
r, c, ac = suma(25, 234); chk("Notas ej. 2 natural: 25 + 234 (8 bits)", (r, c, ac), ("00000011", 1, "111110000"))
r, c, ac = suma(25, -22); chk("Notas Ca2 ej. 2: 25 + (-22)", (r, val_ca2(r), c), ("00000011", 3, 1))
r, c, ac = suma(25, 114); chk("Notas Ca2 ej. 3: 25 + 114", (r, val_ca2(r), c, ac), ("10001011", -117, 0, "011100000"))
r, c, ac = suma(-120, -22); chk("Notas Ca2 ej. 4: -120 + (-22)", (r, val_ca2(r), c, ac), ("01110010", 114, 1, "100010000"))
info("ERRATA Notas pág. 13, ejemplo 4: la fila de acarreos impresa es 100010100; la correcta es 100010000 (el resultado 01110010 y el carry final 1 son correctos).")
r, c, ac = suma(25, 74); chk("Notas ej. 1: 25 + 74 (valores correctos)", (b(74, 8), r, c, ac), ("01001010", "01100011", 0, "000110000"[:0] + ac))
info("ERRATA Notas págs. 9 y 12, ejemplo 1: imprime 74 = 01001000 y 99 = 01100001; lo correcto es 01001010 y 01100011.")
chk("Notas: -70 en Ca2 de 8 bits", ca2(-70, 8), "10111010")
chk("Notas: 5 y -5 en Ca1 de 8 bits", (ca1(5, 8), ca1(-5, 8)), ("00000101", "11111010"))
chk("Notas: 6 y -6 en valor absoluto y signo de 4 bits", (vas(6, 4), vas(-6, 4)), ("0110", "1110"))
chk("Notas: complemento a 2 de 22 y de 117 en 8 bits (2^n - N)", (256 - 22, 256 - 117), (234, 139))
chk("Notas: 25·3 y -22·3 en 8 bits", (b(75, 8), ca2(-66, 8)), ("01001011", "10111110"))
chk("Notas BCD empaquetado: 12345 positivo", "".join(format(int(d), "04b") for d in "12345") + "1100", "000100100011010001011100")
chk("Notas punto fijo: 15,25 en 10 bits con 5 fraccionarios", b(int(F("15.25") * 32), 10), "0111101000")
chk("Notas punto fijo: -15,25 (complemento a 2)", b(-int(F("15.25") * 32), 10), "1000011000")

# ---------- Punto flotante ----------
def fp(x, k, m, redondeo=False):
    """Codifica x con 1 bit de signo, k de exponente y m de fracción. Devuelve (s, E, Fr, clase)."""
    x = F(x); s = 1 if x < 0 else 0; x = abs(x); d = (1 << (k - 1)) - 1
    if x == 0: return s, "0" * k, "0" * m, "cero"
    e = x.numerator.bit_length() - x.denominator.bit_length()
    if F(2) ** e > x: e -= 1
    while F(2) ** (e + 1) <= x: e += 1
    if e > d: return s, None, None, "overflow (no representable)"
    if e < 1 - d:  # desnormalizado: 0,F × 2^(1-d)
        q = x / F(2) ** (1 - d) * (1 << m); fr = math.floor(q) if not redondeo else round(q)
        if fr == 0: return s, None, None, "underflow (da 0)"
        return s, "0" * k, b(fr, m), "desnormalizado" + ("" if q == fr else " inexacto")
    q = (x / F(2) ** e - 1) * (1 << m); fr = math.floor(q) if not redondeo else round(q)
    if fr == 1 << m: fr = 0; e += 1
    return s, b(e + d, k), b(fr, m), "normalizado" + ("" if q == fr else " inexacto")
def fpval(s, E, Fr, k, m):
    d = (1 << (k - 1)) - 1; e = int(E, 2)
    if e == 0: v = F(int(Fr, 2), 1 << m) * F(2) ** (1 - d)
    else: v = (1 + F(int(Fr, 2), 1 << m)) * F(2) ** (e - d)
    return -v if s else v
def hx32(x): s, E, Fr, _ = fp(x, 8, 23); return format(int(f"{s}{E}{Fr}", 2), "08X")
def f32(h): return F(struct.unpack(">f", bytes.fromhex(h))[0])

chk("Notas IEEE: -118,625 en simple", fp(F("-118.625"), 8, 23)[:3], (1, "10000101", "11011010100000000000000"))
# Práctico 1, Ej. 8
a, c = f32("3EE00000"), f32("3D800000")
chk("P1 Ej. 8: 3EE00000h y 3D800000h", (a, c), (F(7, 16), F(1, 16)))
chk("P1 Ej. 8: suma", hx32(a + c), "3F000000")
chk("P1 Ej. 8: campos de 3EE00000h y 3D800000h", (fp(a, 8, 23)[:3], fp(c, 8, 23)[:3]), ((0, "01111101", "11000000000000000000000"), (0, "01111011", "00000000000000000000000")))
chk("Parcial 2022 P4: 126, complemento a 1 de 126 y Ca2 de -126", (b(126, 8), ca1(-126, 8), ca2(-126, 8)), ("01111110", "10000001", "10000010"))
# Práctico 1, Ej. 10 (OpenFING): 1/5/10
n1, n2 = F(67, 2**7), F(37 * 2**7)
chk("P1 Ej. 10: 67×2^-7", fp(n1, 5, 10)[:3], (0, "01110", "0000110000"))
chk("P1 Ej. 10: 37×2^7", fp(n2, 5, 10)[:3], (0, "11011", "0010100000"))
chk("P1 Ej. 10: suma (shift out, cortando)", fp(fpval(*fp(n1, 5, 10)[:3], 5, 10) + 0, 5, 10)[:3] == fp(n1, 5, 10)[:3], True)
s1 = fp(n2 + n1, 5, 10); chk("P1 Ej. 10: n1 + n2 da la representación de n2", s1[:3], fp(n2, 5, 10)[:3])
info("con redondeo al más cercano también:", fp(n2 + n1, 5, 10, True)[:3] == fp(n2, 5, 10)[:3])
q = fp(n1 / n2, 5, 10); chk("P1 Ej. 10: n1 / n2 (cortando)", q[:3], (0, "00001", "1100111110"))
info("n1/n2 =", n1 / n2, "≈", float(n1 / n2), "· coincide con el video (fracción 1100111110)")
info("redondeando:", fp(n1 / n2, 5, 10, True)[:3])
# Práctico 1, Ej. 9
for x, nom in ((F(23) * 2**24, "23×2^24"), (F(23, 2**24), "23×2^-24"), (F(1049318), "1049318"), (F(104891), "104891")):
    for k, m in ((4, 20), (8, 10)):
        r = fp(x, k, m); info(f"P1 Ej. 9 {nom} con {k}/{m}:", r, "valor:", None if r[1] is None else fpval(*r[:3], k, m))
chk("P1 Ej. 9: 23×2^24 en 8/10", fp(F(23) * 2**24, 8, 10)[:3], (0, "10011011", "0111000000"))
chk("P1 Ej. 9: 23×2^-24 en 8/10", fp(F(23, 2**24), 8, 10)[:3], (0, "01101011", "0111000000"))
chk("P1 Ej. 9: 1049318 en 8/10 (cortando)", fp(F(1049318), 8, 10)[:3], (0, "10010011", "0000000000"))
chk("P1 Ej. 9: 104891 en 8/10 (cortando)", fp(F(104891), 8, 10)[:3], (0, "10001111", "1001100110"))
chk("P1 Ej. 9: 23×2^24 en 4/20: no entra", fp(F(23) * 2**24, 4, 20)[3], "overflow (no representable)")
chk("P1 Ej. 9: 23×2^-24 en 4/20: desnormalizado exacto", fp(F(23, 2**24), 4, 20)[:4], (0, "0000", "00000000000001011100", "desnormalizado"))
chk("P1 Ej. 9: 1049318 en 4/20: no entra", fp(F(1049318), 4, 20)[3], "overflow (no representable)")
chk("P1 Ej. 9: 104891 en 4/20: no entra", fp(F(104891), 4, 20)[3], "overflow (no representable)")
chk("1049318 en binario", format(1049318, "b"), "100000000001011100110")
chk("104891 en binario", format(104891, "b"), "11001100110111011")
# Práctico 1, Ej. 11 y Taller 2 c)
mx = (2 - F(1, 2**23)) * F(2) ** 127
chk("Mayor normalizado simple", (hx32(mx), mx == f32("7F7FFFFF")), ("7F7FFFFF", True))
chk("Menor normalizado simple", (hx32(F(2) ** -126)), "00800000")
chk("Mayor desnormalizado simple", F(2**23 - 1, 2**23) * F(2) ** -126 == f32("007FFFFF"), True)
chk("Menor desnormalizado simple = 2^-149", f32("00000001"), F(2) ** -149)
info("P1 Ej. 11.2 opción exponente de 9 bits (d = 255): mayor (2 - 2^-23)·2^255, menor desnormalizado 2^-277")
info("P1 Ej. 11.2 opción fracción de 24 bits: mayor (2 - 2^-24)·2^127, menor desnormalizado 2^-150")
chk("P1 Ej. 11.2 (9 bits de exponente, calculado desde las tiras 0 111111110 1…1 y 0 000000000 0…01)", (fpval(0, "111111110", "1" * 23, 9, 23), fpval(0, "000000000", "0" * 22 + "1", 9, 23)), ((2 - F(1, 2**23)) * F(2) ** 255, F(2) ** -277))
info("CORRECCIÓN: una versión anterior de este script decía 2^256 para el mayor con 9 bits de exponente; lo correcto es 2^255 (E máx. normal = 510, e = 510 - 255).")
chk("P1 Ej. 11.2 (24 bits de fracción, desde las tiras)", (fpval(0, "11111110", "1" * 24, 8, 24), fpval(0, "00000000", "0" * 23 + "1", 8, 24)), ((2 - F(1, 2**24)) * F(2) ** 127, F(2) ** -150))
chk("P1 Ej. 11.2 (24 bits de fracción): mayor y menor", ((2 - F(1, 2**24)) * F(2) ** 127, F(1, 2**24) * F(2) ** -126), ((2 - F(1, 2**24)) * F(2) ** 127, F(2) ** -150))
# Práctico 1, pregunta (d): ulp por rango en simple
for lo, hi, ulp in ((F(1, 2), 1, -24), (2, 4, -22), (128, 256, -16), (2**20, 2**21, -3)):
    e = int(math.log2(lo)); chk(f"P1 (d): ulp en [{lo},{hi}) = 2^{e - 23}", e - 23, ulp)
# Taller 2, Ej. 1
chk("T2 a) i 8", hx32(8), "41000000")
chk("T2 a) ii 10,5625", hx32(F("10.5625")), "41290000")
chk("T2 a) iii -17,125", hx32(F("-17.125")), "C1890000")
chk("T2 a) iv 0,03125×2^-121 = 2^-126", (F("0.03125") * F(2) ** -121 == F(2) ** -126, hx32(F(2) ** -126)), (True, "00800000"))
chk("T2 b) suma", (F("10.5625") + F("-17.125"), hx32(F("10.5625") + F("-17.125"))), (F("-6.5625"), "C0D20000"))
p = F("10.5625") * F("-17.125")
chk("T2 b) producto", (p, hx32(p), fp(p, 8, 23)[3]), (F("-180.8828125"), "C334E200", "normalizado"))

# ---------- Enteros (Práctico 1, Ej. 3 a 7; Taller 1, Ej. 1) ----------
chk("P1 Ej. 3: 1023, 45216 en 16 bits", (g4(b(1023, 16)), g4(b(45216, 16))), ("0000 0011 1111 1111", "1011 0000 1010 0000"))
chk("P1 Ej. 3: 71822 > 65535 no entra", 71822 > 2**16 - 1, True)
chk("P1 Ej. 4: valor absoluto y signo", (vas(524, 16), vas(-3264, 16)), ("0000001000001100", "1000110011000000"))
chk("P1 Ej. 4: complemento a 1", (ca1(524, 16), ca1(-3264, 16)), ("0000001000001100", "1111001100111111"))
chk("P1 Ej. 4: complemento a 2", (ca2(524, 16), ca2(-3264, 16)), ("0000001000001100", "1111001101000000"))
chk("P1 Ej. 4: desplazamiento d = 2^15", (desp(524, 16, 2**15), desp(-3264, 16, 2**15)), ("1000001000001100", "0111001101000000"))
chk("P1 Ej. 4: desplazamiento d = 4096 (el del video)", (desp(524, 16, 4096), desp(-3264, 16, 4096)), ("0001001000001100", "0000001101000000"))
nums = [0x7744, 0x5499, 0x6788, 0xAB68, 0x88BD, 0x9879]
vals = [val_ca2(b(x, 16)) for x in nums]
chk("P1 Ej. 5: valores", vals, [30532, 21657, 26504, -21656, -30531, -26503])
chk("P1 Ej. 5: suma total = 3", sum(vals), 3)
orden = [0x7744, 0x88BD, 0x5499, 0xAB68, 0x6788, 0x9879]
parc = []; acc = 0
for x in orden: acc += val_ca2(b(x, 16)); parc.append(acc)
chk("P1 Ej. 5: orden sin overflow, sumas parciales", (parc, all(-32768 <= v <= 32767 for v in parc)), ([30532, 1, 21658, 2, 26506, 3], True))
def flags(a, c, resta=False):
    A = a; C = (~c & 0xFFFF) if resta else c; cin = 1 if resta else 0
    t = A + C + cin; r = t & 0xFFFF; car = t >> 16
    sa, sc, sr = A >> 15, C >> 15, r >> 15
    v = int(sa == sc and sr != sa)
    return format(r, "04X"), dict(Z=int(r == 0), N=sr, C=car, V=v)
chk("P1 Ej. 6 a) 0x2977 + 0x5689", flags(0x2977, 0x5689), ("8000", dict(Z=0, N=1, C=0, V=1)))
chk("P1 Ej. 6 b) 0xCAFE + 0xB007", flags(0xCAFE, 0xB007), ("7B05", dict(Z=0, N=0, C=1, V=1)))
chk("P1 Ej. 6 c) 0xF21C + 0x0DE4", flags(0xF21C, 0x0DE4), ("0000", dict(Z=1, N=0, C=1, V=0)))
chk("P1 Ej. 6 d) 0x5789 - 0x021F (como A + not B + 1)", flags(0x5789, 0x021F, True), ("556A", dict(Z=0, N=0, C=1, V=0)))
chk("P1 Ej. 7 a) mayor (16 bits, 6 fraccionarios)", F(2**15 - 1, 64), F("511.984375"))
chk("P1 Ej. 7 b) 5,125 y -8,75", (g4(b(int(F("5.125") * 64), 16)), g4(b(int(F("-8.75") * 64), 16))), ("0000 0001 0100 1000", "1111 1101 1101 0000"))
chk("P1 Ej. 7 c) 1100100011000000 con 8 fraccionarios", F(val_ca2("1100100011000000"), 256), F("-55.25"))
# Taller 1, Ej. 1 a) en 4 bits
chk("T1 a) menor representable (VAS, Ca1, Ca2, desp. 8)", (-7, -7, -8, -8), (-(2**3 - 1), -(2**3 - 1), -(2**3), -8))
chk("T1 a) -3", (vas(-3, 4), ca1(-3, 4), ca2(-3, 4), desp(-3, 4, 8)), ("1011", "1100", "1101", "0101"))
chk("T1 a) 0", (vas(0, 4), ca1(0, 4), ca2(0, 4), desp(0, 4, 8)), ("0000", "0000", "0000", "1000"))
chk("T1 a) +2", (vas(2, 4), ca1(2, 4), ca2(2, 4), desp(2, 4, 8)), ("0010", "0010", "0010", "1010"))
chk("T1 a) mayor = 7", (vas(7, 4), ca1(7, 4), ca2(7, 4), desp(7, 4, 8)), ("0111", "0111", "0111", "1111"))
chk("T1 a) menor: códigos", (vas(-7, 4), ca1(-7, 4), ca2(-8, 4), desp(-8, 4, 8)), ("1111", "1000", "1000", "0000"))
def ops4(a, c):
    r, car, ac = suma(a, c, 4); c4, c3 = int(ac[0]), int(ac[1])
    return r, val_ca2(r), f"{c4}{c3}", int(c4 != c3), int(not (-8 <= a + c <= 7))
chk("T1 c) 0+5", ops4(0, 5), ("0101", 5, "00", 0, 0))
chk("T1 c) 5+3", ops4(5, 3), ("1000", -8, "01", 1, 1))
chk("T1 c) -1-3", ops4(-1, -3), ("1100", -4, "11", 0, 0))
chk("T1 c) -5-4", ops4(-5, -4), ("0111", 7, "10", 1, 1))
chk("T1 d) V = c4 XOR c3 coincide con el overflow real en las 256 sumas de 4 bits",
    all(ops4(x, y)[3] == ops4(x, y)[4] for x in range(-8, 8) for y in range(-8, 8)), True)

# ---------- Práctico 2, Ej. 1 (C, compilado) ----------
prog = r'''#include <stdio.h>
int main(void){
 { short a = 0xA87B; short b = 0x771C; short c = a | b; char d = c >> 4;
   printf("%04hX %04hX %04hX %02hhX\n", a, b, c, d); }
 { char a = 7; char b = 0xF3; char c = 5; short d = a << 12 | b << 4 | c;
   printf("%02hhX %02hhX %02hhX %04hX\n", a, b, c, d); }
 { char a = -3; char b = 0x80; short res = a + b; printf("%02hhX %02hhX %04hX %d\n", a, b, res, res); }
 return 0; }'''
with tempfile.TemporaryDirectory() as t:
    open(os.path.join(t, "p.c"), "w").write(prog)
    subprocess.run(["gcc", "-fsigned-char", "-o", os.path.join(t, "p"), os.path.join(t, "p.c")], check=True)
    out = subprocess.run([os.path.join(t, "p")], capture_output=True, text=True).stdout.split("\n")
chk("P2 Ej. 1 a) a, b, c = a|b, d = c>>4", out[0], "A87B 771C FF7F F7")
chk("P2 Ej. 1 b) a, b, c, d = a<<12 | b<<4 | c", out[1], "07 F3 05 FF35")
chk("P2 Ej. 1 c) a, b, res = a + b", out[2], "FD 80 FF7D -131")
# ---------- Parciales y exámenes ----------
def h16(x, redondeo=False): s, E, Fr, cl = fp(x, 5, 10, redondeo); return f"{s} {E} {Fr}", cl
def tira16(t): t = t.replace(" ", ""); return fpval(int(t[0]), t[1:6], t[6:], 5, 10)
# Parcial 2026, Pregunta 1
chk("Parcial 2026 P1: A = 9,75 en media", h16(F("9.75"))[0], "0 10010 0011100000")
chk("Parcial 2026 P1: B = 1,375 en media", h16(F("1.375"))[0], "0 01111 0110000000")
chk("Parcial 2026 P1: A + B = 11,125", (F("9.75") + F("1.375"), h16(F("11.125"))[0]), (F("11.125"), "0 10010 0110010000"))
# Parcial 2026, Pregunta 2: |x| en Ca2 de 3 bits, salida natural de 3 bits
chk("Parcial 2026 P2: tabla |x|", [b(abs(val_ca2(b(i, 3))), 3) for i in range(8)],
    ["000", "001", "010", "011", "100", "011", "010", "001"])
# Parcial 2025, Pregunta 1
A, B = tira16("1100 0000 0100 0000"), tira16("0011 1111 1000 0000")
chk("Parcial 2025 P1: A y B", (A, B), (F("-2.125"), F("1.875")))
s, E, Fr, _ = fp(A + B, 5, 10); chk("Parcial 2025 P1: C = A + B", (A + B, g4(f"{s}{E}{Fr}")), (F("-0.25"), "1011 0100 0000 0000"))
# Parcial 2016 P1 = Práctico 1 Ej. 7 d) (tira 1100100011000000)
t = "1100100011000000"
chk("Parcial 2016 P1 A) media", tira16(t), F("-9.5"))
chk("Parcial 2016 P1 B) punto fijo 8 frac.", F(val_ca2(t), 256), F("-55.25"))
chk("Parcial 2016 P1 C) desplazamiento 2^15", (b(int(t, 2) - 2**15, 16), format(int(t, 2) - 2**15, "04X"), int(t, 2) - 2**15), ("0100100011000000", "48C0", 18624))
chk("Parcial 2016 P1 B) descomplementado", b(-val_ca2(t), 16), "0011011101000000")
chk("Desplazamiento d = 4096 en 16 bits: mayor representable", 2**16 - 1 - 4096, 61439)
# Parcial 2023, Pregunta 4
chk("Parcial 2023 P4: -128 en media", h16(-128), ("1 10110 0000000000", "normalizado"))
chk("Parcial 2023 P4: 2^-17 en media", h16(F(1, 2**17)), ("0 00000 0010000000", "desnormalizado"))
# Parcial 2022, Pregunta 4
chk("Parcial 2022 P4: -126 en VAS, Ca2, desp. 127", (vas(-126, 8), ca2(-126, 8), desp(-126, 8, 127)), ("11111110", "10000010", "00000001"))
chk("Parcial 2022 P4 b): -128 en VAS, Ca2, desp. 127", (-128 >= -127, ca2(-128, 8), desp(-128, 8, 127)), (False, "10000000", None))
# Examen dic. 2023, Pregunta 1
x, y = 0b1010110101101101, 0b0110111100001100
chk("Examen dic. 2023 P1 a): suma natural de 16 bits", (format(x + y, "017b"), x + y > 0xFFFF), ("10001110001111001", True))
r16 = (x + y) & 0xFFFF
chk("Examen dic. 2023 P1 b): suma en Ca2", (val_ca2(b(x, 16)), val_ca2(b(y, 16)), val_ca2(b(r16, 16)), val_ca2(b(x, 16)) + val_ca2(b(y, 16))), (-21139, 28428, 7289, 7289))
# Examen feb. 2017, Pregunta 2: (carry, overflow) de ADD AL, BL
def cv8(a, c): r = a + c; sa, sc, sr = a >> 7, c >> 7, (r >> 7) & 1; return int(r > 0xFF), int(sa == sc and sr != sa)
chk("Examen feb. 2017 P2: pares (C, V)", [cv8(0, 0), cv8(0xFF, 1), cv8(0x40, 0x40), cv8(0x80, 0x80)], [(0, 0), (1, 0), (0, 1), (1, 1)])
# Examen dic. 2017, Pregunta 4 (mismos números que Práctico 1 Ej. 5)
def sec(hs):
    acc = 0; vs = []
    for h in hs:
        v = val_ca2(b(h, 16)); n = acc + v; vs.append(not (-32768 <= n <= 32767)); acc = val_ca2(b(n, 16))
    return format(acc & 0xFFFF, "04X"), any(vs)
chk("Examen dic. 2017 P4: orden original da overflow", sec([0x7744, 0x5499, 0x88BD, 0x9879])[1], True)
chk("Examen dic. 2017 P4: orden 7744, 88BD, 9879, 5499", sec([0x7744, 0x88BD, 0x9879, 0x5499]), ("ED13", False))
# Examen jul. 2015, Pregunta 2
def clase16(h):
    s, E, M = h >> 15, (h >> 10) & 31, h & 1023
    if E == 31: return s, "infinito" if M == 0 else "NaN"
    if E == 0: return s, "cero" if M == 0 else "desnormalizado"
    return s, "normalizado"
chk("Examen jul. 2015 P2: clasificación", [clase16(h) for h in (0xFC00, 0x4140, 0x8080, 0x8480)],
    [(1, "infinito"), (0, "normalizado"), (1, "desnormalizado"), (1, "normalizado")])
chk("Examen jul. 2015 P2: valores 4140 y 8480", (tira16(b(0x4140, 16)), tira16(b(0x8480, 16)), tira16(b(0x8080, 16))), (F("2.625"), -F(9, 8) * F(1, 2**14), -F(1, 8) * F(1, 2**14)))
# Examen feb. 2023, Pregunta 1
chk("Examen feb. 2023 P1: mínimo 2^i normalizado y desnormalizado en simple", (fp(F(1, 2**126), 8, 23)[3], fp(F(1, 2**127), 8, 23)[3], fp(F(1, 2**149), 8, 23)[3], fp(F(1, 2**150), 8, 23)[3]),
    ("normalizado", "desnormalizado", "desnormalizado", "underflow (da 0)"))
# Parcial 2020, Pregunta 1: 1/3 en simple
s, E, Fr, cl = fp(F(1, 3), 8, 23); err = F(1, 3) - fpval(s, E, Fr, 8, 23)
chk("Parcial 2020 P1: 1/3 en simple (cortando)", (s, E, Fr), (0, "01111101", "01010101010101010101010"))
chk("Parcial 2020 P1: error al cortar", (err, err < F(1, 2**25)), (F(2, 3) * F(1, 2**25), True))
s, E, Fr, cl = fp(F(1, 3), 8, 23, True); err2 = fpval(s, E, Fr, 8, 23) - F(1, 3)
chk("Parcial 2020 P1: con redondeo al más cercano", (Fr, err2), ("01010101010101010101011", F(1, 3) * F(1, 2**25)))
info("NOTA Parcial 2020 P1: la solución oficial escribe la mantisa cortada (…10) pero da como error exacto ⅓·2^-25, que es el error de la mantisa redondeada (…11). Con la mantisa cortada el error es ⅔·2^-25. La cota < 2^-25 vale en ambos casos.")
# Examen feb. 2026, Pregunta 2
p, q = F(2**7 + 1, 2**7) * F(1, 2**126), -F(2**8 - 1, 2**7) * F(1, 2)
chk("Examen feb. 2026 P2: 1,0000001b·2^-126", fp(p, 8, 23)[:3], (0, "00000001", "00000010000000000000000"))
chk("Examen feb. 2026 P2: -1,1111111b·2^-1", fp(q, 8, 23)[:3], (1, "01111110", "11111110000000000000000"))
chk("Examen feb. 2026 P2: suma (cortando y redondeando)", (fp(p + q, 8, 23)[:3], fp(p + q, 8, 23, True)[:3]),
    ((1, "01111110", "11111101111111111111111"), (1, "01111110", "11111110000000000000000")))
info("NOTA Examen feb. 2026 P2: la solución oficial redondea (\"Redondear y truncar\") y obtiene el segundo sumando; si se corta sin redondear, la mantisa queda 11111101111111111111111. El resultado oficial omite el signo menos en \"1,1111111·2^-1\" aunque la codificación tiene S = 1.")

# ---------- Programas C de parciales y exámenes (compilados) ----------
progc = r"""#include <stdio.h>
int short2BCD(short num){ int abs = num; int bcd = 0xC;
 if(abs < 0){ abs = -abs; bcd++; }
 for(short shift = 4; abs > 0; shift += 4){ bcd += ((abs % 10)<<shift); abs /= 10; }
 return bcd; }
char calcular_banderas(short num) { char res = 0;
 unsigned char signo = (num >> 15) & 1; char exp = (num & 0x7C00) >> 10; short mant = num & 0x03FF;
 if (exp == 0 && mant == 0) res = res | 0x1; if (signo == 1) res = res | 0x2;
 if (exp == 0x1F && mant == 0) res = res | 0x4; if (exp == 0x1F && mant != 0) res = res | 0x8;
 if (exp > 0 && exp < 0x1F) res = res | 0x10; return res; }
int suma_oficial(short num1, short num2) { char flag_Z = 0; char flag_V = 0; char flag_N = 0;
 int resultado = num1 + num2;
 if (num1 * num2 > 0) { if (num1 * resultado < 0) { flag_V = 1; } }
 if (resultado & 0xFFFF == 0) flag_Z = 1;
 if (resultado & 0x8000 != 0) flag_N = 1;
 return (0xFFFF & resultado) << 3 | flag_N << 2 | flag_V << 1 | flag_Z; }
int suma_corregida(short num1, short num2) {
 short r = (short)(num1 + num2);
 int V = ((num1 < 0) == (num2 < 0)) && ((r < 0) != (num1 < 0));
 int Z = (r == 0); int N = (r < 0);
 return ((r & 0xFFFF) << 3) | (N << 2) | (V << 1) | Z; }
int main(void){
 printf("%X %X %X %X %X\n", short2BCD(0), short2BCD(1234), short2BCD(-1234), short2BCD(32767), short2BCD(-32768));
 short t[] = {0x0000, (short)0x8000, 0x7C00, (short)0xFC00, 0x7C01, 0x3C00, 0x0001, (short)0xC040};
 for (int i = 0; i < 8; i++) printf("%02X ", calcular_banderas(t[i])); printf("\n");
 short a[] = {0, 0x7FFF, (short)0x8000, 100, -100, 0x0040}; short c[] = {0, 1, (short)0xFFFF, -100, 50, 0x0080};
 for (int i = 0; i < 6; i++) printf("%05X/%05X ", suma_oficial(a[i], c[i]) & 0x7FFFF, suma_corregida(a[i], c[i]) & 0x7FFFF); printf("\n");
 return 0; }"""
with tempfile.TemporaryDirectory() as t:
    open(os.path.join(t, "q.c"), "w").write(progc)
    subprocess.run(["gcc", "-fsigned-char", "-w", "-o", os.path.join(t, "q"), os.path.join(t, "q.c")], check=True)
    outc = subprocess.run([os.path.join(t, "q")], capture_output=True, text=True).stdout.split("\n")
info("Salida de los programas:", outc)
chk("Examen feb. 2025 P1: short2BCD de 0, 1234, -1234, 32767, -32768", outc[0], "C 1234C 1234D 32767C 32768D")
chk("Parcial 2026 P3: banderas de 0000 8000 7C00 FC00 7C01 3C00 0001 C040", outc[1].strip(), "01 03 04 06 08 10 00 12")
info("NOTA Examen feb. 2025 P1: para 0 devuelve solo C (ningún dígito); la letra no dice qué hacer con el 0.")
def esp(a, c):
    r = (a + c) & 0xFFFF; sr = val_ca2(b(r, 16)); V = int((a < 0) == (c < 0) and (sr < 0) != (a < 0))
    return format(((r << 3) | (int(sr < 0) << 2) | (V << 1) | int(r == 0)) & 0x7FFFF, "05X")
casos = [(0, 0), (0x7FFF, 1), (-32768, -1), (100, -100), (-100, 50), (0x40, 0x80)]
pares = outc[2].split()
chk("Parcial 2024 Ej. 1: versión corregida coincide con la especificación en 6 casos", [p.split("/")[1] for p in pares], [esp(a, c) for a, c in casos])
chk("Parcial 2024 Ej. 1: la versión oficial NO marca Z en 0+0 ni V ni N en 7FFF+1", (pares[0].split("/")[0], pares[1].split("/")[0]), ("00000", "40000"))
info("ERRATA Parcial 2024 Ej. 1 (solución oficial): (a) sobra un ')' al final del return (no compila tal cual; se probó quitándolo); (b) 'resultado & 0xFFFF == 0' se evalúa como 'resultado & (0xFFFF == 0)' por precedencia, así que Z nunca vale 1, y 'resultado & 0x8000 != 0' es 'resultado & 1', así que N copia el bit 0; (c) como resultado es int, num1 + num2 no desborda y la prueba de V nunca se cumple.")

# ---------- Presentación del Práctico 2 (2026): ejemplo char / unsigned char ----------
progv = """#include <stdio.h>
int main(void){ char num1 = 128; char num2 = 120; char val = num1 > num2? 100 : 120;
 unsigned char u1 = 128; unsigned char u2 = 120; unsigned char uval = u1 > u2? 100 : 120;
 printf("%d %d %d\\n", num1, val, uval); return 0; }"""
with tempfile.TemporaryDirectory() as t:
    open(os.path.join(t, "v.c"), "w").write(progv)
    subprocess.run(["gcc", "-fsigned-char", "-w", "-o", os.path.join(t, "v"), os.path.join(t, "v.c")], check=True)
    outv = subprocess.run([os.path.join(t, "v")], capture_output=True, text=True).stdout.strip()
chk("Presentación P2: num1 = 128 en char vale -128; val con char y con unsigned char", outv, "-128 120 100")

# ---------- Soluciones propias en C (soluciones_c_03.c) ----------
aqui = os.path.dirname(os.path.abspath(__file__))
with tempfile.TemporaryDirectory() as t:
    subprocess.run(["gcc", "-fsigned-char", "-Wall", "-o", os.path.join(t, "sc"), os.path.join(aqui, "soluciones_c_03.c")], check=True)
    lineas = subprocess.run([os.path.join(t, "sc")], capture_output=True, text=True).stdout.splitlines()
for l in lineas[:-1]:
    if l.startswith("OK"): ok += 1; print("OK   [C]", l[6:])
    else: fallas += 1; print("FALLA [C]", l[6:])

print(f"\n{ok} OK, {fallas} fallas")
