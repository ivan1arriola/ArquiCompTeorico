import json
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from build_site import build_site


class BuildSiteTests(unittest.TestCase):
    def test_build_generates_static_content_and_preserves_source_structure(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            chapter_root = root / "Material_Estudio_Libro" / "capitulos"
            (chapter_root / "01_Intro").mkdir(parents=True)
            (chapter_root / "00_Presentacion.md").write_text("# Presentación\n\nIntroducción.", encoding="utf-8")
            (chapter_root / "01_Intro" / "capitulo.md").write_text(
                "# Capítulo 01 · Prueba {#cap-01}\n\n::: pendiente\nCotejo pendiente.\n:::\n\nTexto con fórmula $2^8$.",
                encoding="utf-8",
            )
            (root / "Material_Estudio_Libro" / "orden.txt").write_text(
                "00_Presentacion.md\n01_Intro/capitulo.md\n", encoding="utf-8"
            )

            question_dir = root / "Material_Estudio_Preguntas" / "fuentes"
            (question_dir / "temas").mkdir(parents=True)
            (question_dir / "banco_preguntas_teoricas.md").write_text(
                "\n".join(f"## Tema {number}" for number in range(1, 11)), encoding="utf-8"
            )
            for number in range(1, 11):
                content = ""
                if number == 1:
                    content = (
                        "### Examen 22/02/2013 · Pregunta 1\n"
                        "**Pregunta.** ¿Cuánto vale un byte?\n\n"
                        "**Respuesta (solución oficial).** Ocho bits.\n"
                    )
                (question_dir / "temas" / f"T{number:02d}.md").write_text(content, encoding="utf-8")

            problem_dir = root / "Material_Estudio_Problemas" / "fuentes"
            problem_dir.mkdir(parents=True)
            parts = {
                0: "# Cómo usar este documento\nSin problemas todavía.",
                1: "# Examen del 15/12/2025\n\n## Problema 1: ROM\nConsigna.",
                2: "## Problema 2: velocidad crucero\nConsigna.",
                3: "# Examen del 11/02/2026\n\n## Problema 1: receptor\nConsigna.\n\n## Problema 2: stack\nConsigna.",
                4: "# Examen del 23/07/2026\n\n## Problema 1: máquina expendedora\nConsigna.\n\n## Problema 2: memoria\nConsigna.",
            }
            for number, content in parts.items():
                (problem_dir / f"parte{number}.md").write_text(content, encoding="utf-8")

            site = root / "sitio"
            (site / "assets").mkdir(parents=True)
            (site / "index.html").write_text("<!doctype html><title>Test</title>", encoding="utf-8")
            (site / "manifest.webmanifest").write_text("{}", encoding="utf-8")
            (site / "service-worker.js").write_text("", encoding="utf-8")
            (site / "assets" / "app.js").write_text("// app", encoding="utf-8")

            output = root / "generated"
            counts = build_site(
                root=root,
                output=output,
                expected_chapters=1,
                expected_questions=1,
                expected_problems=6,
            )

            self.assertEqual(counts, {"chapters": 1, "questions": 1, "problems": 6, "search_entries": 8})
            chapters = json.loads((output / "data" / "chapters.json").read_text(encoding="utf-8"))
            questions = json.loads((output / "data" / "questions.json").read_text(encoding="utf-8"))
            problems = json.loads((output / "data" / "problems.json").read_text(encoding="utf-8"))
            self.assertEqual(chapters[0]["id"], "cap-01")
            self.assertEqual(chapters[0]["status"], "pendiente")
            self.assertIn("<math", (output / "content" / "book" / "01_Intro" / "capitulo.html").read_text(encoding="utf-8"))
            self.assertEqual(questions[0]["answer_label"], "solución oficial")
            self.assertEqual(problems[1]["exam"], "15/12/2025")
            self.assertTrue((output / "precache-manifest.json").is_file())
            self.assertTrue((output / ".nojekyll").is_file())


if __name__ == "__main__":
    unittest.main()
