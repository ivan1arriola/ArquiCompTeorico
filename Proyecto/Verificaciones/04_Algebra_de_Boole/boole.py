"""Herramientas de verificación del módulo 04 (álgebra de Boole): evaluar expresiones con la
notación del Práctico 3 (a' es el complemento de a, el producto es implícito o con · o .),
tablas de verdad, Σ/Π y mínimos en dos niveles exactos (Quine-McCluskey + cobertura exhaustiva)."""
from itertools import combinations, product


def _tokens(s):
    s = s.replace("’", "'").replace("·", "*").replace(".", "*").replace("⊕", "^").replace(" ", "")
    return list(s)


def compilar(expr, variables):
    """Devuelve una función de una asignación (dict) a 0/1. Gramática: suma > xor > producto > postfijo '."""
    t = _tokens(expr)
    pos = [0]

    def ver():
        return t[pos[0]] if pos[0] < len(t) else None

    def comer():
        pos[0] += 1
        return t[pos[0] - 1]

    def suma():
        f = xor()
        while ver() == "+":
            comer(); g = xor(); f = (lambda f, g: lambda a: f(a) | g(a))(f, g)
        return f

    def xor():
        f = prod()
        while ver() == "^":
            comer(); g = prod(); f = (lambda f, g: lambda a: f(a) ^ g(a))(f, g)
        return f

    def prod():
        f = post()
        while ver() is not None and (ver() == "*" or ver() == "(" or ver().isalnum()):
            if ver() == "*":
                comer()
            g = post(); f = (lambda f, g: lambda a: f(a) & g(a))(f, g)
        return f

    def post():
        f = atomo()
        while ver() == "'":
            comer(); f = (lambda f: lambda a: 1 - f(a))(f)
        return f

    def atomo():
        c = comer()
        if c == "(":
            f = suma()
            assert comer() == ")", expr
            return f
        if c in "01":
            return lambda a, c=int(c): c
        assert c in variables, f"variable {c!r} en {expr!r}"
        return lambda a, c=c: a[c]

    f = suma()
    assert pos[0] == len(t), f"sobra texto en {expr!r}"
    return f


def asignacion(k, variables):
    n = len(variables)
    return {v: (k >> (n - 1 - j)) & 1 for j, v in enumerate(variables)}


def unos(expr, variables):
    f = compilar(expr, variables)
    return {k for k in range(2 ** len(variables)) if f(asignacion(k, variables))}


def equivalentes(e1, e2, variables, indif=()):
    a, b = unos(e1, variables), unos(e2, variables)
    return {k for k in a ^ b if k not in set(indif)} == set()


def termino(cubo, variables):
    """cubo: cadena con 0/1/- en el orden de variables -> producto con apóstrofos."""
    s = "".join(v + ("'" if b == "0" else "") for v, b in zip(variables, cubo) if b != "-")
    return s or "1"


def implicantes_primos(m, x, n):
    actual = {format(k, f"0{n}b") for k in set(m) | set(x)}
    primos = set()
    while actual:
        usados, sig = set(), set()
        for a, b in combinations(sorted(actual), 2):
            dif = [i for i in range(n) if a[i] != b[i]]
            if len(dif) == 1 and "-" not in (a[dif[0]], b[dif[0]]):
                sig.add(a[:dif[0]] + "-" + a[dif[0] + 1:]); usados |= {a, b}
        primos |= actual - usados
        actual = sig
    return primos


def cubre(cubo, k, n):
    b = format(k, f"0{n}b")
    return all(c in ("-", d) for c, d in zip(cubo, b))


def minimos(m, variables, x=()):
    """Todas las sumas de productos mínimas (menos términos, luego menos literales)."""
    n = len(variables)
    m = set(m)
    if not m:
        return [[]]
    primos = sorted(implicantes_primos(m, x, n))
    mejores, mejor = [], None
    for r in range(1, len(primos) + 1):
        for comb in combinations(primos, r):
            if all(any(cubre(c, k, n) for c in comb) for k in m):
                costo = (r, sum(c.count("0") + c.count("1") for c in comb))
                if mejor is None or costo < mejor:
                    mejor, mejores = costo, [comb]
                elif costo == mejor:
                    mejores.append(comb)
        if mejores:
            break
    return [[termino(c, variables) for c in comb] for comb in mejores]


def minimos_pos(m, variables, x=()):
    """Mínimos en producto de sumas: se minimizan los ceros y se aplica De Morgan."""
    ceros = set(range(2 ** len(variables))) - set(m) - set(x)
    res = []
    for sol in minimos(ceros, variables, x):
        sumas = []
        for t in sol:
            lits, i = [], 0
            while i < len(t):
                neg = i + 1 < len(t) and t[i + 1] == "'"
                lits.append(t[i] if neg else t[i] + "'")
                i += 2 if neg else 1
            sumas.append("(" + "+".join(lits) + ")")
        res.append(sumas)
    return res
