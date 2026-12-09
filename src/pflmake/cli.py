import argparse
from docxtpl import DocxTemplate
from pathlib import Path
from pflmake.render import render_document, prepare_output_path
from pflmake.text import load_paragraphs
from pflmake.works import scan_works, build_works
import re
import sys


def main() -> None:
    parser = argparse.ArgumentParser(
        "pflmake",
        description="Build a portfolio (DOCX) from a Word template and a class folder containing images, intro.txt, conclusion.txt and, optionally, references.txt.",
    )
    parser.add_argument("class_directory", type=Path, help="Path to the class folder")
    args = parser.parse_args()

    class_dir = args.class_directory
    if not class_dir.is_dir():
        sys.exit(f"Error: '{class_dir}' is not a directory")
    
    doc = DocxTemplate("template.docx")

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
