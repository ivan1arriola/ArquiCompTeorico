# Verificación del módulo 01 con aritmética exacta (fractions.Fraction).
# Uso: python -I verif_01_v4.py > verif_01_v4_salida.txt
import sys
from fractions import Fraction as F
sys.stdout.reconfigure(encoding='utf-8')
D = "0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZ"
n_ok = 0


def check(nombre, obtenido, esperado):
    global n_ok
    ok = (obtenido == esperado)
    print(("OK    " if ok else "FALLA "), nombre, "->", obtenido, "" if ok else f"(esperado {esperado})")
    if not ok:
        raise SystemExit("discrepancia: " + nombre)
    n_ok += 1


def info(nombre, valor):
    print("INFO  ", nombre, "->", valor)


def dig(c):
    return D.index(c.upper())


def from_base(s, b):
    """Cadena (con coma o punto opcional y signo) -> Fraction; valida que cada dígito sea < b."""
    s = s.replace(",", ".")
    neg = s.startswith("-")
    s = s.lstrip("-")
    e, _, f = s.partition(".")
    v = F(0)
    for c in e:
        assert dig(c) < b, (s, b)
        v = v * b + dig(c)
    for i, c in enumerate(f, 1):
        assert dig(c) < b, (s, b)
        v += F(dig(c), b ** i)
    return -v if neg else v


def int_to_base(n, b):
    if n == 0:
        return "0"
    s = ""
    while n:
        n, r = divmod(n, b)
        s = D[r] + s
    return s


def frac_digits(x, b, maxn):
    """Multiplicaciones sucesivas. Devuelve (dígitos, período) con período=None si termina,
    (inicio, longitud) si se repite un residuo, 'corte' si se llegó a maxn."""
    vistos, ds, r = {}, [], x
    while r != 0 and r not in vistos and len(ds) < maxn:
        vistos[r] = len(ds)
        r *= b
        d = int(r)
        ds.append(D[d])
        r -= d
    if r == 0:
        return "".join(ds), None
    if r in vistos:
        return "".join(ds), (vistos[r], len(ds) - vistos[r])
    return "".join(ds), "corte"


def to_base(x, b, maxn=40):
    x = F(x)
    neg = x < 0
    x = abs(x)
    e = int(x)
    ds, per = frac_digits(x - e, b, maxn)
    return ("-" if neg else "") + int_to_base(e, b), ds, per


def exacto(x, b):
    """p/q irreducible tiene expansión finita en base b sii todo primo de q divide a b."""
    q = F(x).denominator
    p = 2
    while q > 1:
        if q % p == 0:
            if b % p:
                return False
            while q % p == 0:
                q //= p
        p += 1
    return True


print("== Teoría: potencias de 2 ==")
check("2^0..2^7", [2 ** n for n in range(8)], [1, 2, 4, 8, 16, 32, 64, 128])
check("2^8..2^16", [2 ** n for n in range(8, 17)], [256, 512, 1024, 2048, 4096, 8192, 16384, 32768, 65536])
check("2^14 = 16 * 1024", 16 * 1024, 16384)
check("2^16 = 256 * 256", 256 * 256, 65536)
check("(2^10)^2 = 2^20", (2 ** 10) ** 2, 2 ** 20)

print("== Teoría: ejemplos de las Notas ==")
check("Notas p3: 1101(2", from_base("1101", 2), 13)
check("Notas p3: 1011.11(2 = 47/4", from_base("1011.11", 2), F(47, 4))
check("Notas p3: 47/4 = 11.75", float(F(47, 4)), 11.75)
check("Notas p3: A2F(16", from_base("A2F", 16), 2607)
check("Notas p4: 653 -> base 2", int_to_base(653, 2), "1010001101")
check("Notas p4: restos de 653 entre 2 (de a0 a an)", [(653 // 2 ** i) % 2 for i in range(10)], [1, 0, 1, 0, 0, 0, 1, 1, 0, 1][::-1])
check("Notas p4: cocientes sucesivos de 653 entre 2", [653 // 2 ** i for i in range(1, 10)], [326, 163, 81, 40, 20, 10, 5, 2, 1])
check("Notas p5: 653 -> base 5", int_to_base(653, 5), "10103")
check("Notas p5: cocientes sucesivos de 653 entre 5", [653 // 5 ** i for i in range(5)], [653, 130, 26, 5, 1])
check("Notas p5: restos de 653 entre 5", [(653 // 5 ** i) % 5 for i in range(5)], [3, 0, 1, 0, 1])
v = from_base("0.213", 8)
check("Notas p5-6: 0.213(8 = 139/512", v, F(139, 512))
check("Notas p6: P(x)=3x^3+x^2+2x con x=1/8", 3 * F(1, 8) ** 3 + F(1, 8) ** 2 + 2 * F(1, 8), v)
check("Notas p6: 0.27148... (prefijo)", str(float(v))[:7], "0.27148")
info("0.213(8 decimal exacto", float(v))
check("Notas p6: 0.61 -> 5 primeros bits", to_base(F(61, 100), 2, 5)[1], "10011")
check("Notas p6: productos 2*0.61, 2*0.22, 2*0.44, 2*0.88, 2*0.76",
      [float(F(61, 100) * 2), float(F(22, 100) * 2), float(F(44, 100) * 2), float(F(88, 100) * 2), float(F(76, 100) * 2)],
      [1.22, 0.44, 0.88, 1.76, 1.52])
e, f, per = to_base(F(61, 100), 2, 80)
info("653.61 en base 2: entero, preperíodo, período, (inicio,longitud)", (int_to_base(653, 2), f[:per[0]], f[per[0]:per[0] + per[1]], per))
v = from_base("11001010011.111110011", 2)
info("Notas p6 (errata): 11001010011.111110011(2 a octal", (int_to_base(int(v), 8), to_base(v - int(v), 8)[1]))
check("Notas p6: parte entera en octal", int_to_base(int(v), 8), "3123")
check("Notas p6: parte fraccionaria en octal (sin cero final)", to_base(v - int(v), 8)[1], "763")
check("Notas p6: 3123.7630(8 = 3123.763(8 (el cero final no cambia el valor)", from_base("3123.7630", 8), from_base("3123.763", 8))
check("Notas p6: grupos de 3 bits (entero, relleno a la izquierda)", [format(int(c), "03b") for c in "3123"], ["011", "001", "010", "011"])
check("Notas p6: grupos de 3 bits (fracción)", [format(int(c), "03b") for c in "763"], ["111", "110", "011"])
check("Notas p7: 732(8 -> 111011010(2", "".join(format(int(c), "03b") for c in "732"), "111011010")
check("Notas p7: 732(8 = 111011010(2 (mismo valor)", from_base("732", 8), from_base("111011010", 2))
check("Notas p7: 1101101110000110.10100011(2 a hex", (int_to_base(int(from_base("1101101110000110", 2)), 16), to_base(from_base("0.10100011", 2), 16)[1]), ("DB86", "A3"))
check("Notas p7: DB86.A3h a binario", "".join(format(dig(c), "04b") for c in "DB86") + "." + "".join(format(dig(c), "04b") for c in "A3"), "1101101110000110.10100011")
check("Notas p7: Tabla 1 (0000..1111 -> 0..F)", [int_to_base(i, 16) for i in range(16)], list("0123456789ABCDEF"))

print("== Teoría: clases ==")
check("Clase 02 (2022) p002: 123 = 1*10^2+2*10^1+3*10^0", 1 * 10 ** 2 + 2 * 10 + 3, 123)
check("Clase 02 (2022) p003: 101(2", from_base("101", 2), 5)
check("Clase 02 (2022) p003: 11101(2 (polinomio 2^4..2^0)", from_base("11101", 2), 29)
check("Clase 02 (2022) p004: 29 = 16+8+4+1 -> 11101", (16 + 8 + 4 + 1, int_to_base(29, 2)), (29, "11101"))
check("Clase 02 (2022) p006: 0x1A3 a binario", format(0x1A3, "b"), "110100011")
check("Clase 02 (2022) p006: 0x1A3 por dígito", [format(dig(c), "04b") for c in "1A3"], ["0001", "1010", "0011"])
check("Clase 02 (2022) p006: 1A2E(16", from_base("1A2E", 16), 6702)
check("Clase 02 (2022) p007: 1101 0111 1110 -> D7E", int_to_base(0b110101111110, 16), "D7E")
check("Clase 02 (2014) p003: romano XIV = 10+(5-1)", 10 + (5 - 1), 14)
check("Clase 02 (2014) p003: 14 = 1*10^1+4*10^0", 1 * 10 + 4, 14)
check("Clase 02 (2014) p005: 14 en binario y hex", (int_to_base(14, 2), int_to_base(14, 16)), ("1110", "E"))
check("Clase 02 (2014) p005: 32 bits = 8 dígitos hex", 32 // 4, 8)

print("== Parte II: Práctico 0, Ej. 4 (OpenFING 2020) ==")
for nombre, x in [("11,25", F(1125, 100)), ("16,16", F(1616, 100)), ("0,0001", F(1, 10000)), ("-10,25", F(-1025, 100))]:
    for b in (2, 16):
        info(f"{nombre} base {b}", (to_base(x, b, 40), "exacto" if exacto(x, b) else "NO exacto"))
check("4a) 11,25 base 2", to_base(F(1125, 100), 2)[:2], ("1011", "01"))
check("4a) 11,25 base 16", to_base(F(1125, 100), 16)[:2], ("B", "4"))
check("4a) exacto en base 2 y 16", (exacto(F(1125, 100), 2), exacto(F(1125, 100), 16)), (True, True))
check("4a) 1011,01(2 = 11,25", from_base("1011.01", 2), F(1125, 100))
check("4a) 0,01(2 = 1/4", from_base("0.01", 2), F(1, 4))
check("4a) 11 por divisiones entre 2: restos 1,1,0,1", [11 % 2, 5 % 2, 2 % 2, 1 % 2], [1, 1, 0, 1])
check("4a) 0,25*2 = 0,50 ; 0,50*2 = 1,00", (float(F(25, 100) * 2), float(F(50, 100) * 2)), (0.5, 1.0))
check("4a) 1011.0100 = 1011.01 (relleno con ceros a la derecha)", from_base("1011.0100", 2), from_base("1011.01", 2))
e, f, per = to_base(F(1616, 100), 2)
check("4b) 16,16 base 2: parte entera", e, "10000")
check("4b) 16,16 base 2: 9 primeras cifras", f[:9], "001010001")
check("4b) 16,16 base 2: (inicio, longitud) del período (periódico puro, 0,16 = 4/25)", per, (0, 20))
check("4b) 16,16 base 2: residuos 0,32 0,64 1,28 0,56 1,12 0,24 0,48 0,96 1,92",
      [float(F(16, 100) * 2), float(F(32, 100) * 2), float(F(64, 100) * 2), float(F(28, 100) * 2), float(F(56, 100) * 2), float(F(12, 100) * 2), float(F(24, 100) * 2), float(F(48, 100) * 2), float(F(96, 100) * 2)],
      [0.32, 0.64, 1.28, 0.56, 1.12, 0.24, 0.48, 0.96, 1.92])
e, f, per = to_base(F(1616, 100), 16)
check("4b) 16,16 base 16: parte entera", e, "10")
check("4b) 16,16 base 16: 28F5C con período puro de longitud 5", (f, per), ("28F5C", (0, 5)))
check("4b) 16,16 base 16: productos 0,16*16, 0,56*16, 0,96*16, 0,36*16, 0,76*16",
      [float(F(16, 100) * 16), float(F(56, 100) * 16), float(F(96, 100) * 16), float(F(36, 100) * 16), float(F(76, 100) * 16)],
      [2.56, 8.96, 15.36, 5.76, 12.16])
check("4b) 16,16 NO exacto en base 2 ni 16", (exacto(F(1616, 100), 2), exacto(F(1616, 100), 16)), (False, False))
e, f, per = to_base(F(1, 10000), 2)
check("4c) 0,0001 base 2: 13 ceros, 11, 0", f[:16], "0000000000000110")
check("4c) 0,0001 base 2: primera cifra no nula en la posición 14", f.index("1") + 1, 14)
check("4c) 0,0001 base 2: 0,8192*2 = 1,6384 ; 0,6384*2 = 1,2768", (float(F(8192, 10000) * 2), float(F(6384, 10000) * 2)), (1.6384, 1.2768))
check("4c) 0,0001 NO exacto en base 2", exacto(F(1, 10000), 2), False)
e, f, per = to_base(F(1, 10000), 16)
check("4c) 0,0001 base 16: 5 primeras cifras", f[:5], "00068")
check("4c) 0,0001 base 16: productos 0,0016 0,0256 0,4096 6,5536 8,8576",
      [float(F(1, 10000) * 16), float(F(16, 10000) * 16), float(F(256, 10000) * 16), float(F(4096, 10000) * 16), float(F(5536, 10000) * 16)],
      [0.0016, 0.0256, 0.4096, 6.5536, 8.8576])
check("4c) 0,0001 NO exacto en base 16 (10^-4 = 2^-4 * 5^-4)", exacto(F(1, 10000), 16), False)
check("4d) -10,25 base 2", to_base(F(-1025, 100), 2)[:2], ("-1010", "01"))
check("4d) -10,25 base 16", to_base(F(-1025, 100), 16)[:2], ("-A", "4"))
check("4d) exacto en base 2 y 16", (exacto(F(-1025, 100), 2), exacto(F(-1025, 100), 16)), (True, True))

print("== Práctico 0 Ej. 1 ==")
ej1 = {"a": ("64", 10, 2, "1000000"), "b": ("63", 10, 2, "111111"), "c": ("56", 10, 16, "38"),
       "d": ("722", 10, 16, "2D2"), "e": ("90", 10, 2, "1011010"), "f": ("1011", 2, 16, "B"),
       "g": ("90", 10, 16, "5A"), "h": ("65535", 10, 16, "FFFF"), "i": ("101", 16, 2, "100000001"),
       "j": ("CAFE", 16, 2, "1100101011111110"), "k": ("10000", 2, 16, "10")}
for k, (txt, b0, b1, exp) in ej1.items():
    check(f"Ej.1 {k}) {txt}({b0} a base {b1}", int_to_base(int(from_base(txt, b0)), b1), exp)
check("Ej.1 d) 722 = 45*16+2 ; 45 = 2*16+13", (722 // 16, 722 % 16, 45 // 16, 45 % 16), (45, 2, 2, 13))
check("Ej.1 c) 56 = 3*16+8", (56 // 16, 56 % 16), (3, 8))
check("Ej.1 e) 90 = 64+16+8+2", 64 + 16 + 8 + 2, 90)
check("Ej.1 h) 65535 = 2^16-1", 2 ** 16 - 1, 65535)

print("== Práctico 0 Ej. 2 ==")
for k, (txt, b, exp) in {"a": ("101001", 2, 41), "b": ("29", 16, 41), "c": ("1000000", 2, 64), "d": ("DB", 16, 219), "e": ("111110", 2, 62), "f": ("BEFA", 16, 48890)}.items():
    check(f"Ej.2 {k}) {txt}({b}", from_base(txt, b), exp)
check("Ej.2 f) 11*4096+14*256+15*16+10", 11 * 4096 + 14 * 256 + 15 * 16 + 10, 48890)
check("Ej.2 a) 32+8+1", 32 + 8 + 1, 41)

print("== Práctico 0 Ej. 3 ==")
check("Ej.3 a) 1001,11(2 = 39/4 = 9,75", (from_base("1001,11", 2), float(from_base("1001,11", 2))), (F(39, 4), 9.75))
x = from_base("A7,A7", 16)
check("Ej.3 b) A7,A7(16 = 167 + 167/256", x, F(167) + F(167, 256))
info("  decimal exacto de A7,A7(16", float(x))
x = from_base("A7,B8", 13)
check("Ej.3 c) A7,B8(13 = 137 + 151/169", x, F(137) + F(151, 169))
info("  decimal de A7,B8(13", float(x))

print("== Práctico 0 Ej. 5 ==")
check("Ej.5 a) 100110111011(2 a hex", int_to_base(int(from_base("100110111011", 2)), 16), "9BB")
check("Ej.5 a) grupos 1001 1011 1011", [format(dig(c), "04b") for c in "9BB"], ["1001", "1011", "1011"])
check("Ej.5 b) B2CD(16 a binario", format(int(from_base("B2CD", 16)), "b"), "1011001011001101")
check("Ej.5 c) 38726(9 a base 3", int_to_base(int(from_base("38726", 9)), 3), "1022210220")
check("Ej.5 c) cada dígito base 9 = 2 dígitos base 3", [int_to_base(dig(c), 3).zfill(2) for c in "38726"], ["10", "22", "21", "02", "20"])
check("Ej.5 d) 1101101001011(2 a octal", int_to_base(int(from_base("1101101001011", 2)), 8), "15513")
check("Ej.5 d) grupos de 3 con relleno: 001 101 101 001 011", [format(int(c), "03b") for c in "15513"], ["001", "101", "101", "001", "011"])

print("== Práctico 0 Ej. 6 (bases 2..36 en que los dígitos son válidos) ==")


def bases(f):
    r = []
    for b in range(2, 37):
        try:
            if f(b):
                r.append(b)
        except AssertionError:
            pass
    return r


def v(s, b):
    return from_base(s, b)


res = {
    "a": bases(lambda b: v("1234", b) + v("5432", b) == v("6666", b)),
    "b": bases(lambda b: v("41", b) / v("3", b) == v("13", b)),
    "c": bases(lambda b: v("33", b) / v("3", b) == v("11", b)),
    "d": bases(lambda b: v("23", b) + v("44", b) + v("14", b) + v("32", b) == v("135", b)),
    "e": bases(lambda b: v("737,4", b) / v("2,4", b) == v("335", b)),
    "f": bases(lambda b: v("5", b) ** 2 == v("31", b)),
    "g": bases(lambda b: v("111", b) ** 3 == v("1367631", b)),
    "h": bases(lambda b: v("111", b) ** 4 == v("151807041", b)),
}
for k, r in res.items():
    info(f"Ej.6 {k}) bases 2..36 que lo cumplen", r)
check("Ej.6 a) toda base >= 7", res["a"], list(range(7, 37)))
check("Ej.6 b) solo 8", res["b"], [8])
check("Ej.6 c) toda base >= 4", res["c"], list(range(4, 37)))
check("Ej.6 d) solo 8", res["d"], [8])
check("Ej.6 e) solo 16", res["e"], [16])
check("Ej.6 f) solo 8", res["f"], [8])
check("Ej.6 g) toda base >= 8 (coeficientes de (1+x+x^2)^3: 1,3,6,7,6,3,1, sin acarreos)", res["g"], list(range(8, 37)))
check("Ej.6 g) coeficientes de (1+x+x^2)^3", [sum(1 for i in range(3) for j in range(3) for k in range(3) if i+j+k==n) for n in range(7)], [1, 3, 6, 7, 6, 3, 1])
check("Ej.6 h) coeficientes de (1+x+x^2)^4", [sum(1 for i in range(3) for j in range(3) for k in range(3) for l in range(3) if i+j+k+l==n) for n in range(9)], [1, 4, 10, 16, 19, 16, 10, 4, 1])
check("Ej.6 h) solo 10", res["h"], [10])
check("Ej.6 a) sin acarreos: 4+2, 3+3, 2+4, 1+5", [4 + 2, 3 + 3, 2 + 4, 1 + 5], [6] * 4)
check("Ej.6 b) 4b+1 = 3(b+3) en b=8", (4 * 8 + 1, 3 * (8 + 3)), (33, 33))
check("Ej.6 b) 4b+1 = 3b+9 -> b = 8", [b for b in range(5, 40) if 4 * b + 1 == 3 * b + 9], [8])
check("Ej.6 d) 10b+13 = b^2+3b+5 -> b = 8", [b for b in range(6, 40) if 10 * b + 13 == b * b + 3 * b + 5], [8])
check("Ej.6 f) 25 = 3b+1 -> b = 8", [b for b in range(6, 40) if 25 == 3 * b + 1], [8])
check("Ej.6 e) en base 16: 737,4 = 7389/4 ; 2,4 = 9/4 ; 335 = 821", (v("737,4", 16), v("2,4", 16), v("335", 16)), (F(7389, 4), F(9, 4), F(821)))
check("Ej.6 e) 737,4(16 / 2,4(16 = 335(16", v("737,4", 16) / v("2,4", 16), v("335", 16))
info("Ej.6 e) 737,4(8 / 2,4(8", v("737,4", 8) / v("2,4", 8))
info("Ej.6 e) 335(8", v("335", 8))
check("Ej.6 g) 111^3 en decimal", 111 ** 3, 1367631)
check("Ej.6 h) 111^4 en decimal", 111 ** 4, 151807041)

print("== Práctico 0 Ej. 7 (base 3) ==")
a1, c1 = v("12", 3), v("200,2", 3)
a2, c2, d2 = v("2", 3), v("20", 3), v("10", 3)
info("12(3, 2(3, 200,2(3, 20(3, 10(3 en decimal", (a1, a2, c1, c2, d2))
x = F(4)
y = (a2 * x - c2) / d2
check("Ej.7 x = 4 cumple 12*x = 2*y + 200,2", a1 * x, 2 * y + c1)
check("Ej.7 y = 2/3 cumple 2*x - 20 = 10*y", a2 * x - c2, d2 * y)
check("Ej.7 y vale 2/3", y, F(2, 3))
check("Ej.7 x en base 3", to_base(x, 3)[:2], ("11", ""))
check("Ej.7 y en base 3", to_base(y, 3)[:2], ("0", "2"))
check("Ej.7 determinante del sistema (5x - 2y = 56/3 ; 2x - 3y = 6) != 0", 5 * (-3) - (-2) * 2, -11)
check("Ej.7 en base 3: 12*11 = 202", v("12", 3) * v("11", 3), v("202", 3))
check("Ej.7 en base 3: 2*0,2 = 1,1", 2 * v("0.2", 3), v("1.1", 3))
check("Ej.7 en base 3: 200,2 + 1,1 = 202", v("200.2", 3) + v("1.1", 3), v("202", 3))
check("Ej.7 en base 3: 2*11 = 22", 2 * v("11", 3), v("22", 3))
check("Ej.7 en base 3: 22 - 20 = 2", v("22", 3) - v("20", 3), 2)
check("Ej.7 en base 3: 10*0,2 = 2", v("10", 3) * v("0.2", 3), 2)
check("Ej.7 sustitución: 11x = 44 -> x = 4", [xx for xx in range(0, 20) if 15 * xx == 4 * xx - 12 + 56], [4])

print("== Ej. 8 = Examen julio 2022, P4 ==")
b64 = "ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789+/"
check("alfabeto de 64 símbolos", len(b64), 64)
check("tabla de la letra: 24=Y 25=Z 26=a 27=b 28=c 50=y 51=z 52=0 53=1 54=2 60=8 61=9 62=+ 63=/",
      [b64[i] for i in (24, 25, 26, 27, 28, 50, 51, 52, 53, 54, 60, 61, 62, 63)],
      ["Y", "Z", "a", "b", "c", "y", "z", "0", "1", "2", "8", "9", "+", "/"])
vals = [b64.index(c) for c in "z8B+Z"]
check("P4 a) valores de z, 8, B, +, Z", vals, [51, 60, 1, 62, 25])
check("P4 a) 6 bits por dígito", " ".join(format(i, "06b") for i in vals), "110011 111100 000001 111110 011001")
n = 0x5ACFD
check("P4 b) 0x5ACFD en binario (20 bits)", format(n, "020b"), "01011010110011111101")
check("P4 b) regrupado de a 6 desde la derecha", [format(n, "b")[max(0, len(format(n, "b")) - 6 * (i + 1)):len(format(n, "b")) - 6 * i] for i in range(3, -1, -1)], ["1", "011010", "110011", "111101"])
check("P4 b) dígitos de base 64 (valores)", [(n >> (6 * i)) & 63 for i in range(3, -1, -1)], [1, 26, 51, 61])
check("P4 b) en base 64", "".join(b64[(n >> (6 * i)) & 63] for i in range(3, -1, -1)), "Baz9")

print("== Examen julio 2024, P3 ==")
check("P3 b) 152(6 = 1*6^2 + 5*6^1 + 2*6^0 = 36 + 30 + 2", (1 * 6 ** 2, 5 * 6, 2, from_base("152", 6)), (36, 30, 2, 68))
check("P3 b) Horner en base 10: ((1*6)+5)*6+2", (1 * 6 + 5) * 6 + 2, 68)
check("P3 b) ida y vuelta: 68 en base 6", int_to_base(68, 6), "152")

print("== Taller 0 ==")
sumas = [[int_to_base(i + j, 5) for j in range(5)] for i in range(5)]
prods = [[int_to_base(i * j, 5) for j in range(5)] for i in range(5)]
check("Aritmética 1) tabla de suma base 5", sumas, [["0", "1", "2", "3", "4"], ["1", "2", "3", "4", "10"], ["2", "3", "4", "10", "11"], ["3", "4", "10", "11", "12"], ["4", "10", "11", "12", "13"]])
check("Aritmética 1) tabla de producto base 5", prods, [["0", "0", "0", "0", "0"], ["0", "1", "2", "3", "4"], ["0", "2", "4", "11", "13"], ["0", "3", "11", "14", "22"], ["0", "4", "13", "22", "31"]])
check("Aritmética 2a) 143(5 + 124(5 (48 + 39 = 87)", (v("143", 5), v("124", 5), int_to_base(int(v("143", 5) + v("124", 5)), 5)), (48, 39, "322"))
check("Aritmética 2b) 343(5 x 124(5 (98 x 39 = 3822)", (v("343", 5), int_to_base(int(v("343", 5) * v("124", 5)), 5)), (98, int_to_base(3822, 5)))
info("  343(5 x 124(5 en base 5", int_to_base(int(v("343", 5) * v("124", 5)), 5))
check("Aritmética 2b) productos parciales 343x4, 343x2, 343x1", [int_to_base(98 * 4, 5), int_to_base(98 * 2, 5), int_to_base(98 * 1, 5)], [int_to_base(392, 5), int_to_base(196, 5), "343"])
info("  productos parciales en base 5 (343x4, 343x2, 343x1)", [int_to_base(98 * 4, 5), int_to_base(98 * 2, 5), int_to_base(98, 5)])
check("Aritmética 2b) suma de parciales desplazados = producto", 98 * 4 + 98 * 2 * 5 + 98 * 25, 98 * 39)
q = v("243", 5) / v("124", 5)
check("Aritmética 2c) 243(5 / 124(5 = 73/39", q, F(73, 39))
e, f, per = to_base(q, 5, 6)
info("  cociente en base 5 (primeras 6 cifras fraccionarias)", (e, f))
check("Aritmética 2c) cociente con una cifra decimal (truncado) y la cifra siguiente", (e, f[0], f[1]), ("1", "4", "1"))
check("Aritmética 2c) 243(5 = 1*124(5 + 34(10 ; 34 = 114(5", (73 // 39, 73 % 39, int_to_base(34, 5)), (1, 34, "114"))
print("-- cambio de base 1")
check("1a) 101011(2", from_base("101011", 2), 43)
check("1b) 0,001(2 = 1/8", (from_base("0.001", 2), float(F(1, 8))), (F(1, 8), 0.125))
check("1c) 101011,001(2 = 345/8", (from_base("101011.001", 2), float(F(345, 8))), (F(345, 8), 43.125))
check("1a) divisiones en binario entre 1010(2: 101011 / 1010 = 100 resto 11", (int_to_base(43 // 10, 2), int_to_base(43 % 10, 2)), ("100", "11"))
check("1a) 100 / 1010 = 0 resto 100", (int_to_base(4 // 10, 2), int_to_base(4 % 10, 2)), ("0", "100"))
check("1a) restos 11(2 = 3 y 100(2 = 4 -> 43", (from_base("11", 2), from_base("100", 2), 4 * 10 + 3), (3, 4, 43))
check("1b) multiplicaciones por 1010(2: 0,001*1010 = 1,01", from_base("0.001", 2) * from_base("1010", 2), from_base("1.01", 2))
check("1b) 0,01*1010 = 10,1", from_base("0.01", 2) * from_base("1010", 2), from_base("10.1", 2))
check("1b) 0,1*1010 = 101", from_base("0.1", 2) * from_base("1010", 2), from_base("101", 2))
check("1b) dígitos decimales obtenidos 1, 2, 5", (int(from_base("1.01", 2)), int(from_base("10.1", 2)), int(from_base("101", 2))), (1, 2, 5))
print("-- cambio de base 2: 0,63")
e, f, per = to_base(F(63, 100), 2, 80)
info("0,63 base 2: preperíodo, período, (inicio, longitud)", (f[:per[0]], f[per[0]:per[0] + per[1]], per))
check("2a) primeras 12 cifras", f[:12], "101000010100")
check("2a) preperíodo 2 y período 20", per, (2, 20))
check("2b) 0,63 NO exacto en base 2", exacto(F(63, 100), 2), False)
check("2b) 63/100 irreducible, 100 = 2^2 * 5^2", (F(63, 100).denominator, 2 ** 2 * 5 ** 2), (100, 100))
check("2c) período de 2 módulo 25 = 20", min(k for k in range(1, 100) if pow(2, k, 25) == 1), 20)
for k in (4, 8, 12):
    t = F(int(F(63, 100) * 2 ** k), 2 ** k)
    err = F(63, 100) - t
    check(f"2e) truncando a k={k} bits: 0 <= error < 2^-{k}", 0 <= err < F(1, 2 ** k), True)
    info(f"   k={k}", {"truncado": str(t), "bits": int_to_base(int(F(63, 100) * 2 ** k), 2).zfill(k), "error real": str(err), "error decimal": float(err), "cota 2^-k": float(F(1, 2 ** k))})
check("2e) cota: 2^-(k+1)+2^-(k+2)+... = 2^-k (k=8, 400 términos)", float(sum(F(1, 2 ** i) for i in range(9, 400))) - 2 ** -8 < 1e-100, True)
print("-- cambio de base 3")
check("3a) 1/3 = 0,1(3 y es exacto en base 3 pero no en base 10", (to_base(F(1, 3), 3)[:2], exacto(F(1, 3), 3), exacto(F(1, 3), 10)), (("0", "1"), True, False))
check("3a) 0,1(3 = 1/3", from_base("0.1", 3), F(1, 3))
check("3b) 1/3 en base 10 es periódico puro de período 1", to_base(F(1, 3), 10)[2], (0, 1))
check("3a) 0,333...(10 * 3 = 0,999... = 1: sumas parciales tienden a 1/3", float(F(1, 3) - sum(F(3, 10 ** i) for i in range(1, 30))) < 1e-29, True)
print("-- cambio de base 4")
check("4b) 1233210(4 a base 16", int_to_base(int(v("1233210", 4)), 16), "1BE4")
check("4b) pares de dígitos base 4: 01 23 32 10 -> 1 B E 4", [int_to_base(int(v(p, 4)), 16) for p in ("01", "23", "32", "10")], ["1", "B", "E", "4"])
check("4c) 8765432(9 a base 3", int_to_base(int(v("8765432", 9)), 3), "22212012111002")
check("4c) cada dígito base 9 = 2 dígitos base 3", [int_to_base(dig(c), 3).zfill(2) for c in "8765432"], ["22", "21", "20", "12", "11", "10", "02"])
check("4b) 16 = 4^2 y 9 = 3^2", (4 ** 2, 3 ** 2), (16, 9))

print("== Libros ==")
for t, exp in {"101110": 46, "1110101": 117, "110110100": 436}.items():
    check(f"Mano 3-1 {t}(2", from_base(t, 2), exp)
check("Mano 3-2 (12121)3", from_base("12121", 3), 151)
check("Mano 3-2 (4310)5", from_base("4310", 5), 580)
check("Mano 3-2 (50)7", from_base("50", 7), 35)
check("Mano 3-2 (198)12", from_base("198", 12), 260)
check("Mano 3-3 1231", int_to_base(1231, 2), "10011001111")
check("Mano 3-3 673", int_to_base(673, 2), "1010100001")
check("Mano 3-3 1998", int_to_base(1998, 2), "11111001110")
check("Mano 3-4 a) 7562 a octal", int_to_base(7562, 8), "16612")
check("Mano 3-4 b) 1938 a hexadecimal", int_to_base(1938, 16), "792")
check("Mano 3-4 c) 175 a binario", int_to_base(175, 2), "10101111")
check("Mano 3-5 F3A7C2 a binario", format(0xF3A7C2, "b"), "111100111010011111000010")
check("Mano 3-5 F3A7C2 a octal", int_to_base(0xF3A7C2, 8), "74723702")
check("Mano 3-5 por dígito hex", [format(dig(c), "04b") for c in "F3A7C2"], ["1111", "0011", "1010", "0111", "1100", "0010"])
r = [b for b in range(6, 60) if 5 * 5 - b * 5 + (3 * b + 1) == 0 and 8 * 8 - b * 8 + (3 * b + 1) == 0]
check("Mano 3-6 base r (x^2 - 10x + 31 = 0 con 10 = r y 31 = 3r+1; raíces 5 y 8)", r, [13])
check("Mano 3-6 suma de raíces = r y producto = 3r+1", (5 + 8, 5 * 8, 3 * 13 + 1), (13, 40, 40))
for t, exp in {"001100": 12, "000011": 3, "011100": 28, "111100": 60, "101010": 42}.items():
    check(f"Stallings 19.1 {t}", from_base(t, 2), exp)
check("Stallings 19.4 a) 34.75", to_base(F(3475, 100), 2)[:2], ("100010", "11"))
check("Stallings 19.4 b) 25.25", to_base(F(2525, 100), 2)[:2], ("11001", "01"))
check("Stallings 19.4 c) 27.1875", to_base(F(271875, 10000), 2)[:2], ("11011", "0011"))
check("Stallings 19.4 las tres son exactas", [exacto(F(3475, 100), 2), exacto(F(2525, 100), 2), exacto(F(271875, 10000), 2)], [True] * 3)
ok = all((F(m, 2 ** k) * 10 ** k).denominator == 1 and F(m, 2 ** k) * 10 ** k == m * 5 ** k for k in range(1, 12) for m in range(1, 40))
check("Stallings 19.12 m/2^k = m*5^k/10^k (entero sobre 10^k) para 1<=k<=11, 1<=m<=39", ok, True)
check("Stallings 19.12 ejemplo 2^-3 = 125/10^3", F(1, 8) * 10 ** 3, 125)
check("Stallings 19.15 base 3 -> 9: 22(3 = 8(9", int_to_base(int(from_base("22", 3)), 9), "8")
check("Stallings 19.15 base 2 -> 4 y 8: 11010(2 = 122(4 = 32(8", (int_to_base(26, 2), int_to_base(26, 4), int_to_base(26, 8)), ("11010", "122", "32"))
check("Stallings 19.15 base 2 -> 4: grupos 01 10 10 -> 1 2 2", [int_to_base(int(from_base(g, 2)), 4) for g in ("01", "10", "10")], ["1", "2", "2"])
check("Stallings 19.15 base 2 -> 8: grupos 011 010 -> 3 2", [int_to_base(int(from_base(g, 2)), 8) for g in ("011", "010")], ["3", "2"])
check("Stallings Tabla 19.1 (fe de erratas): 255 = 1111 1111 ; 31 = 0001 1111", (format(255, "08b"), format(31, "08b")), ("11111111", "00011111"))
check("Stallings 19.3: 472.256 = 4*10^2+7*10+2+2*10^-1+5*10^-2+6*10^-3", 4 * 100 + 7 * 10 + 2 + F(2, 10) + F(5, 100) + F(6, 1000), F(472256, 1000))
check("Stallings 19.2: 1001.101(2 = 9.625", from_base("1001.101", 2), F(77, 8))
check("Stallings fig. 19.2 (a): 0.81 -> 0.110011 (6 bits, aproximado)", to_base(F(81, 100), 2, 6)[1], "110011")
check("Stallings fig. 19.2 (b): 0.25 = 0.01(2", to_base(F(25, 100), 2)[1], "01")
check("Stallings 19.4: 110111100001 = DE1", int_to_base(0b110111100001, 16), "DE1")
check("Stallings 19.4: 2C(16 = 44", from_base("2C", 16), 44)
check("Bryant 2.1.1: 0x173A4C a binario", format(0x173A4C, "024b"), "000101110011101001001100")
check("Bryant 2.1.1: 1111001010110110110011 a hex", int_to_base(0b1111001010110110110011, 16), "3CADB3")
check("Bryant 2.1.1: 314156 = 0x4CB2C", hex(314156), "0x4cb2c")
check("Bryant 2.1.1: 0x7AF = 1967", from_base("7AF", 16), 1967)
check("Bryant 2.1 A) 0x25B9D2 a binario", format(0x25B9D2, "024b"), "001001011011100111010010")
check("Bryant 2.1 A) por dígito (solución del libro)", [format(dig(c), "04b") for c in "25B9D2"], ["0010", "0101", "1011", "1001", "1101", "0010"])
check("Bryant 2.1 B) letra: 1010111001001001 a hex", int_to_base(0b1010111001001001, 16), "AE49")
check("Bryant 2.1 B) lo que resuelve el libro: 1100 1001 0111 1011 a hex", int_to_base(0b1100100101111011, 16), "C97B")
check("Bryant 2.1 B) la letra y la solución del libro no son el mismo número", 0b1010111001001001 == 0b1100100101111011, False)
check("Bryant 2.1 C) 0xA8B3D a binario", format(0xA8B3D, "020b"), "10101000101100111101")
check("Bryant 2.1 D) 1100100010110110010110 a hex", int_to_base(0b1100100010110110010110, 16), "322D96")
check("Bryant 2.1 D) mismo número que 11 0010 0010 1101 1001 0110", "11" + "0010" + "0010" + "1101" + "1001" + "0110", "1100100010110110010110")
check("Bryant 2.4 A) 0x605c + 0x5", hex(0x605c + 0x5), "0x6061")
check("Bryant 2.4 B) 0x605c - 0x20", hex(0x605c - 0x20), "0x603c")
check("Bryant 2.4 C) 0x605c + 32 (32 = 0x20)", (hex(0x605c + 32), 32 == 0x20), ("0x607c", True))
check("Bryant 2.4 D) 0x60fa - 0x605c", hex(0x60fa - 0x605c), "0x9e")
check("Bryant 2.4 D) préstamo: 16+10-12 = 14 (E) ; E - 5 = 9", (16 + 10 - 12, 14 - 5), (14, 9))

print("== Lab 1 (obligatorio.asm) ==")
check("VACIO = 0x8000 = 32768 sin signo", 0x8000, 32768)
check("0x8000 en 16 bits", format(0x8000, "016b"), "1000000000000000")
check("AREA_MEMORIA = 4096 = 0x1000 = 2^12", (hex(4096), 4096 == 2 ** 12), ("0x1000", True))
check("4096 bytes = 2048 palabras de 16 bits", 4096 // 2, 2048)
check("7000h * 10h = 70000h", hex(0x7000 * 0x10), "0x70000")
check("7000h en 16 bits", format(0x7000, "016b"), "0111000000000000")
check("70000h = 458752 = 448 KiB", (0x70000, 0x70000 // 1024), (458752, 448))

print("== Agregados (redacción final) ==")
# Preg. teórica (c) del Práctico 0: expansión finita en base 2 <=> finita en base 8
_ok = True
for q in range(1, 400):
    for pn in range(0, q):
        fr = F(pn, q)
        if exacto(fr, 2) != exacto(fr, 8):
            _ok = False
check("Preg. (c): para toda fracción p/q (q<400) finita en base 2 <=> finita en base 8", _ok, True)
check("Preg. (c): 0,16 = 4/25 no es finita ni en base 2 ni en base 8", (exacto(F(4, 25), 2), exacto(F(4, 25), 8)), (False, False))
info("0,16 en base 8 (dígitos, período)", to_base(F(4, 25), 8, 60)[1:])
for b in (8, 10, 16):
    check(f"Ej.6 g) base {b}: (111)^3 = 1367631", from_base("111", b) ** 3 == from_base("1367631", b), True)
check("Ej.6 h) base 8 inválida: el dígito 8 no existe en base 8 (dígito máximo de 151807041)", max(dig(c) for c in "151807041"), 8)
check("Ej.6 h) base 16: (111)^4 != 151807041", from_base("111", 16) ** 4 == from_base("151807041", 16), False)
check("Ej.6 h) base 10", from_base("111", 10) ** 4 == from_base("151807041", 10), True)
for b in (8, 10, 16):
    check(f"Ej.6 a) base {b}", from_base("1234", b) + from_base("5432", b) == from_base("6666", b), True)
    check(f"Ej.6 c) base {b}", from_base("33", b) / 3 == from_base("11", b), True)
check("Ej.6 b) base 8: 41/3 = 13", from_base("41", 8) / 3 == from_base("13", 8), True)
check("Ej.6 b) base 10 y 16 no", [from_base("41", b) / 3 == from_base("13", b) for b in (10, 16)], [False, False])
check("Ej.6 d) solo base 8 de (8,10,16)", [from_base("23", b) + from_base("44", b) + from_base("14", b) + from_base("32", b) == from_base("135", b) for b in (8, 10, 16)], [True, False, False])
check("Ej.6 f) base 8: 5 = raíz de 31", from_base("31", 8) == 25, True)
check("Ej.6 f) base 10 y 16 no", [from_base("31", b) == 25 for b in (10, 16)], [False, False])
check("tabla 2^n usada en el módulo", [2 ** n for n in (9, 11, 12, 13)], [512, 2048, 4096, 8192])

print("== Agregados 2 (redacción final) ==")
check("Mano 3-1 texto: (101101)2 = 45", from_base("101101", 2), 45)
check("Mano 3-1 texto: (736.4)8 = 478.5", from_base("736.4", 8), F(957, 2))
check("Mano 3-1 texto: (F3)16 = 243", from_base("F3", 16), 243)
check("Stallings fig. 19.1: 11 -> 1011 ; 21 -> 10101", (int_to_base(11, 2), int_to_base(21, 2)), ("1011", "10101"))
check("PRES25 p4-7: 0..10 en base 8", [int_to_base(n, 8) for n in range(11)], ['0','1','2','3','4','5','6','7','10','11','12'])
check("PRES25 p4-7: 0..10 en base 3", [int_to_base(n, 3) for n in range(11)], ['0','1','2','10','11','12','20','21','22','100','101'])
check("PRES25 p4-7: 0..10 en base 2", [int_to_base(n, 2) for n in range(11)], ['0','1','10','11','100','101','110','111','1000','1001','1010'])
check("Notas p3: 1.2^3 + 0.2^2 + 1.2^1 + 1.2^0 + 1.2^-1 + 1.2^-2 = 11.75", 8 + 0 + 2 + 1 + F(1, 2) + F(1, 4), F(47, 4))
check("Notas p4: A2F = 10*256 + 2*16 + 15", 10 * 256 + 2 * 16 + 15, 2607)
check("Notas p5: 653 = 1*625+0*125+1*25+0*5+3", 625 + 25 + 3, 653)
check("Notas p7: 732(8 = 7*64+3*8+2", 7 * 64 + 3 * 8 + 2, 474)
print("0,0001: preperíodo y período en bases 2 y 16 (cálculo con residuos exactos)")
for b in (2, 16):
    ds, per = frac_digits(F(1, 10000), b, 5000)
    info(f"0,0001 base {b}: (inicio, longitud) del período", per)
check("0,0001 base 2: preperíodo 4, período 500", frac_digits(F(1, 10000), 2, 5000)[1], (4, 500))
check("0,0001 base 16: preperíodo 1, período 125", frac_digits(F(1, 10000), 16, 5000)[1], (1, 125))
check("Ej.4 b) 16,16 base 2: período 20 desde la primera cifra", frac_digits(F(4, 25), 2, 100)[1], (0, 20))
check("Taller 2: 0,63 = 63/100: preperíodo 2, período 20 en base 2", frac_digits(F(63, 100), 2, 100)[1], (2, 20))

print("== Agregados 3 (redacción final) ==")
# Ej.6 e): (7b^3+3b^2+7b+4) = (2b+4)(3b^2+3b+5)  <=>  b^3 - 15b^2 - 15b - 16 = 0 = (b-16)(b^2+b+1)
for b in range(2, 60):
    lhs = (7*b**3 + 3*b**2 + 7*b + 4) - (2*b + 4) * (3*b**2 + 3*b + 5)
    assert lhs == (b**3 - 15*b**2 - 15*b - 16)
    assert (b**3 - 15*b**2 - 15*b - 16) == (b - 16) * (b**2 + b + 1)
check("Ej.6 e) 7b^3+3b^2+7b+4 = (2b+4)(3b^2+3b+5) equivale a (b-16)(b^2+b+1)=0 (b=2..59)", True, True)
check("Ej.6 e) b=16 es raíz", 16**3 - 15*16**2 - 15*16 - 16, 0)
# Ej.6 h): diferencia de polinomios = b^2 (-b^5+9b^4+8b^3+19b^2+9b+10), raíz 10
for b in range(2, 60):
    L = b**8 + 4*b**7 + 10*b**6 + 16*b**5 + 19*b**4 + 16*b**3 + 10*b**2 + 4*b + 1
    R = b**8 + 5*b**7 + 1*b**6 + 8*b**5 + 0*b**4 + 7*b**3 + 0*b**2 + 4*b + 1
    assert L - R == b**2 * (-b**5 + 9*b**4 + 8*b**3 + 19*b**2 + 9*b + 10)
    assert (L == R) == (b == 10) or b < 9, b
check("Ej.6 h) (111)^4 = 151807041 solo en b = 10 entre b=9..59 (b<9 inválida por el dígito 8)", True, True)
check("Ej.6 d) 10b+13 = b^2+3b+5  <=>  (b-8)(b+1) = 0", [(b**2 + 3*b + 5 == 10*b + 13) for b in (8, -1)], [True, True])
check("Ej.6 c) 33/3 = 11 es identidad para toda base b>=4", all(F(3*b + 3, 3) == b + 1 for b in range(4, 60)), True)
check("Ej.6 a) base 7: 1234+5432 = 6666", from_base("1234", 7) + from_base("5432", 7) == from_base("6666", 7), True)
check("Ej.6 a) base 6 inválida (dígito 6)", max(dig(c) for c in "1234" + "5432" + "6666"), 6)
check("Ej.6 f) 5 = sqrt(31) en base 8", from_base("31", 8) == 25 and 5 ** 2 == 25, True)
check("Ej.5 a) 9BB(16 = 100110111011(2", from_base("9BB", 16) == from_base("100110111011", 2), True)
check("Ej.5 d) 15513(8 = 1101101001011(2", from_base("15513", 8) == from_base("1101101001011", 2), True)
check("Ej.5 c) 1022210220(3 = 38726(9", from_base("1022210220", 3) == from_base("38726", 9), True)
check("Ej.5 b) 1011001011001101(2 = B2CD(16", from_base("1011001011001101", 2) == from_base("B2CD", 16), True)
check("Ej.8 b) Baz9 en base 64 = 0x5ACFD", ((1 * 64 + 26) * 64 + 51) * 64 + 61 == 0x5ACFD, True)

print("== Agregados 4 (Estilo v3) ==")
check("Luca p.7: 1101.11(2 = 13.75", from_base("1101.11", 2), F(1375, 100))
check("Luca p.11: 11001010011.1111(2 = 653.F(16", from_base("11001010011.1111", 2), from_base("653.F", 16))
check("Luca p.11: grupos 0110 0101 0011 . 1111 = 6 5 3 . F", [int(g, 2) for g in ("0110", "0101", "0011", "1111")], [6, 5, 3, 15])
x = F(61, 100); filas = []
for _ in range(5):
    p = 2 * x; d = int(p); x = p - d; filas.append((str(float(p)), d, str(float(x))))
check("0,61 x2: productos, digitos y residuos", filas, [("1.22", 1, "0.22"), ("0.44", 0, "0.44"), ("0.88", 0, "0.88"), ("1.76", 1, "0.76"), ("1.52", 1, "0.52")])
for k in range(0, 6):
    for g in range(16):
        bits = [(g >> j) & 1 for j in range(4)]
        assert sum(b * 2 ** (4 * k + j) for j, b in enumerate(bits)) == 16 ** k * g
check("grupo de 4 bits en posicion 4k vale 16^k * digito hex (k=0..5)", True, True)
for k in range(0, 6):
    for g in range(8):
        bits = [(g >> j) & 1 for j in range(3)]
        assert sum(b * 2 ** (3 * k + j) for j, b in enumerate(bits)) == 8 ** k * g
check("grupo de 3 bits en posicion 3k vale 8^k * digito octal (k=0..5)", True, True)
check("653 = 5*130+3, 130 = 5*26+0, 26 = 5*5+1, 5 = 5*1+0", [653 == 5*130+3, 130 == 5*26+0, 26 == 5*5+1, 5 == 5*1+0], [True]*4)
check("a0 = N mod b para N=653, b=2 y 5", (653 % 2, 653 % 5), (1, 3))


# ---------------------------------------------------------------------------
# Agregados del piloto v4 (2026-11-26). Cada bloque corresponde a un cambio
# del módulo 01 v4; el nombre de la comprobación dice qué sección respalda.
# ---------------------------------------------------------------------------


def col_add(a, b_, base):
    """Suma columna por columna (algoritmo de la escuela) de dos numerales en `base`.
    Devuelve (resultado, lista de acarreos de derecha a izquierda)."""
    ea, _, fa = a.replace(",", ".").partition(".")
    eb, _, fb = b_.replace(",", ".").partition(".")
    nf = max(len(fa), len(fb))
    fa, fb = fa.ljust(nf, "0"), fb.ljust(nf, "0")
    ne = max(len(ea), len(eb))
    ea, eb = ea.rjust(ne, "0"), eb.rjust(ne, "0")
    x, y = ea + fa, eb + fb
    out, carry, carries = "", 0, []
    for i in range(len(x) - 1, -1, -1):
        s = dig(x[i]) + dig(y[i]) + carry
        out = D[s % base] + out
        carry = s // base
        carries.append(carry)
    if carry:
        out = D[carry] + out
        ne += 1
    ent, fr = out[:len(out) - nf], out[len(out) - nf:]
    ent = ent.lstrip("0") or "0"
    fr = fr.rstrip("0")
    return (ent + ("," + fr if fr else "")), carries


def col_sub(a, b_, base):
    """Resta columna por columna con préstamo (a >= b_). Devuelve (resultado, préstamos)."""
    ea, _, fa = a.replace(",", ".").partition(".")
    eb, _, fb = b_.replace(",", ".").partition(".")
    nf = max(len(fa), len(fb))
    fa, fb = fa.ljust(nf, "0"), fb.ljust(nf, "0")
    ne = max(len(ea), len(eb))
    ea, eb = ea.rjust(ne, "0"), eb.rjust(ne, "0")
    x, y = ea + fa, eb + fb
    out, borrow, borrows = "", 0, []
    for i in range(len(x) - 1, -1, -1):
        s = dig(x[i]) - dig(y[i]) - borrow
        borrow = 1 if s < 0 else 0
        s += base * borrow
        out = D[s] + out
        borrows.append(borrow)
    assert borrow == 0
    ent, fr = out[:len(out) - nf], out[len(out) - nf:]
    ent = ent.lstrip("0") or "0"
    fr = fr.rstrip("0")
    return (ent + ("," + fr if fr else "")), borrows


def num(x, b):
    """Fraction -> numeral en base b con coma (solo para valores finitos en b)."""
    s, ds, per = to_base(x, b)
    assert per is None, (x, b)
    return s + ("," + ds if ds else "")


print("== v4: T1 criterio de parada (residuo fraccionario, no producto) ==")
p = F(1, 2) * 2
check("0,50 x 2 = 1,00: el producto vale 1 (no 0)", p, F(1))
check("0,50 x 2 = 1,00: el residuo fraccionario es 0", p - int(p), F(0))
check("0,25 a base 2 termina con residuo 0 tras 2 cifras", frac_digits(F(1, 4), 2, 40), ("01", None))

print("== v4: T2 criterios de corte de las divisiones sucesivas ==")


def div_hasta_menor(n, b):
    ds = []
    while n >= b:
        n, r = divmod(n, b)
        ds.append(r)
    ds.append(n)
    return "".join(D[d] for d in reversed(ds))


def div_hasta_cero(n, b):
    ds = []
    while True:
        n, r = divmod(n, b)
        ds.append(r)
        if n == 0:
            break
    return "".join(D[d] for d in reversed(ds))


iguales = all(div_hasta_menor(n, b) == div_hasta_cero(n, b) == int_to_base(n, b)
              for b in range(2, 17) for n in range(0, 5000))
check("cortar con cociente < b y seguir hasta cociente 0 dan los mismos dígitos (b=2..16, N=0..4999)", iguales, True)
check("N = 0: una sola división, 0 = b·0 + 0, el numeral es 0 (b=2)", div_hasta_cero(0, 2), "0")
check("653 base 5: la división extra 1 = 5·0 + 1 repite el último dígito", divmod(1, 5), (0, 1))

print("== v4: T4 y clasificación finita / periódica exacta / aproximada ==")
check("0,25 = 1/4: finita en base 2", exacto(F(1, 4), 2), True)
check("0,16 = 4/25: no finita en base 2 (periódica)", (exacto(F(4, 25), 2), frac_digits(F(4, 25), 2, 60)[1]), (False, (0, 20)))
check("0,63: periódica en base 2, preperíodo 2, período 20", frac_digits(F(63, 100), 2, 60)[1], (2, 20))
# Una expansión periódica escrita con su período es exacta: se reconstruye el valor.
ds, (ini, lon) = frac_digits(F(4, 25), 16, 60)
pre, per = ds[:ini], ds[ini:ini + lon]
val = F(int(pre or "0", 16), 16 ** len(pre)) + F(int(per, 16), (16 ** lon - 1) * 16 ** len(pre))
check("0,¯28F5C¯ en base 16 (período marcado) vale exactamente 4/25", (per, val), ("28F5C", F(4, 25)))
trunc = F(int("001010001", 2), 2 ** 9)
check("0,001010001₂ (9 cifras, sin período) no vale 0,16: es aproximación", trunc != F(4, 25), True)
check("error de esa aproximación: 0 < 0,16 − 0,001010001₂ < 2^-9", 0 < F(4, 25) - trunc < F(1, 2 ** 9), True)

print("== v4: valor, numeral y patrón de bits ==")
check("14 manzanas = 1110₂ = E₁₆ (Clase 02 (2014) p005)", (int_to_base(14, 2), int_to_base(14, 16)), ("1110", "E"))
check("ceros a la izquierda: 00001110₂ y 1110₂ valen lo mismo", from_base("00001110", 2), from_base("1110", 2))
check("0x8000 como patrón de 16 bits: bit 15 en 1 y el resto en 0", format(0x8000, "016b"), "1000000000000000")

print("== v4: pesos posicionales de 1011,11₂ (NOTAS pág. 3) ==")
pesos = [F(2) ** k for k in (3, 2, 1, 0, -1, -2)]
check("pesos 8, 4, 2, 1, 1/2, 1/4", pesos, [F(8), F(4), F(2), F(1), F(1, 2), F(1, 4)])
check("suma de pesos con bit 1: 8+2+1+1/2+1/4 = 11,75", F(8) + 2 + 1 + F(1, 2) + F(1, 4), F(47, 4))

print("== v4: multiplicar por la base corre la coma ==")
check("7000h × 10h = 70000h", hex(0x7000 * 0x10), "0x70000")
check("1011,11₂ × 10₂ = 10111,1₂", num(from_base("1011,11", 2) * 2, 2), "10111,1")
check("1011,11₂ ÷ 10₂ = 101,111₂", num(from_base("1011,11", 2) / 2, 2), "101,111")

print("== v4: T3 Práctico 0 Ej. 7 resuelto con aritmética de base 3 ==")
v3 = lambda s: from_base(s, 3)
check("10₃·12₃ = 120₃ (multiplicar por la base: agrega un 0)", num(v3("10") * v3("12"), 3), "120")
check("10₃·200,2₃ = 2002₃ (la coma corre un lugar)", num(v3("10") * v3("200,2"), 3), "2002")
check("10₃·2₃ = 20₃", num(v3("10") * v3("2"), 3), "20")
check("tabla de base 3: 2₃·2₃ = 11₃", num(v3("2") * v3("2"), 3), "11")
check("2₃·20₃ = 110₃", num(v3("2") * v3("20"), 3), "110")
check("2₃·10₃ = 20₃", num(v3("2") * v3("10"), 3), "20")
check("resta en columnas 120₃ − 11₃ = 102₃, préstamos [1,0,0]", col_sub("120", "11", 3), ("102", [1, 0, 0]))
check("resta en columnas 2002₃ − 110₃ = 1122₃, préstamos [0,1,1,0]", col_sub("2002", "110", 3), ("1122", [0, 1, 1, 0]))
check("102₃ · 11₃ = 102₃ + 1020₃ = 1122₃ (suma en columnas)", col_add("102", "1020", 3)[0], "1122")
check("x = 1122₃ / 102₃ = 11₃", num(v3("1122") / v3("102"), 3), "11")
check("2₃·11₃ = 22₃", num(v3("2") * v3("11"), 3), "22")
check("22₃ − 20₃ = 2₃", col_sub("22", "20", 3)[0], "2")
check("y = 2₃ / 10₃ = 0,2₃ (dividir por la base corre la coma)", num(v3("2") / v3("10"), 3), "0,2")
x3, y3 = v3("11"), v3("0,2")
check("control en base 3, ec. 1: 12₃·11₃ = 202₃", num(v3("12") * x3, 3), "202")
check("control en base 3, ec. 1: 2₃·0,2₃ = 1,1₃", num(v3("2") * y3, 3), "1,1")
check("control en base 3, ec. 1: 200,2₃ + 1,1₃ = 202₃ (suma en columnas)", col_add("200,2", "1,1", 3)[0], "202")
check("control en base 3, ec. 2: 2₃·11₃ − 20₃ = 2₃ = 10₃·0,2₃",
      (col_sub("22", "20", 3)[0], num(v3("10") * y3, 3)), ("2", "2"))
check("control decimal (solo como control): x = 4, y = 2/3", (x3, y3), (F(4), F(2, 3)))

print("== v4: Taller 0 Aritmética 2 a) en columnas (acarreos) ==")
check("143₅ + 124₅ = 322₅ con acarreos [1,1,0]", col_add("143", "124", 5), ("322", [1, 1, 0]))

print("== v4: práctica guiada, Ej. 4 c) y d) ==")
r, prods = F(1, 10000), []
for _ in range(16):
    r *= 2
    prods.append(r)
    r -= int(r)
check("0,0001×2 repetido: 13 productos menores que 1 y el 14.º es 1,6384",
      ([p < 1 for p in prods[:13]], prods[13]), ([True] * 13, F(16384, 10000)))
check("0,6384×2 = 1,2768 (segundo 1, cifra 15) y 0,2768×2 = 0,5536 (cifra 16 = 0)",
      (prods[14], prods[15]), (F(12768, 10000), F(5536, 10000)))
check("16 cifras de 0,0001 en base 2", frac_digits(F(1, 10000), 2, 16)[0], "0000000000000110")
r, prods16 = F(1, 10000), []
for _ in range(5):
    r *= 16
    prods16.append(r)
    r -= int(r)
check("0,0001×16 repetido: 0,0016 0,0256 0,4096 6,5536 8,8576",
      prods16, [F(16, 10000), F(256, 10000), F(4096, 10000), F(65536, 10000), F(88576, 10000)])
check("−10,25 = −1010,01₂ = −A,4₁₆", (num(F(-41, 4), 2), num(F(-41, 4), 16)), ("-1010,01", "-A,4"))
check("Ej. 1 d): 722 = 45·16 + 2 y 45 = 2·16 + 13", (divmod(722, 16), divmod(45, 16)), ((45, 2), (2, 13)))
check("Ej. 2 f): BEFA₁₆ = 11·4096 + 14·256 + 15·16 + 10 = 48890", 11 * 4096 + 14 * 256 + 15 * 16 + 10, 48890)

print("== v4: Examen diciembre 2023, Pregunta 1 a) (suma binaria sin signo) ==")
r, c = col_add("1010110101101101", "0110111100001100", 2)
check("1010 1101 0110 1101 + 0110 1111 0000 1100 = 1 0001 1100 0111 1001 (solución oficial)", r, "10001110001111001")
check("el resultado tiene 17 bits: hay acarreo final (carry) del bit 15", (len(r), c[-1]), (17, 1))
check("fila de acarreos de salida, del bit 15 al bit 0: 1110 1111 0000 1100", "".join(map(str, c[::-1])), "1110111100001100")
check("control hexadecimal: 0xAD6D + 0x6F0C = 0x11C79", hex(0xAD6D + 0x6F0C), "0x11c79")
check("control decimal: 44397 + 28428 = 72825 > 65535 = 2^16 − 1", (0xAD6D, 0x6F0C, 0xAD6D + 0x6F0C > 2 ** 16 - 1), (44397, 28428, True))

print("== v4: hallazgo para el módulo 03 (Notas 03 2026 v5, pág. 9, Ejemplo 1) ==")
check("74 en 8 bits es 01001010 (la nota imprime 01001000 = 72)", (format(74, "08b"), int("01001000", 2)), ("01001010", 72))
check("25 + 74 = 99 = 01100011 (la nota imprime 01100001 = 97)", (format(99, "08b"), int("01100001", 2)), ("01100011", 97))

print(f"\nRESUMEN: {n_ok} verificaciones OK, 0 discrepancias de cálculo.")
