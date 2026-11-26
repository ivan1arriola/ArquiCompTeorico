#!/usr/bin/env python3
"""Comprueba la edición de estudio del módulo 03: (1) las citas del docente son literales (están en una transcripción),
(2) las frases entre comillas de las notas al pie están en el PDF o la transcripción citada, (3) toda nota [^n] referida
tiene definición y viceversa, (4) los números de 3+ cifras y (5) las tiras binarias de 8+ bits de las ediciones aparecen
en las fuentes o en la verificación (verif_03.py, su salida o soluciones_c_03.c).
Salida: check_ediciones_03_salida.txt"""
import re, subprocess, pathlib, sys
AQUI = pathlib.Path(__file__).resolve().parent
R = AQUI.parents[2]
def norm(t): return re.sub(r"[^0-9a-záéíóúñü]+", " ", t.lower()).strip()
def pdf(p): return subprocess.run(["pdftotext", "-layout", str(p), "-"], capture_output=True, text=True).stdout
MC = R / "Material_Curso"
PA = MC / "Pruebas_anteriores"
T03 = MC / "Temario/03_Representacion_interna_de_datos"
transc = ""
for p in [MC / "OpenFING/Teorico_2022/2022_clase_03_representacion_interna_datos_1.md",
          MC / "OpenFING/Teorico_2022/2022_clase_04_representacion_interna_datos_2.md",
          MC / "OpenFING/Practico_2020/2020_practico_01_ej04.md",
          MC / "OpenFING/Practico_2020/2020_practico_01_ej10.md"]:
    transc += p.read_text(encoding="utf-8")
for p in (MC / "OpenFING/Teorico_2014").glob("2014_clase_0[345]_*.md"): transc += p.read_text(encoding="utf-8")
fuentes = "".join(pdf(f) for f in T03.glob("*.pdf"))
claves = ("PrimerParcialAC2026", "PrimerParcialAC2025", "PrimerParcialAC2024", "solParcial2023", "solPrimerParcial2022",
          "solParcial2020", "solParcial2016", "202602", "202502", "202412", "202312", "202302", "202212", "201712",
          "201702", "201507")
for f in PA.rglob("*.pdf"):
    if any(k in f.name for k in claves): fuentes += pdf(f)
fuentes += pdf(MC / "General/ObjetivosdeaprendizajeArquitectura2026.pdf")
todo = norm(transc + " " + fuentes)
plano = re.sub(r"\s+", "", transc + fuentes)
verif = "".join((AQUI / n).read_text(encoding="utf-8") for n in ("verif_03.py", "verif_03_salida.txt", "soluciones_c_03.c"))
verif_plano = re.sub(r"\s+", "", verif)
verif_norm = norm(verif)
# Excepciones revisadas a mano (falsos positivos del extractor de texto o del detector de tiras):
EXCEPCIONES = {
    "d 2 5 1 1 15": "Parcial 2023 pág. 4: 'd = 2^(5-1) - 1 = 15'; pdftotext pierde los superíndices",
    "modifica las operaciones y operadores que exigen interpretación de los datos": "Presentación P2: el texto está en una columna que pdftotext intercala con 'unsigned short/int/long'",
    "000000000000000001011100": "es '0000' (exponente de 4 bits) seguido de la fracción 00000000000001011100, que sí está en verif_03_salida.txt",
}
fallas = 0; ok = 0
for ed in ("aprender", "practicar"):
    md = (R / f"PDF/ediciones/03_Representacion_interna_de_datos/{ed}.md").read_text(encoding="utf-8")
    print(f"== {ed}.md ({len(md.split())} palabras)")
    for m in re.finditer(r"> \*\*El docente[^*]*:\*\* \"(.+?)\"", md):
        q = norm(m.group(1))
        if all(norm(p) in norm(transc) for p in re.split(r"\[\.\.\.\]|…", m.group(1)) if len(norm(p)) >= 8): ok += 1
        else: fallas += 1; print("  CITA NO LITERAL:", m.group(1)[:90])
    refs = set(re.findall(r"\[\^(\d+)\](?!:)", md)); defs = set(re.findall(r"^\[\^(\d+)\]:", md, re.M))
    for n in sorted(refs - defs, key=int): fallas += 1; print("  nota sin definición:", n)
    for n in sorted(defs - refs, key=int): fallas += 1; print("  nota sin referencia:", n)
    ok += len(refs & defs)
    for m in re.finditer(r"^\[\^\d+\]:.*?\"([^\"]{20,}?)\"", md, re.M):
        if re.search(r"[`/]|pág\.", m.group(1)): continue  # rutas y comentarios propios, no citas
        for parte in re.split(r"\[\.\.\.\]|…", m.group(1)):
            q = norm(parte)
            if len(q) < 12: continue
            if q in todo or q in verif_norm or q in EXCEPCIONES: ok += 1
            else: fallas += 1; print("  CITA DE NOTA NO ENCONTRADA:", q[:90])
    limpio = re.sub(r"\[\^\d+\]:?", " ", md)                       # llamadas y definiciones de notas
    limpio = re.sub(r"`[^`]*Anteriores-\d+[^`]*`|Anteriores-\d+", " ", limpio)  # rutas con fecha
    nums = set(re.findall(r"(?<![\w.,])\d{3,}(?![\w])", limpio))
    sin = [n for n in sorted(nums) if n not in todo and n not in verif]
    print("  números de 3+ cifras que no están en las fuentes ni en la verificación:", sin if sin else "ninguno")
    tiras = set(t.replace(" ", "") for t in re.findall(r"(?<![\w])[01]{4}(?: ?[01]{4}){1,}(?![\w…])|(?<![\w])[01]{8,}(?![\w…])", md))
    sin_t = [t for t in sorted(tiras) if t not in plano and t not in verif_plano and t not in EXCEPCIONES]
    if sin_t: fallas += len(sin_t); print("  TIRAS BINARIAS SIN RESPALDO:", sin_t)
    else: ok += len(tiras); print(f"  tiras binarias de 8+ bits: {len(tiras)}, todas con respaldo")
print(f"\n{ok} OK, {fallas} fallas")
sys.exit(1 if fallas else 0)
