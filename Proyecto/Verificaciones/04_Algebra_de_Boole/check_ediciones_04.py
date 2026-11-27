#!/usr/bin/env python3
"""Comprueba la edición de estudio del módulo 04: (1) las citas del docente son literales (están en una
transcripción), (2) las frases entre comillas de las notas al pie están en un PDF o transcripción del módulo,
(3) toda nota [^n] referida tiene definición y viceversa, (4) cada expresión booleana con complementos
escrita en código (`…'…`) aparece, sin espacios, en la salida de verif_04.py o en la verificación de los
ítems (verif_04_items), (5) cada lista Σ(...) o Π(...) aparece en las fuentes o en la verificación.
Salida: check_ediciones_04_salida.txt"""
import re, subprocess, pathlib, sys
AQUI = pathlib.Path(__file__).resolve().parent
R = AQUI.parents[2]
MC = R / "Material_Curso"
def norm(t): return re.sub(r"[^0-9a-záéíóúñü]+", " ", t.lower()).strip()
def pdf(p): return subprocess.run(["pdftotext", "-layout", str(p), "-"], capture_output=True, text=True).stdout
transc = "".join(p.read_text(encoding="utf-8") for p in [
    MC / "OpenFING/Teorico_2022/2022_clase_05_algebra_de_boole.md",
    MC / "OpenFING/Teorico_2022/2022_clase_06_circuitos_combinatorios_1.md",
    MC / "OpenFING/Practico_2020/2020_practico_03_ej04_ej07_ej11.md",
    MC / "OpenFING/Teorico_2014/2014_clase_06_algebra_de_boole.md",
    MC / "OpenFING/Teorico_2014/2014_clase_07_circuitos_combinatorios_1.md",
    MC / "OpenFING/Teorico_2014/2014_clase_08_circuitos_combinatorios_2.md"])
fuentes = pdf(next((MC / "Temario").glob("04_*/Notas_04*.pdf")))
for f in (MC / "Temario/05_Circuitos_Combinatorios").glob("*.pdf"): fuentes += pdf(f)
plan = (AQUI / "plan_edicion_04.md").read_text(encoding="utf-8")
for ruta in set(re.findall(r"(\d{4}/sol\w+\.pdf|sol\w+\.pdf)", plan)):
    for f in (MC / "Pruebas_anteriores").rglob(pathlib.Path(ruta).name): fuentes += pdf(f)
fuentes += pdf(MC / "General/ObjetivosdeaprendizajeArquitectura2026.pdf")
todo = norm(transc + " " + fuentes)
verif = "".join(p.read_text(encoding="utf-8") for p in AQUI.glob("verif_04*.txt"))
verif += "".join(p.read_text(encoding="utf-8") for p in AQUI.glob("verif_04*.py"))
verif_plano = re.sub(r"[\s·*]+", "", verif)
plano_fuentes = re.sub(r"\s+", "", fuentes)
EXCEPCIONES = {
    "una función f de n variables x1 xn booleanas es una aplicación del espacio g sobre el espacio g":
        "Notas pág. 7: pdftotext separa subíndices y exponentes ('x 1 ... x n', 'G n')",
}
ok = fallas = 0
salida = []
for ed in ("aprender", "practicar"):
    ruta = R / f"PDF/ediciones/04_Algebra_de_Boole/{ed}.md"
    if not ruta.exists(): continue
    md = ruta.read_text(encoding="utf-8")
    salida.append(f"== {ed}.md ({len(md.split())} palabras)")
    for m in re.finditer(r"> \*\*El docente[^*]*:\*\* \"(.+?)\"", md):
        if all(norm(p) in norm(transc) for p in re.split(r"\[\.\.\.\]|…", m.group(1)) if len(norm(p)) >= 8): ok += 1
        else: fallas += 1; salida.append("  CITA NO LITERAL: " + m.group(1)[:90])
    refs = set(re.findall(r"\[\^(\d+)\](?!:)", md)); defs = set(re.findall(r"^\[\^(\d+)\]:", md, re.M))
    for n in sorted(refs - defs, key=int): fallas += 1; salida.append(f"  nota sin definición: {n}")
    for n in sorted(defs - refs, key=int): fallas += 1; salida.append(f"  nota sin referencia: {n}")
    ok += len(refs & defs)
    for m in re.finditer(r"^\[\^\d+\]:.*?\"([^\"]{20,}?)\"", md, re.M):
        if re.search(r"[`/]|pág\.", m.group(1)): continue
        for parte in re.split(r"\[\.\.\.\]|…", m.group(1)):
            q = norm(parte)
            if len(q) < 12: continue
            if q in todo or q in norm(verif) or q in EXCEPCIONES: ok += 1
            else: fallas += 1; salida.append("  CITA DE NOTA NO ENCONTRADA: " + q[:90])
    # (4) expresiones booleanas con complemento
    sin = []
    from markdown_it import MarkdownIt
    spans = set()
    for tok in MarkdownIt("commonmark").enable("table").parse(md):
        for ch in (tok.children or []):
            if ch.type == "code_inline" and "'" in ch.content: spans.add(ch.content)
    for code in spans:
        code = re.sub(r"\((por|la|las|del|de|propiedad|axioma)[^)]*\)", "", code)
        for lado in re.split(r"=|⇒|→", code):
            e = re.sub(r"[\s·*]+", "", lado)
            e = re.sub(r"^f\d?(\([a-z,]+\))?$", "", e)
            if len(e) < 3 or not re.search(r"[a-z]'", e): continue
            if e in verif_plano: ok += 1
            else: sin.append(lado.strip())
    if sin: fallas += len(sin); salida.append("  EXPRESIONES SIN RESPALDO EN LA VERIFICACIÓN: " + " | ".join(sorted(sin)))
    # (5) listas Σ / Π
    for m in set(re.findall(r"[ΣΠ]\s*\(([\d,\s…]+)\)", md)):
        lista = re.sub(r"\s+", "", m)
        if "…" in lista or lista in plano_fuentes or lista in verif_plano or ("{" + lista + "}") in verif_plano: ok += 1
        else: fallas += 1; salida.append(f"  LISTA Σ/Π SIN RESPALDO: {lista}")
salida.append(f"\n{ok} OK, {fallas} fallas")
texto = "\n".join(salida) + "\n"
(AQUI / "check_ediciones_04_salida.txt").write_text(texto, encoding="utf-8")
print(texto)
sys.exit(1 if fallas else 0)
