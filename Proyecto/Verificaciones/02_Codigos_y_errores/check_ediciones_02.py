#!/usr/bin/env python3
"""Comprueba la edición de estudio del módulo 02: (1) las citas del docente son literales (están en la transcripción),
(2) las frases entre comillas de las notas al pie están en el PDF o la transcripción citada, (3) toda nota [^n] referida
tiene definición y viceversa, (4) los números de 3+ cifras de las ediciones aparecen en las fuentes o en verif_02.py.
Salida: check_ediciones_02_salida.txt"""
import re, subprocess, pathlib, sys
R = pathlib.Path(__file__).resolve().parents[3]
def norm(t): return re.sub(r"[^0-9a-záéíóúñü]+", " ", t.lower()).strip()
def pdf(p): return subprocess.run(["pdftotext", "-layout", str(p), "-"], capture_output=True, text=True).stdout
MC = R / "Material_Curso"
PA = MC / "Pruebas_anteriores"
corpus = {
 "NOTAS": pdf(MC / "Temario/02_Codigos_y_errores/Notas_02_Codigos_y_Errores_2026_v4.5.pdf"),
 "CLASE14": (MC / "OpenFING/Teorico_2014/2014_clase_03_codigos_y_errores.md").read_text(encoding="utf-8"),
}
extra = ""
for f in PA.rglob("*.pdf"):
    if any(k in f.name for k in ("202112", "201802", "202402", "202507", "202607", "201412", "201602", "Parcial2013", "Parcial2017", "PrimerParcialAC2026", "Taller_Preparacion_Primer")):
        extra += pdf(f)
for f in (MC / "Temario/03_Representacion_interna_de_datos").glob("*.pdf"):
    if f.name in ("Practico01_2026.pdf", "taller01-letra.pdf"): extra += pdf(f)
extra += pdf(MC / "General/ObjetivosdeaprendizajeArquitectura2026.pdf")
corpus["EXTRA"] = extra
todo = norm(" ".join(corpus.values()))
verif = (pathlib.Path(__file__).parent / "verif_02.py").read_text(encoding="utf-8")
fallas = 0; ok = 0
for ed in ("aprender", "practicar"):
    md = (R / f"PDF/ediciones/02_Codigos_y_errores/{ed}.md").read_text(encoding="utf-8")
    print(f"== {ed}.md ({len(md.split())} palabras)")
    for m in re.finditer(r"> \*\*El docente:\*\* \"(.+?)\" — ", md):
        q = norm(m.group(1))
        if q in norm(corpus["CLASE14"]): ok += 1
        else: fallas += 1; print("  CITA NO LITERAL:", m.group(1)[:80])
    refs = set(re.findall(r"\[\^(\d+)\](?!:)", md)); defs = set(re.findall(r"^\[\^(\d+)\]:", md, re.M))
    for n in sorted(refs - defs, key=int): fallas += 1; print("  nota sin definición:", n)
    for n in sorted(defs - refs, key=int): fallas += 1; print("  nota sin referencia:", n)
    ok += len(refs & defs)
    for m in re.finditer(r"^\[\^\d+\]:.*?\"([^\"]{20,}?)\"", md, re.M):
        if re.search(r"[`/]|pág\.", m.group(1)): continue  # rutas y comentarios propios, no citas
        for parte in re.split(r"\[\.\.\.\]", m.group(1)):
            q = norm(parte)
            if len(q) < 12: continue
            if q in todo: ok += 1
            else: fallas += 1; print("  CITA DE NOTA NO ENCONTRADA:", q[:90])
    nums = set(re.findall(r"(?<![\w.,])\d{3,}(?![\w])", md))
    sin = [n for n in sorted(nums) if n not in todo and n not in verif]
    print("  números de 3+ cifras que no están en las fuentes ni en verif_02.py:", sin if sin else "ninguno")
print(f"\n{ok} OK, {fallas} fallas")
sys.exit(1 if fallas else 0)
