#!/usr/bin/env python3
"""Conversión preliminar, no certificada, de las Notas originales a Markdown.

Conserva los PDF originales. No hace OCR ni sobrescribe capítulos existentes.
Extrae texto por bloques, tablas CSV/Markdown y candidatos visuales con página
y coordenadas. La revisión humana de fórmulas, orden y figuras es obligatoria.
"""
import argparse
import csv
import hashlib
import json
from pathlib import Path
import re
import shutil
import tempfile
import subprocess
from collections import Counter

ROOT = Path(__file__).resolve().parents[2]
CAPS = ROOT / "Material_Estudio_Libro" / "capitulos"
MARKER = "<!-- BASE_NOTA_PENDIENTE -->"
BASE_AUTOMATICA = "a5af91f3b817f7a01005b803da0874103ba3ef5f"


def git_blob_sha(path):
    data = path.read_bytes()
    return hashlib.sha1(f"blob {len(data)}\0".encode() + data).hexdigest()


def esc_cell(value):
    return str(value or "").replace("|", r"\|").replace("\n", "<br>")


def markdown_table(rows):
    if not rows or not rows[0]:
        return ""
    width = len(rows[0])
    if any(len(row) != width for row in rows):
        raise ValueError("Tabla irregular: cotejar página")
    # No se inventa una cabecera semántica: la primera fila se conserva como tal.
    lines = ["| " + " | ".join(map(esc_cell, row)) + " |" for row in rows]
    lines.insert(1, "| " + " | ".join(["---"] * width) + " |")
    return "\n".join(lines)


def crop(page, rect, out):
    page.get_pixmap(matrix=fitz.Matrix(2, 2), clip=rect, alpha=False).save(str(out))


def es_tabla(rows, rect, page):
    if not rows or len(rows) < 2 or len(rows[0]) < 2:
        return False
    vals = [str(v).strip() for row in rows for v in row if v and str(v).strip()]
    total = sum(len(row) for row in rows)
    if len(vals) < 4 or len(vals) / total < 0.30:
        return False
    if rect.get_area() > 0.60 * page.rect.get_area():
        return False
    if any(len(v) > 220 for v in vals):
        return False
    if len(vals) >= 6 and len(set(vals)) == 1:
        return False
    return True


def convert(folder, meta, regenerar=False):
    target = folder / "capitulo.md"
    initial = target.read_text(encoding="utf-8")
    prev_resources = []
    if regenerar:
        # Solo sustituir la extracción automática original, jamás trabajo posterior.
        if meta["estado"] != "base_convertida_pendiente_cotejo":
            raise ValueError(f"Estado protegido: {folder}")
        rel = target.relative_to(ROOT).as_posix()
        original = subprocess.check_output(["git", "show", f"{BASE_AUTOMATICA}:{rel}"], cwd=ROOT).decode("utf-8")
        if initial != original:
            raise ValueError(f"Capítulo modificado después de extracción: {folder}")
        for entry in json.loads((folder / "verificaciones/extraccion.json").read_text()):
            prev_resources.extend(entry["recursos"])
        for res in prev_resources:
            p = folder / res["archivo"]
            if not p.is_file() or git_blob_sha(p) != subprocess.check_output(["git", "rev-parse", f"{BASE_AUTOMATICA}:{p.relative_to(ROOT).as_posix()}"], cwd=ROOT).decode().strip():
                raise ValueError(f"Recurso modificado: {p}")
    elif MARKER not in initial or meta["estado"] != "conversion_pendiente":
        print("OMITIDO (protegido):", folder.name)
        return
    for src in meta["fuentes"]:
        p = ROOT / src["ruta"]
        if not p.is_file() or git_blob_sha(p) != src["blob_sha"]:
            raise ValueError(f"Fuente ausente o modificada: {p}")
    title = initial.splitlines()[0]
    with tempfile.TemporaryDirectory(prefix="nota-v7-") as td:
        stage = Path(td)
        for d in ("tablas", "ilustraciones", "diagramas", "verificaciones"):
            (stage / d).mkdir()
        (stage / "verificaciones" / "paginas").mkdir()
        parts = [title, "", "::: pendiente", "**Base convertida automáticamente (segunda extracción); cotejo visual pendiente.** "
                 "No equivale a una transcripción certificada ni a un capítulo enriquecido.", ":::", ""]
        audit = []
        for n, src in enumerate(meta["fuentes"], 1):
            path = ROOT / src["ruta"]
            parts.extend([f"## Fuente {n}: {path.stem}", "",
                          f"Origen: {src['ruta']} (blob {src['blob_sha']}).", ""])
            with fitz.open(path) as doc:
                for page in doc:
                    pno = page.number + 1
                    tag = f"{meta['id']}-n{n:02d}-p{pno:03d}"
                    entry = {"fuente": src["ruta"], "pagina_pdf": pno, "recursos": [], "alertas": []}
                    parts.extend([f"### Página PDF {pno} {{#nota-{tag.lower()}}}", ""])
                    # La referencia visual completa no depende de la heurística de recorte.
                    refname = f"{tag}-pagina.jpg"
                    page.get_pixmap(matrix=fitz.Matrix(1.65, 1.65), alpha=False).save(str(stage / "verificaciones" / "paginas" / refname), jpg_quality=88)
                    entry["referencia_visual"] = "verificaciones/paginas/" + refname
                    entry["texto_original"] = page.get_text(sort=True)
                    if meta["id"] == "SUP":
                        parts.extend([f"![Diapositiva original, página PDF {pno}]({entry['referencia_visual']})", ""])
                    else:
                        parts.extend([f"[Referencia visual de la página original]({entry['referencia_visual']})", ""])
                    if not page.get_text().strip():
                        entry["alertas"].append("Página sin texto extraíble; revisión manual obligatoria")
                    items = []
                    table_rects = []
                    # Extraer tablas; conservar el texto bruto si la detección falla.
                    try:
                        for i, table in enumerate(page.find_tables().tables, 1):
                            rows = table.extract()
                            rect = fitz.Rect(table.bbox)
                            if not es_tabla(rows, rect, page):
                                entry["alertas"].append(f"Candidato a tabla rechazado {i}; conservar texto y referencia visual")
                                continue
                            md = markdown_table(rows)
                            if not md:
                                continue
                            name = f"{tag}-tabla-{i:02d}.csv"
                            with (stage / "tablas" / name).open("w", encoding="utf-8", newline="") as f:
                                csv.writer(f).writerows(rows)
                            rect = fitz.Rect(table.bbox)
                            table_rects.append(rect)
                            items.append((rect.y0, rect.x0, md + f"\n\n[Datos CSV](tablas/{name})"))
                            entry["recursos"].append({"tipo": "tabla", "archivo": "tablas/" + name, "bbox": list(rect)})
                    except Exception as e:
                        entry["alertas"].append(f"Detección de tablas incompleta: {e}")
                    # Bloques de texto. Los bloques parcialmente solapados se conservan
                    # para no perder texto exterior a una tabla.
                    for block in page.get_text("blocks", sort=True):
                        x0, y0, x1, y1, raw, _, kind = block
                        if kind != 0 or not raw.strip():
                            continue
                        rect = fitz.Rect(x0, y0, x1, y1)
                        # Nunca se descarta texto original por una tabla detectada.
                        # La duplicación se depura durante el cotejo, no por heurística.
                        items.append((y0, x0, raw.rstrip()))
                    # Imágenes y dibujos vectoriales: candidatos, sin inferir el tipo.
                    candidates = []
                    for info in page.get_image_info():
                        candidates.append(("ilustraciones", fitz.Rect(info["bbox"])))
                    try:
                        candidates.extend(("diagramas", fitz.Rect(b)) for b in page.cluster_drawings())
                    except Exception as e:
                        entry["alertas"].append(f"Dibujos vectoriales: {e}")
                    used = []
                    for i, (kind, rect) in enumerate(candidates, 1):
                        rect = rect & page.rect
                        if rect.width < 15 or rect.height < 15 or rect.is_empty:
                            continue
                        # No descartar dibujos por solapamiento con tablas.
                        if any((rect & u).get_area() >= 0.95 * rect.get_area()
                               and (rect & u).get_area() >= 0.95 * u.get_area() for u in used):
                            continue
                        used.append(rect)
                        name = f"{tag}-visual-{i:02d}.png"
                        rel = f"{kind}/{name}"
                        crop(page, rect, stage / rel)
                        items.append((rect.y0, rect.x0, f"![Recurso de la Nota, página PDF {pno}; pie pendiente de cotejo]({rel})"))
                        entry["recursos"].append({"tipo": "candidato_visual", "archivo": rel, "bbox": list(rect)})
                    for _, _, chunk in sorted(items, key=lambda item: (item[0], item[1])):
                        parts.extend([chunk, ""])
                    if not items:
                        parts.extend(["[Página sin contenido extraíble: cotejar el PDF original.]", ""])
                    audit.append(entry)
        (stage / "capitulo.md").write_text("\n".join(parts), encoding="utf-8")
        (stage / "verificaciones" / "extraccion.json").write_text(
            json.dumps(audit, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        # No escribir si otro agente ya modificó el archivo.
        if target.read_text(encoding="utf-8") != initial:
            raise RuntimeError(f"Capítulo modificado durante la conversión: {target}")
        old_paths = {res["archivo"] for res in prev_resources}
        if regenerar:
            old_paths.add("verificaciones/extraccion.json")
        files = [f for d in ("tablas", "ilustraciones", "diagramas", "verificaciones") for f in (stage / d).rglob("*") if f.is_file()]
        for f in files:
            rel = f.relative_to(stage).as_posix()
            if (folder / rel).exists() and rel not in old_paths:
                raise FileExistsError(folder / rel)
        for rel in old_paths:
            (folder / rel).unlink()
        for f in files:
            dest = folder / f.relative_to(stage)
            dest.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(f, dest)
        shutil.copy2(stage / "capitulo.md", target)
        meta["estado"] = "base_convertida_pendiente_cotejo"
        meta["version_extraccion"] = 2
        (folder / "fuentes.json").write_text(json.dumps(meta, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        print(f"CONVERTIDO (sin cotejo): {folder.name}, {len(audit)} páginas")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--capitulo", help="ID oficial, por ejemplo 15, X86, SUP")
    parser.add_argument("--solo-plan", action="store_true")
    parser.add_argument("--regenerar-base-automatica", action="store_true")
    args = parser.parse_args()
    manifests = sorted(CAPS.glob("*/fuentes.json"))
    selected = []
    for p in manifests:
        meta = json.loads(p.read_text(encoding="utf-8"))
        if not args.capitulo or meta["id"] == args.capitulo.upper():
            selected.append((p.parent, meta))
    if not selected:
        parser.error("No hay capítulos coincidentes")
    if args.solo_plan:
        for folder, meta in selected:
            print(folder.name, meta["estado"])
            for src in meta["fuentes"]:
                print("  ", src["ruta"])
        return
    global fitz
    import pymupdf as fitz
    for folder, meta in selected:
        convert(folder, meta, args.regenerar_base_automatica)


if __name__ == "__main__":
    main()
