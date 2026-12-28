#!/usr/bin/env python3
"""Auditoría mecánica de la extracción; no sustituye el cotejo visual."""
import json
from pathlib import Path
import re
import hashlib
import pymupdf as fitz

root = Path(__file__).resolve().parents[2]
caps = root / "Material_Estudio_Libro" / "capitulos"
summary = []
for manifest in sorted(caps.glob("*/fuentes.json")):
    folder = manifest.parent
    m = json.loads(manifest.read_text())
    md = (folder / "capitulo.md").read_text()
    audit = json.loads((folder / "verificaciones/extraccion.json").read_text())
    assert m["estado"] == "base_convertida_pendiente_cotejo"
    assert m["version_extraccion"] == 2
    expected = []
    for src in m["fuentes"]:
        p = root / src["ruta"]
        data = p.read_bytes()
        assert hashlib.sha1(f"blob {len(data)}\0".encode() + data).hexdigest() == src["blob_sha"]
        with fitz.open(p) as doc:
            expected.extend((src["ruta"], pg.number + 1, pg.get_text(sort=True)) for pg in doc)
    assert [(a["fuente"], a["pagina_pdf"], a["texto_original"]) for a in audit] == expected
    assert len(re.findall(r"^### Página PDF \d+", md, re.M)) == len(expected)
    for a in audit:
        assert (folder / a["referencia_visual"]).is_file()
        assert a["referencia_visual"] in md
        for res in a["recursos"]:
            assert (folder / res["archivo"]).is_file()
            assert res["archivo"] in md
    summary.append({"capitulo": m["id"], "paginas": len(audit), "tablas": sum(r["tipo"] == "tabla" for a in audit for r in a["recursos"]), "candidatos_visuales": sum(r["tipo"] == "candidato_visual" for a in audit for r in a["recursos"]), "alertas": sum(len(a["alertas"]) for a in audit), "cotejo_visual": "pendiente"})
assert len(summary) == 20
out = {"capitulos": summary, "total_paginas": sum(c["paginas"] for c in summary), "total_tablas": sum(c["tablas"] for c in summary), "total_candidatos_visuales": sum(c["candidatos_visuales"] for c in summary), "total_alertas": sum(c["alertas"] for c in summary), "alcance": "Integridad de fuentes, recuento de páginas, texto bruto recuperable, referencias existentes. No certifica tablas, fórmulas, diagramas ni semántica."}
(root / "Material_Estudio_Libro" / "auditoria_extraccion.json").write_text(json.dumps(out, ensure_ascii=False, indent=2) + "\n")
print(json.dumps(out, ensure_ascii=False, indent=2))
