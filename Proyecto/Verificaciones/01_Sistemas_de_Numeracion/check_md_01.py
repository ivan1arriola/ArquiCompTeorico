# Comprobaciones de forma del módulo 01 (piloto v4).
# Uso (desde la raíz del repo):
#   python3 -I Proyecto/Verificaciones/01_Sistemas_de_Numeracion/check_md_01.py > \
#       Proyecto/Verificaciones/01_Sistemas_de_Numeracion/check_md_01_salida.txt
# Revisa: anclas de los índices, bloques <div class="bloque"> balanceados, bloques de código
# cerrados, líneas de código de más de 95 caracteres y citas literales del docente contra
# las transcripciones de OpenFING.
import re
import sys
import unicodedata
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
RAIZ = Path(__file__).resolve().parents[3]
MD = RAIZ / "Material_Estudio_Personalizado" / "01_Sistemas_de_Numeracion.md"
TRANS = {
    "Clase 02 (2022)": RAIZ / "Material_Curso/OpenFING/Teorico_2022/2022_clase_02_sistemas_numeracion_y_codificacion.md",
    "Clase 02 (2014)": RAIZ / "Material_Curso/OpenFING/Teorico_2014/2014_clase_02_sistemas_numeracion_codigos_errores.md",
    "OpenFING (2020)": RAIZ / "Material_Curso/OpenFING/Practico_2020/2020_practico_00_ej04.md",
}
texto = MD.read_text(encoding="utf-8")
lineas = texto.splitlines()
fallas = 0


def falla(msg):
    global fallas
    fallas += 1
    print("FALLA ", msg)


def slug(t):
    t = t.strip().lower()
    t = re.sub(r"[`*_]", "", t)
    t = re.sub(r"<[^>]+>", "", t)
    t = "".join(c for c in t if c.isalnum() or c in " -" or unicodedata.category(c).startswith("M"))
    return t.replace(" ", "-")


# 1. Encabezados y anclas (fuera de bloques de código)
anclas, en_codigo = {}, False
for ln in lineas:
    if ln.startswith("```"):
        en_codigo = not en_codigo
        continue
    m = re.match(r"^(#{1,6})\s+(.*)$", ln)
    if m and not en_codigo:
        s = slug(m.group(2))
        n = anclas.get(s, 0)
        anclas[s] = n + 1
        if n:
            anclas[f"{s}-{n}"] = 1
if en_codigo:
    falla("hay un bloque de código sin cerrar")
enlaces = re.findall(r"\]\(#([^)]+)\)", texto)
rotos = sorted({e for e in enlaces if e not in anclas})
for e in rotos:
    falla(f"ancla rota: #{e}")
print(f"INFO   encabezados: {sum(anclas.values())}; enlaces internos: {len(enlaces)}; rotos: {len(rotos)}")

# 2. Bloques div
aperturas = len(re.findall(r'<div class="bloque">', texto))
cierres = len(re.findall(r"</div>", texto))
if aperturas != cierres:
    falla(f"div bloque: {aperturas} aperturas y {cierres} cierres")
print(f"INFO   div bloque: {aperturas} aperturas, {cierres} cierres")
for i, ln in enumerate(lineas):
    if ln.strip() == '<div class="bloque">' and i + 1 < len(lineas) and lineas[i + 1].strip():
        falla(f"línea {i + 1}: falta la línea en blanco después de <div class=\"bloque\">")
    if ln.strip() == "</div>" and i > 0 and lineas[i - 1].strip():
        falla(f"línea {i + 1}: falta la línea en blanco antes de </div>")

# 3. Largo de líneas de código
en_codigo, largas, mermaid = False, 0, False
for i, ln in enumerate(lineas, 1):
    if ln.startswith("```"):
        en_codigo = not en_codigo
        mermaid = en_codigo and ln.strip() == "```mermaid"
        continue
    if en_codigo and not mermaid and len(ln) > 95:
        largas += 1
        falla(f"línea {i}: código de {len(ln)} caracteres (> 95)")
print(f"INFO   líneas de código > 95 caracteres: {largas}")


# 4. Citas literales del docente
def norm(t):
    t = unicodedata.normalize("NFKD", t.lower())
    t = "".join(c for c in t if not unicodedata.combining(c))
    t = re.sub(r"[^a-z0-9ñ ]+", " ", t)
    return re.sub(r"\s+", " ", t).strip()


fuentes = {k: norm(v.read_text(encoding="utf-8")) for k, v in TRANS.items()}
n_citas, n_ok = 0, 0
for i, ln in enumerate(lineas, 1):
    if "Lo que dijo el docente" not in ln:
        continue
    clave = next((k for k in TRANS if k in ln), None)
    if clave is None:
        continue
    for cita in re.findall(r"[\"“]([^\"”]{12,})[\"”]", ln):
        for trozo in re.split(r"\[[^\]]*\]|…|\.\.\.", cita):
            t = norm(trozo)
            if len(t.split()) < 3:
                continue
            n_citas += 1
            if t in fuentes[clave]:
                n_ok += 1
            else:
                falla(f"línea {i}: cita no encontrada en {clave}: \"{trozo.strip()}\"")
print(f"INFO   fragmentos de citas del docente comprobados: {n_citas}; encontrados: {n_ok}")

print(f"\nRESUMEN: {fallas} fallas.")
