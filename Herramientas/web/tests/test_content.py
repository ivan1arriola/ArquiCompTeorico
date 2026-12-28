import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from content import parse_chapter_order, parse_questions, parse_problems


class ChapterCatalogTests(unittest.TestCase):
    def test_presentation_is_separate_and_chapters_keep_course_order(self):
        order = """# Un capítulo por línea
00_Presentacion.md
01_Sistemas_de_Numeracion/capitulo.md
02_Codigos_y_Errores/capitulo.md
X86_Intel_8086/capitulo.md
"""
        presentation, chapters = parse_chapter_order(order)
        self.assertEqual(presentation, "00_Presentacion.md")
        self.assertEqual(
            chapters,
            [
                "01_Sistemas_de_Numeracion/capitulo.md",
                "02_Codigos_y_Errores/capitulo.md",
                "X86_Intel_8086/capitulo.md",
            ],
        )


class QuestionParsingTests(unittest.TestCase):
    def test_question_and_answer_are_separated_without_losing_answer_label(self):
        source = """### Examen 22/02/2013 · Pregunta 1
**Pregunta.** Defina una palabra de código.

**Respuesta (solución oficial).** Es una representación binaria concreta.

### Examen 07/2014 · Pregunta 2
**Pregunta.** ¿Qué distancia detecta un error?

**Respuesta (errata corregida).** La distancia debe ser al menos dos.
"""
        questions = parse_questions([(1, "Numeración", source)])
        self.assertEqual(len(questions), 2)
        self.assertEqual(questions[0]["exam"], "22/02/2013")
        self.assertEqual(questions[0]["question_number"], "1")
        self.assertEqual(questions[0]["question_markdown"], "Defina una palabra de código.")
        self.assertEqual(questions[0]["answer_markdown"], "Es una representación binaria concreta.")
        self.assertIn("solución oficial", questions[0]["answer_label"])
        self.assertIn("errata corregida", questions[1]["answer_label"])

    def test_incomplete_question_is_rejected_instead_of_silently_dropped(self):
        source = """### Examen 01/2020 · Pregunta 1
**Pregunta.** Pregunta sin respuesta.
"""
        with self.assertRaisesRegex(ValueError, "sin respuesta"):
            parse_questions([(1, "Tema", source)])


class ProblemParsingTests(unittest.TestCase):
    def test_kind_and_course_are_derived_from_the_heading(self):
        from content import course_of
        self.assertEqual(course_of("07/2024"), "viejo")
        self.assertEqual(course_of("12/2024"), "nuevo")
        self.assertEqual(course_of("29/07/2013"), "viejo")
        self.assertEqual(course_of("7 (curso vigente)"), "nuevo")
        source = """### Taller 9 (curso vigente) · Pregunta (a)
**Pregunta.** ¿Algo?

**Respuesta (propia).** Sí.
"""
        question = parse_questions([(8, "E/S", source)])[0]
        self.assertEqual((question["kind"], question["course"]), ("taller", "nuevo"))

    def test_exam_date_carries_forward_when_two_problems_share_split_source_files(self):
        files = [
            ("parte1.md", "# Examen del 15/12/2025\n\n## Problema 1: ROM\nConsigna."),
            ("parte2.md", "## Problema 2: velocidad crucero\nConsigna."),
            ("parte3.md", "# Examen del 11/02/2026\n\n## Problema 1: receptor de mensajes\nConsigna."),
        ]
        problems = parse_problems(files)
        self.assertEqual(len(problems), 3)
        self.assertEqual([p["exam"] for p in problems], ["15/12/2025", "15/12/2025", "11/02/2026"])
        self.assertEqual(problems[1]["anchor"], "problema-2-velocidad-crucero")


if __name__ == "__main__":
    unittest.main()
