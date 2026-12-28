"""Verifica todas las cuentas de las notas de jerarquía de memoria.

Simulador de caché genérico (directa = 1 vía, totalmente asociativa = L vías),
con LRU o FIFO, write-allocate (una escritura que falla trae el bloque, como en el curso).
Uso: python3 -I verificar.py  -> imprime cada caso y termina con error si algo no coincide.
"""
import math
import sys

fallos = 0


def ok(nombre, obtenido, esperado):
    global fallos
    bien = obtenido == esperado
    fallos += not bien
    print(f"[{'OK ' if bien else 'MAL'}] {nombre}: {obtenido}" + ("" if bien else f"  (esperado {esperado})"))


def campos(bits_dir, tam_cache, tam_linea, vias):
    """Devuelve (tag, indice, byte) en bits. vias=None -> totalmente asociativa."""
    lineas = tam_cache // tam_linea
    if vias is None:
        vias = lineas
    conjuntos = lineas // vias
    b = int(math.log2(tam_linea))
    i = int(math.log2(conjuntos))
    return (bits_dir - i - b, i, b)


class Cache:
    def __init__(self, tam_cache, tam_linea, vias, politica="LRU"):
        self.linea = tam_linea
        self.lineas = tam_cache // tam_linea
        self.vias = vias or self.lineas
        self.conj = self.lineas // self.vias
        self.pol = politica
        self.sets = [[] for _ in range(self.conj)]  # cada conjunto: lista de bloques, [0] = víctima
        self.hits = self.misses = self.reemplazos = 0
        self.primer_reemplazo = None

    def acceso(self, dir_, etiqueta=None):
        bloque = dir_ // self.linea
        s = self.sets[bloque % self.conj]
        if bloque in s:
            self.hits += 1
            if self.pol == "LRU":
                s.remove(bloque)
                s.append(bloque)
            return True
        self.misses += 1
        if len(s) == self.vias:
            s.pop(0)
            self.reemplazos += 1
            if self.primer_reemplazo is None:
                self.primer_reemplazo = etiqueta
        s.append(bloque)
        return False

    def tasa(self):
        from fractions import Fraction
        return Fraction(self.hits, self.hits + self.misses)


def desarmar(dir_, t, i, b):
    return dir_ >> (i + b), (dir_ >> b) & ((1 << i) - 1) if i else 0, dir_ & ((1 << b) - 1)


print("== Campos de dirección ==")
ok("Nota 19, directa (24 b, 64 KB, 4 B)", campos(24, 64 * 1024, 4, 1), (8, 14, 2))
ok("Nota 19, totalmente asociativa", campos(24, 64 * 1024, 4, None), (22, 0, 2))
ok("Nota 19, 2 vías", campos(24, 64 * 1024, 4, 2), (9, 13, 2))
ok("Clase 2022, directa con 8086 (20 b)", campos(20, 64 * 1024, 4, 1), (4, 14, 2))
ok("Clase 2022, 2 vías con 8086", campos(20, 64 * 1024, 4, 2), (5, 13, 2))
ok("Práctico 11 Ej. 3a directa", campos(20, 4096, 16, 1), (8, 8, 4))
ok("Práctico 11 Ej. 3b totalmente asociativa", campos(20, 4096, 16, None), (16, 0, 4))
ok("Práctico 11 Ej. 3c 2 vías", campos(20, 4096, 16, 2), (9, 7, 4))
ok("Práctico 11 Ej. 4 (32 b, 32 KB, 4 vías, 16 B)", campos(32, 32 * 1024, 16, 4), (19, 9, 4))
ok("Práctico 11 Ej. 4b 0xABCDE8F8 (tag, conjunto, byte)", tuple(hex(x) for x in desarmar(0xABCDE8F8, 19, 9, 4)),
   ("0x55e6f", "0x8f", "0x8"))
ok("Práctico 11 Ej. 6a L1 (24 b, 1 KB, 16 líneas, TA)", campos(24, 1024, 64, None), (18, 0, 6))
ok("Práctico 11 Ej. 6c L2 (32 KB, 128 líneas, 4 vías)", campos(24, 32 * 1024, 256, 4), (11, 5, 8))
ok("Ejemplo presentación práctico (24 b, 128 KB, 64 B, directa)", campos(24, 128 * 1024, 64, 1), (7, 11, 6))
ok("Taller 11 Ej. 2a (26 b, 32 KB, 512 líneas, 4 vías)", campos(26, 32 * 1024, 64, 4), (13, 7, 6))
ok("Examen 07/2016", campos(16, 32 * 1024, 16, 2), (2, 10, 4))
ok("Examen 12/2016", campos(32, 16 * 1024, 32, 1), (18, 9, 5))
ok("Examen 12/2017", campos(20, 4096, 256, 4), (10, 2, 8))
ok("Examen 07/2019 (8086, 64 KB, 1024 conj, 4 vías -> línea 16 B)", campos(20, 64 * 1024, 16, 4), (6, 10, 4))
ok("Examen 02/2026", campos(16, 4096, 16, 1), (4, 8, 4))
ok("Examen 07/2026 directa (31 b)", campos(31, 256 * 1024, 32, 1), (13, 13, 5))
ok("Examen 07/2026 TA", campos(31, 256 * 1024, 32, None), (26, 0, 5))
ok("Examen 07/2026 2 vías", campos(31, 256 * 1024, 32, 2), (14, 12, 5))
# Examen 07/2025: palabras de 4 B, dirección de 32 bits a nivel de palabra.
ok("Examen 07/2025 directa (palabra)", campos(32, 64 * 1024 // 4, 128 // 4, 1), (18, 9, 5))
ok("Examen 07/2025 8 vías", campos(32, 64 * 1024 // 4, 128 // 4, 8), (21, 6, 5))
ok("Examen 07/2025 TA", campos(32, 64 * 1024 // 4, 128 // 4, None), (27, 0, 5))
# Parcial 2026 P3: 36 b, 4 vías, tag 21, 2048 conjuntos -> byte 4 -> línea 16 B, 128 KB.
b = 36 - 21 - 11
ok("Parcial 11/2026 P3 línea", 2 ** b, 16)
ok("Parcial 11/2026 P3 capacidad (KB)", 2048 * 4 * 16 // 1024, 128)
ok("Parcial 11/2026 P3 0xCA1BB827F (tag, conj, byte)", tuple(hex(x) for x in desarmar(0xCA1BB827F, 21, 11, 4)),
   ("0x194377", "0x27", "0xf"))
ok("Parcial 2022 P1 capacidad (MB)", (2 ** 10) * 4 * (2 ** 10) // 2 ** 20, 4)
ok("Examen 12/2022 dirección y capacidad", (16 + 9 + 7, 512 * 4 * 128 // 1024), (32, 256))

print("\n== Trazas de accesos ==")
c = Cache(32 * 64, 64, 2)
r = [c.acceso(a) for a in (0xC34A6, 0xC38AB, 0xC3480)]
ok("Examen 02/2018", (r, str(c.tasa())), ([False, False, True], "1/3"))
ok("Examen 02/2018 campos 0xC34A6", tuple(hex(x) for x in desarmar(0xC34A6, 10, 4, 6)), ("0x30d", "0x2", "0x26"))
ok("Examen 02/2018 campos 0xC38AB", tuple(hex(x) for x in desarmar(0xC38AB, 10, 4, 6)), ("0x30e", "0x2", "0x2b"))

c = Cache(32 * 128, 128, 4)
r = [c.acceso(a) for a in (0xA64CDE, 0xA64CFE, 0xA646FE)]
ok("Examen 02/2022", (r, str(c.tasa())), ([False, True, False], "1/3"))
ok("Examen 02/2022 campos 0xA646FE", tuple(hex(x) for x in desarmar(0xA646FE, 14, 3, 7)), ("0x2991", "0x5", "0x7e"))

c = Cache(128 * 1024, 64, 1)
dirs = (0xA52512, 0xA52516, 0xA52552, 0xA52562, 0xA52512)
r = [c.acceso(a) for a in dirs]
ok("Presentación práctico 11 (directa)", (r, str(c.tasa())), ([False, True, False, True, True], "3/5"))
ok("  campos 0xA52512 (tag, línea, byte)", tuple(hex(x) for x in desarmar(0xA52512, 7, 11, 6)), ("0x52", "0x494", "0x12"))
ok("  campos 0xA52552", tuple(hex(x) for x in desarmar(0xA52552, 7, 11, 6)), ("0x52", "0x495", "0x12"))
c = Cache(128 * 1024, 64, None)
r = [c.acceso(a) for a in dirs]
ok("Presentación práctico 11 (totalmente asociativa)", str(c.tasa()), "3/5")

for orden in ("columnas", "filas"):
    c = Cache(128, 8, None)
    for i in range(8):
        for j in range(8):
            f, k = (j, i) if orden == "columnas" else (i, j)
            c.acceso(0x1000 + (f * 8 + k) * 2)
    ok(f"Examen 07/2017 short B[8][8] por {orden}", str(c.tasa()), "3/4")

c1, c2 = Cache(16 * 1024, 8, None), Cache(4 * 1024, 128, 1)
for i in range(1024):
    c1.acceso(2 * i)
    c2.acceso(2 * i)
ok("Examen 12/2023 caché 1", str(c1.tasa()), "3/4")
ok("Examen 12/2023 caché 2", str(c2.tasa()), "63/64")

for n in (2, 4, 8, 16):
    c = Cache(1024, 64, n, "FIFO")
    for i in range(2048):
        c.acceso(2 * i, i)
    ok(f"Examen 12/2024 primer reemplazo con N={n}", c.primer_reemplazo, 512)

# Práctico 11 Ej. 5: matrices de 512x512 de 16 bits, a en 0x100000, b y c a continuación.
def p11e5(vias, por_columnas=False, tam=128 * 1024):
    c = Cache(tam, 32, vias)
    base = {"a": 0x100000, "b": 0x100000 + 512 * 512 * 2, "c": 0x100000 + 2 * 512 * 512 * 2}
    for x in range(512):
        for y in range(512):
            i, j = (y, x) if por_columnas else (x, y)
            off = (i * 512 + j) * 2
            c.acceso(base["a"] + off)
            c.acceso(base["b"] + off)
            c.acceso(base["c"] + off)  # escritura: también es acceso (write-allocate)
    return c.tasa()

ok("Práctico 11 Ej. 5b directa, por filas", str(p11e5(1)), "0")
ok("Práctico 11 Ej. 5c directa, por columnas", str(p11e5(1, True)), "0")
ok("Práctico 11 Ej. 5d 2 vías LRU", str(p11e5(2)), "0")
ok("Práctico 11 Ej. 5d 4 vías LRU", str(p11e5(4)), "15/16")

# Taller 11 Ej. 2c: int a[2048] desde 0, a[i] = a[i]*2 (lectura + escritura).
c = Cache(32 * 1024, 64, 4, "FIFO")
for i in range(2048):
    c.acceso(4 * i)
    c.acceso(4 * i)
ok("Taller 11 Ej. 2c hit rate", str(c.tasa()), "31/32")
ok("Taller 11 Ej. 2c reemplazos", c.reemplazos, 0)
amat_wb = 10 + (1 / 32) * (2000 + 1000)
ok("Taller 11 Ej. 2d-i AMAT write-back (ns)", amat_wb, 103.75)
amat_wt = (16 * 10 + 1 * 1000 + 16 * 100) / 32
ok("Taller 11 Ej. 2d-ii AMAT write-through (ns)", amat_wt, 86.25)

# Taller 11 Ej. 2b: con FIFO y 4 vías, cuatro bloques nuevos del mismo conjunto sacan al primero.
c = Cache(32 * 1024, 64, 4, "FIFO")
seq = [0x1234567, 0x1236567, 0x1234567, 0x1238567, 0x123A567, 0x123C567]
r = [c.acceso(a) for a in seq]
ok("Taller 11 Ej. 2b (FIFO): el último acceso reemplaza", (r, c.reemplazos, 0x1234567 // 64 in c.sets[(0x1234567 // 64) % 128]),
   ([False, False, True, False, False, False], 1, False))
c = Cache(32 * 1024, 64, 4, "LRU")
r = [c.acceso(a) for a in seq]
ok("  mismo caso con LRU: el bloque usado de nuevo sobrevive", 0x1234567 // 64 in c.sets[(0x1234567 // 64) % 128], True)
# LRU frente a FIFO en un conjunto de 2 vías: A B A C
for pol, sale in (("LRU", "B"), ("FIFO", "A")):
    c = Cache(2 * 16, 16, 2, pol)
    A, B, C = 0, 32, 64
    for x in (A, B, A, C):
        c.acceso(x)
    queda = {A: "A", B: "B", C: "C"}
    ok(f"Ejemplo A B A C con {pol}: sale", ({"A", "B", "C"} - {queda[b * 16] for b in c.sets[0]}).pop(), sale)

c = Cache(16 * 1024, 32, 1)
c.acceso(0x4C3D2E1F)
ok("Examen 12/2016 hit con 0x4C3D2E1A", c.acceso(0x4C3D2E1A), True)
c.acceso(0x5C3D2E1F)
ok("Examen 12/2016 0x5C3D2E1F reemplaza", (c.reemplazos, c.acceso(0x4C3D2E1F)), (1, False))

print("\n== Fórmulas ==")
ok("Stallings Ej. 4.1 (ms)", round(0.95 * 0.01 + 0.05 * (0.01 + 0.1), 4), 0.015)
ok("Stallings Ej. 4.1 con la fórmula del curso (ms)", round(0.01 + 0.05 * 0.1, 4), 0.015)
ok("Mano 12-5 (ns)", 100 + 0.1 * 1000, 200.0)
ok("Ejemplo dos niveles (ns)", 1 + 0.1 * (10 + 0.2 * 100), 4.0)
ok("Stallings Ej. 4.3 (escrituras para que convenga write-back)", (32 // 4) * 30 // 30, 8)

print(f"\n{fallos} fallos")
sys.exit(1 if fallos else 0)
