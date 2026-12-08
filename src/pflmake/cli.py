from docxtpl import DocxTemplate
from pathlib import Path
from pflmake.render import render_document, prepare_output_path
from pflmake.text import load_paragraphs
from pflmake.works import scan_works, build_works
import re


def main() -> None:
    doc = DocxTemplate("template.docx")
    class_dir = Path("C:/Users/nico/Documents/test")

    intro = load_paragraphs(class_dir / "intro.txt", required=True)
    conclusion = load_paragraphs(class_dir / "conclusion.txt", required=True)
    references = load_paragraphs(class_dir / "references.txt", required=False)

    works = scan_works(class_dir / "images")
    built_works = build_works(doc, works)

    context = {
        "materia": "Cálculo Diferencial",
        "catedrático": "Dr. Manuel A. Zúñiga Castillo",
        "fecha": "23 de noviembre del 2026",
        "intro": intro,
        "conclusion": conclusion,
        "references": references,
        "works": built_works,
    }

    file_name = re.sub(r"[-\s]+", "_", class_dir.name) + "_portfolio.docx"

    render_document(doc, context, prepare_output_path(class_dir, file_name))
