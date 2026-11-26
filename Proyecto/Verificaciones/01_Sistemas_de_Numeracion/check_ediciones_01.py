# Comprueba que la edición de estudio (PDF Aprender / Practicar) no agregue datos ni citas.
# Uso (desde la raíz del repo):
#   python3 -I Proyecto/Verificaciones/01_Sistemas_de_Numeracion/check_ediciones_01.py > \
#       Proyecto/Verificaciones/01_Sistemas_de_Numeracion/check_ediciones_01_salida.txt
#
# Para cada archivo de PDF/ediciones/01_Sistemas_de_Numeracion/:
#   1. cada texto entre comillas (3 palabras o más) tiene que estar, literal salvo puntuación,
#      en el .md v4 o en alguna de las tres transcripciones;
#   2. cada línea con dígitos de un bloque de código text tiene que estar en el .md v4
#      (sin contar espacios ni subíndices);
#   3. cada número de 3 o más cifras de la prosa tiene que aparecer en el .md v4.
# Lo que no se encuentra se lista como "REVISAR" para cotejarlo a mano: no es por sí un error
# (puede ser una tabla reformateada), pero cada caso queda anotado con su resolución en
# auditoria_edicion_estudio.md.
import re
import sys
import unicodedata
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
RAIZ = Path(__file__).resolve().parents[3]
V4 = (RAIZ / "Material_Estudio_Personalizado" / "01_Sistemas_de_Numeracion.md").read_text(encoding="utf-8")
TRANS = [
    "Material_Curso/OpenFING/Teorico_2022/2022_clase_02_sistemas_numeracion_y_codificacion.md",
    "Material_Curso/OpenFING/Teorico_2014/2014_clase_02_sistemas_numeracion_codigos_errores.md",
    "Material_Curso/OpenFING/Practico_2020/2020_practico_00_ej04.md",
]
SUB = str.maketrans("₀₁₂₃₄₅₆₇₈₉₊₋⁰¹²³⁴⁵⁶⁷⁸⁹⁻ᵦ", "0123456789+-0123456789-b")


def norm(t):
    t = unicodedata.normalize("NFKD", t.lower())
    t = "".join(c for c in t if not unicodedata.combining(c))
    t = re.sub(r"[^a-z0-9ñ ]+", " ", t)
    return re.sub(r"\s+", " ", t).strip()


def compacto(t):
    return re.sub(r"[\s`*|]", "", t.translate(SUB)).replace("·", "").replace("−", "-")


ref_texto = norm(V4) + " " + " ".join(norm((RAIZ / p).read_text(encoding="utf-8")) for p in TRANS)
ref_comp = compacto(V4)
total = 0
for md in sorted((RAIZ / "PDF/ediciones/01_Sistemas_de_Numeracion").glob("*.md")):
    lineas = md.read_text(encoding="utf-8").splitlines()
    revisar = []
    n_citas = n_cod = n_num = 0
    en_codigo = mermaid = False
    for i, ln in enumerate(lineas, 1):
        if ln.startswith("```"):
            en_codigo = not en_codigo
            mermaid = en_codigo and "mermaid" in ln
            continue
        if en_codigo:
            if mermaid or not re.search(r"\d", ln):
                continue
            n_cod += 1
            c = compacto(ln.split("#")[0] if ";" not in ln else ln.split(";")[0])
            if c and c not in ref_comp:
                revisar.append((i, "código", ln.strip()))
            continue
        if ln.startswith("[^"):
            continue
        for cita in re.findall(r"[\"“]([^\"”]{12,})[\"”]", ln):
            for trozo in re.split(r"\[[^\]]*\]|…|\.\.\.", cita):
                t = norm(trozo)
                if len(t.split()) < 3:
                    continue
                n_citas += 1
                if t not in ref_texto:
                    revisar.append((i, "cita", trozo.strip()))
        prosa = re.sub(r"\[\^\d+\]", "", ln)
        for num in re.findall(r"(?<![\w^])\d[\d.,]{2,}\d*", prosa.translate(SUB)):
            num = num.rstrip(".,")
            if len(re.sub(r"\D", "", num)) < 3:
                continue
            n_num += 1
            if num not in V4.translate(SUB):
                revisar.append((i, "número", num))
    total += len(revisar)
    print(f"== {md.relative_to(RAIZ)} ==")
    print(f"INFO   citas: {n_citas} · líneas de cuentas: {n_cod} · números de 3+ cifras: {n_num}")
    for i, tipo, t in revisar:
        print(f"REVISAR línea {i} ({tipo}): {t}")
print(f"\nRESUMEN: {total} casos para revisar a mano.")
