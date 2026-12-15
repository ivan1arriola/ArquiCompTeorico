#!/usr/bin/env python3
"""Construye el sitio estático desde las fuentes Markdown del repositorio."""
from __future__ import annotations

import json
import os
import re
import shutil
import subprocess
from pathlib import Path
from typing import Any

from content import (
    extract_status,
    extract_title,
    parse_chapter_order,
    parse_problems,
    parse_questions,
    strip_markdown,
)

ROOT = Path(__file__).resolve().parents[2]
REPO = "ivan1arriola/ArquiCompTeorico"
RESOURCE_DIRS = {
    "figuras", "tablas", "ilustraciones", "diagramas",
    "maquinas_de_estado", "circuitos", "codigo", "verificaciones",
}
TOPIC_FILES = [f"T{number:02d}.md" for number in range(1, 11)]
PROBLEM_FILES = [f"parte{number}.md" for number in range(5)]
EXPECTED_CHAPTERS = 20
EXPECTED_QUESTIONS = 145
EXPECTED_PROBLEMS = 6


def source_ref() -> str:
    """Resolve the branch used for source links in CI and local builds."""
    return os.environ.get("ARQUI_SOURCE_REF") or os.environ.get("GITHUB_HEAD_REF") or os.environ.get("GITHUB_REF_NAME") or "main"


def github_source_url(path: str, ref: str) -> str:
    return f"https://github.com/{REPO}/blob/{ref}/{path}"


def render_markdown(markdown: str, source_path: Path | None = None) -> str:
    """Render Markdown with Pandoc, MathML and fenced-div support."""
    command = [
        "pandoc",
        "--from=markdown+fenced_divs+bracketed_spans+tex_math_dollars+pipe_tables",
        "--to=html5",
        "--mathml",
        "--wrap=none",
        "--highlight-style=pygments",
    ]
    if source_path is not None:
        command.extend(["--resource-path", str(source_path.parent)])
    result = subprocess.run(
        command,
        input=markdown,
        text=True,
        capture_output=True,
        check=False,
    )
    if result.returncode:
        raise RuntimeError(f"Pandoc no pudo convertir {source_path or 'Markdown'}: {result.stderr.strip()}")
    return result.stdout


def write_json(path: Path, value: Any) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(value, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def topic_titles_from_generated_bank(path: Path) -> list[str]:
    if not path.exists():
        return [f"Tema {number:02d}" for number in range(1, 11)]
    titles = re.findall(r"^## (.+?)\s*$", path.read_text(encoding="utf-8"), re.MULTILINE)
    if len(titles) != 10:
        return [f"Tema {number:02d}" for number in range(1, 11)]
    return titles


def copy_chapter_resources(source_dir: Path, output_dir: Path) -> None:
    for child in source_dir.iterdir():
        if child.is_dir() and child.name in RESOURCE_DIRS:
            shutil.copytree(child, output_dir / child.name, dirs_exist_ok=True)


def build_site(
    root: Path = ROOT,
    output: Path | None = None,
    expected_chapters: int | None = EXPECTED_CHAPTERS,
    expected_questions: int | None = EXPECTED_QUESTIONS,
    expected_problems: int | None = EXPECTED_PROBLEMS,
) -> dict[str, int]:
    """Generate HTML and JSON without editing any canonical Markdown source."""
    root = Path(root).resolve()
    site_dir = root / "sitio"
    output = Path(output or site_dir / "dist").resolve()
    if output.exists():
        shutil.rmtree(output)
    output.mkdir(parents=True)

    book_root_value = Path(os.environ.get("ARQUI_BOOK_ROOT", str(root)))
    if not book_root_value.is_absolute():
        book_root_value = root / book_root_value
    book_root = book_root_value.resolve()
    book_dir = book_root / "Material_Estudio_Libro"
    chapter_root = book_dir / "capitulos"
    presentation_rel, chapter_rel_paths = parse_chapter_order((book_dir / "orden.txt").read_text(encoding="utf-8"))
    if not presentation_rel:
        raise ValueError("orden.txt no identifica el documento 00_Presentacion.md.")
    if expected_chapters is not None and len(chapter_rel_paths) != expected_chapters:
        raise ValueError(f"Se esperaban {expected_chapters} capítulos y orden.txt contiene {len(chapter_rel_paths)}.")

    ref = source_ref()
    book_ref = os.environ.get("ARQUI_BOOK_REF") or ref
    content_root = output / "content"
    book_output = content_root / "book"
    presentation_path = chapter_root / presentation_rel
    if not presentation_path.is_file():
        raise FileNotFoundError(presentation_path)
    presentation_html = render_markdown(presentation_path.read_text(encoding="utf-8"), presentation_path)
    (book_output / "presentation.html").parent.mkdir(parents=True, exist_ok=True)
    (book_output / "presentation.html").write_text(presentation_html, encoding="utf-8")

    chapters: list[dict] = []
    search_index: list[dict] = []
    for relative in chapter_rel_paths:
        source = chapter_root / relative
        if not source.is_file():
            raise FileNotFoundError(source)
        markdown = source.read_text(encoding="utf-8")
        title = extract_title(markdown, source.parent.name.replace("_", " "))
        status, status_note = extract_status(markdown)
        html_relative = Path(relative).with_suffix(".html")
        html_path = book_output / html_relative
        html_path.parent.mkdir(parents=True, exist_ok=True)
        html_path.write_text(render_markdown(markdown, source), encoding="utf-8")
        copy_chapter_resources(source.parent, html_path.parent)
        chapter_id_match = re.search(r"\{#([^}]+)\}", markdown.splitlines()[0] if markdown.splitlines() else "")
        chapter_id = chapter_id_match.group(1) if chapter_id_match else f"cap-{len(chapters) + 1:02d}"
        source_path = f"Material_Estudio_Libro/capitulos/{relative}"
        chapter = {
            "id": chapter_id,
            "title": title,
            "status": status,
            "status_note": status_note,
            "html": f"content/book/{html_relative.as_posix()}",
            "source": source_path,
            "source_url": github_source_url(source_path, book_ref),
        }
        chapters.append(chapter)
        search_index.append({
            "id": chapter_id,
            "type": "chapter",
            "title": title,
            "text": strip_markdown(markdown),
            "href": f"#/libro/{chapter_id}",
        })

    question_dir = root / "Material_Estudio_Preguntas" / "fuentes"
    topic_titles = topic_titles_from_generated_bank(question_dir / "banco_preguntas_teoricas.md")
    topic_sources = []
    for number, filename in enumerate(TOPIC_FILES, start=1):
        path = question_dir / "temas" / filename
        if not path.is_file():
            raise FileNotFoundError(path)
        topic_sources.append((number, topic_titles[number - 1], path.read_text(encoding="utf-8")))
    questions = parse_questions(topic_sources)
    if expected_questions is not None and len(questions) != expected_questions:
        raise ValueError(f"Se esperaban {expected_questions} preguntas y se extrajeron {len(questions)}.")

    for question in questions:
        question["question_html"] = render_markdown(question.pop("question_markdown"))
        question["answer_html"] = render_markdown(question.pop("answer_markdown"))
        question["source"] = f"Material_Estudio_Preguntas/fuentes/temas/T{question['topic_number']:02d}.md"
        question["source_url"] = github_source_url(question["source"], ref)
        search_index.append({
            "id": question["id"],
            "type": "question",
            "title": f"{question['topic']} · {question['kind_label']} {question['exam']} · Pregunta {question['question_number']}",
            "text": strip_markdown(question["question_html"] + " " + question["answer_html"]),
            "href": f"#/tarjetas?q={question['id']}",
        })

    problem_dir = root / "Material_Estudio_Problemas" / "fuentes"
    problem_sources: list[tuple[str, str]] = []
    for filename in PROBLEM_FILES:
        path = problem_dir / filename
        if not path.is_file():
            raise FileNotFoundError(path)
        problem_sources.append((filename, path.read_text(encoding="utf-8")))
    problems = parse_problems(problem_sources)
    if expected_problems is not None and len(problems) != expected_problems:
        raise ValueError(f"Se esperaban {expected_problems} problemas y se extrajeron {len(problems)}.")

    for filename, markdown in problem_sources:
        html = render_markdown(markdown, problem_dir / filename)
        target = content_root / "problems" / filename.replace(".md", ".html")
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(html, encoding="utf-8")
    for problem in problems:
        problem["html"] = f"content/problems/{problem['part'].replace('.md', '.html')}#{problem['anchor']}"
        problem["source"] = f"Material_Estudio_Problemas/fuentes/{problem['part']}"
        problem["source_url"] = github_source_url(problem["source"], ref)
        search_index.append({
            "id": problem["id"],
            "type": "problem",
            "title": f"{problem['title']} · Examen {problem['exam']}",
            "text": problem["title"],
            "href": f"#/ejercicios/{problem['id']}",
        })

    write_json(output / "data" / "chapters.json", chapters)
    write_json(output / "data" / "questions.json", questions)
    write_json(output / "data" / "problems.json", problems)
    write_json(output / "data" / "search-index.json", search_index)
    (output / "content" / "book" / "presentation.html").write_text(presentation_html, encoding="utf-8")

    if not (site_dir / "index.html").is_file():
        raise FileNotFoundError(site_dir / "index.html")
    for static_name in ("index.html", "manifest.webmanifest", "service-worker.js", "assets", "paginas"):
        source = site_dir / static_name
        if source.is_dir():
            shutil.copytree(source, output / static_name, dirs_exist_ok=True)
        elif source.is_file():
            shutil.copy2(source, output / static_name)
    (output / ".nojekyll").touch()

    precache = ["./", "./index.html", "./manifest.webmanifest", "./service-worker.js"]
    for path in (output / "assets").rglob("*"):
        if path.is_file():
            precache.append("./" + path.relative_to(output).as_posix())
    for folder in (output / "data", output / "content", output / "paginas"):
        for path in folder.rglob("*"):
            if path.is_file() and path.suffix in {".json", ".html"}:
                precache.append("./" + path.relative_to(output).as_posix())
    write_json(output / "precache-manifest.json", sorted(set(precache)))

    return {
        "chapters": len(chapters),
        "questions": len(questions),
        "problems": len(problems),
        "search_entries": len(search_index),
    }


if __name__ == "__main__":
    counts = build_site()
    print(
        "Sitio generado: "
        f"{counts['chapters']} capítulos, {counts['questions']} preguntas, "
        f"{counts['problems']} problemas y {counts['search_entries']} entradas de búsqueda."
    )
