import argparse
from docxtpl import DocxTemplate
from pathlib import Path
from pflmake.render import render_document, prepare_output_path
from pflmake.text import load_paragraphs
from pflmake.works import scan_works, build_works
from platformdirs import user_config_path
import re
import sys


def resolve_template_path(explicit: Path | None, class_dir: Path) -> Path:
    if explicit is not None:
        if not explicit.is_file():
            sys.exit(f"Error: Template file not found at '{explicit}'.")
        if explicit.suffix.lower() != ".docx":
            sys.exit(f"Error: '{explicit}' must be a .docx file.")
        return explicit

    inside_class_dir = class_dir / "template.docx"
    if inside_class_dir.is_file():
        return inside_class_dir

    default = (
        user_config_path("pflmake", appauthor=False, roaming=True) / "template.docx"
    )
    if default.is_file():
        return default

    sys.exit(
        f"Error: No template found. Checked:\n"
        f"  - {inside_class_dir}\n"
        f"  - {default}\n"
        f"Pass a .docx path with --template."
    )


def ask_template_variables(variables: list[str]) -> dict[str, str]:
    answers = {}
    for v in variables:
        while True:
            value = input(f"Enter the value for '{v}': ").strip()
            if value:
                answers[v] = value
                break
    return answers


def main() -> None:
    parser = argparse.ArgumentParser(
        "pflmake",
        description="Build a portfolio (DOCX) from a Word template and a class folder containing images, intro.txt, conclusion.txt and, optionally, references.txt.",
    )
    parser.add_argument("class_directory", type=Path, help="Path to the class folder")
    parser.add_argument(
        "-t",
        "--template",
        default=None,
        type=Path,
        help="Path to the portfolio template",
    )
    args = parser.parse_args()

    class_dir = args.class_directory
    if not class_dir.is_dir():
        sys.exit(f"Error: '{class_dir}' is not a directory")

    template = DocxTemplate(resolve_template_path(args.template, class_dir))

    intro = load_paragraphs(class_dir / "intro.txt", required=True)
    conclusion = load_paragraphs(class_dir / "conclusion.txt", required=True)
    references = load_paragraphs(class_dir / "references.txt", required=False)

    reserved_context = {
        "intro": intro,
        "conclusion": conclusion,
        "references": references,
        "works": [],
    }

    user_context = ask_template_variables(
        sorted(template.get_undeclared_template_variables(context=reserved_context))
    )

    context = user_context | reserved_context

    works = scan_works(class_dir / "images")
    context["works"] = build_works(template, works)

    file_name = re.sub(r"[-\s]+", "_", class_dir.name) + "_portfolio.docx"

    output_path = prepare_output_path(class_dir, file_name)
    render_document(template, context, output_path)

    print(f"Document successfully saved at path '{output_path}'")
