"""Lectura y extracción de las fuentes canónicas del material de estudio."""
from __future__ import annotations

import re
import unicodedata
from pathlib import Path
from typing import Iterable


CHAPTER_HEADING = re.compile(r"^#\s+(.+?)\s*$", re.MULTILINE)
QUESTION_HEADING = re.compile(r"^### (Examen|Parcial|Práctico|Taller) (.+?) · Pregunta (.+?)\s*$", re.MULTILINE)
KIND_IDS = {"Examen": "examen", "Parcial": "parcial", "Práctico": "practico", "Taller": "taller"}
NEW_COURSE_START = (2024, 8)  # el curso nuevo empezó en agosto de 2024


def course_of(label: str) -> str | None:
    """Clasifica una evaluación en curso 'nuevo' (desde agosto 2024) o 'viejo' según su fecha."""
    if "vigente" in label.lower():
        return "nuevo"
    match = re.search(r"(?:\d{1,2}/)?(\d{1,2})/(\d{4})", label)
    if match:
        key = (int(match.group(2)), int(match.group(1)))
    else:
        year = re.search(r"\b(20\d{2})\b", label)
        if not year:
            return None
        key = (int(year.group(1)), 12)
    return "nuevo" if key >= NEW_COURSE_START else "viejo"
QUESTION_MARKER = re.compile(r"^\*\*Pregunta\.\*\*\s*", re.MULTILINE)
ANSWER_MARKER = re.compile(r"^\*\*Respuesta(?P<label>.*?)\.\*\*\s*", re.MULTILINE)
PROBLEM_HEADING = re.compile(r"^## Problema\s+(\d+)\s*:\s*(.+?)\s*$", re.MULTILINE)
EXAM_HEADING = re.compile(r"^# Examen(?: del)?\s+(\d{2}/\d{2}/\d{4})\s*$", re.MULTILINE)


def slugify(value: str) -> str:
    """Return a stable, URL-safe identifier for Spanish headings."""
    normalized = unicodedata.normalize("NFKD", value)
    ascii_text = "".join(char for char in normalized if not unicodedata.combining(char))
    return re.sub(r"-+", "-", re.sub(r"[^a-z0-9]+", "-", ascii_text.lower())).strip("-")


def parse_chapter_order(order_text: str) -> tuple[str | None, list[str]]:
    """Separate the presentation file from the ordered list of 20 chapters."""
    entries = [
        line.strip()
        for line in order_text.splitlines()
        if line.strip() and not line.lstrip().startswith("#")
    ]
    presentation = next((item for item in entries if "00_Presentacion" in item), None)
    chapters = [item for item in entries if item != presentation]
    return presentation, chapters


def extract_title(markdown: str, fallback: str) -> str:
    match = CHAPTER_HEADING.search(markdown)
    if not match:
        return fallback
    title = re.sub(r"\s*\{#[^}]+\}\s*$", "", match.group(1)).strip()
    return title


def extract_status(markdown: str) -> tuple[str, str]:
    """Return the first editorial status block, without inventing validation."""
    match = re.search(r"^:::\s+([\w-]+)\s*\n(.*?)\n:::", markdown[:1800], re.MULTILINE | re.DOTALL)
    if not match:
        return "sin-estado", ""
    return match.group(1), match.group(2).strip()


def parse_questions(topic_sources: Iterable[tuple[int, str, str]]) -> list[dict]:
    """Parse T01–T10 question blocks and preserve each answer's editorial label."""
    questions: list[dict] = []
    for topic_number, topic_title, source in topic_sources:
        headings = list(QUESTION_HEADING.finditer(source))
        for index, heading in enumerate(headings, start=1):
            block_end = headings[index].start() if index < len(headings) else len(source)
            block = source[heading.end():block_end].strip()
            question_marker = QUESTION_MARKER.search(block)
            answer_marker = ANSWER_MARKER.search(block)
            if not question_marker:
                raise ValueError(f"La pregunta {heading.group(2)} · {heading.group(3)} del tema {topic_number} no contiene el marcador Pregunta.")
            if not answer_marker:
                raise ValueError(f"La pregunta {heading.group(2)} · {heading.group(3)} del tema {topic_number} está sin respuesta.")
            if answer_marker.start() < question_marker.end():
                raise ValueError(f"La respuesta aparece antes de la pregunta en el tema {topic_number}.")

            question_markdown = block[question_marker.end():answer_marker.start()].strip()
            answer_markdown = block[answer_marker.end():].strip()
            if not question_markdown or not answer_markdown:
                raise ValueError(f"Pregunta o respuesta vacía en el tema {topic_number}, {heading.group(1)} {heading.group(2)}.")

            answer_label = answer_marker.group("label").strip().rstrip(".").strip()
            if answer_label.startswith("(") and answer_label.endswith(")"):
                answer_label = answer_label[1:-1].strip()
            if not answer_label:
                answer_label = "respuesta sin etiqueta adicional"

            questions.append({
                "id": f"q-{topic_number:02d}-{index:03d}",
                "topic_number": topic_number,
                "topic": topic_title,
                "kind": KIND_IDS[heading.group(1)],
                "kind_label": heading.group(1),
                "course": course_of(heading.group(2)),
                "exam": heading.group(2).strip(),
                "question_number": heading.group(3).strip(),
                "question_markdown": question_markdown,
                "answer_markdown": answer_markdown,
                "answer_label": answer_label,
            })
    return questions


def parse_problems(problem_sources: Iterable[tuple[str, str]]) -> list[dict]:
    """Index problem headings while carrying an exam date across split files."""
    problems: list[dict] = []
    current_exam: str | None = None
    for filename, source in problem_sources:
        exam_matches = list(EXAM_HEADING.finditer(source))
        headings = list(PROBLEM_HEADING.finditer(source))
        for index, heading in enumerate(headings):
            previous_exam = [match for match in exam_matches if match.start() < heading.start()]
            if previous_exam:
                current_exam = previous_exam[-1].group(1)
            if current_exam is None:
                raise ValueError(f"No se pudo determinar el examen del problema en {filename}: {heading.group(0)}")
            title = heading.group(2).strip()
            number = heading.group(1)
            problems.append({
                "id": f"problem-{len(problems) + 1:02d}",
                "number": number,
                "title": title,
                "exam": current_exam,
                "part": filename,
                "anchor": slugify(f"Problema {number} {title}"),
            })
    return problems


def strip_markdown(markdown: str) -> str:
    """Create a compact search string while leaving the original source untouched."""
    text = re.sub(r"```.*?```", " ", markdown, flags=re.DOTALL)
    text = re.sub(r"!\[[^]]*\]\([^)]*\)", " ", text)
    text = re.sub(r"\[([^]]+)\]\([^)]*\)", r"\1", text)
    text = re.sub(r"<[^>]+>", " ", text)
    text = re.sub(r"[`*_>#|]", " ", text)
    return re.sub(r"\s+", " ", text).strip()
