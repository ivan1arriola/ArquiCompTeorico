#!/usr/bin/env bash
# Arma el banco de preguntas teóricas: temas/*.md -> cuerpo ordenado -> PDF (ReportLab).
# Uso: Herramientas/preguntas/construir.sh   (desde la raíz del repo; requiere reportlab y fonttools)
set -euo pipefail
D=Material_Estudio_Preguntas
python3 Herramientas/preguntas/armar_md.py $D/fuentes/temas $D/fuentes/banco_preguntas_teoricas.md
python3 Herramientas/preguntas/armar_pdf.py $D/fuentes/intro.md $D/fuentes/banco_preguntas_teoricas.md $D/Banco_Preguntas_Teoricas_Examenes.pdf
