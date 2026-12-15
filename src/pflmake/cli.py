import argparse
from pathlib import Path
import sys

from pflmake.answers import resolve_answers
import pflmake.console as console
from pflmake.errors import PflmakeError
from pflmake.inputs.folder import load_texts, validate_class_dir
from pflmake.document.render import portfolio_output_path, render_document
from pflmake.document.template import find_placeholders, load_template
from pflmake.inputs.works import build_works, scan_works


def parse_arguments() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        "pflmake",
        description="Build a portfolio (DOCX) from a Word template and a class folder "
        "containing images, intro.txt, conclusion.txt and, optionally, references.txt.",
    )

    parser.add_argument("class_directory", type=Path, help="Path to the class folder")
    parser.add_argument(
        "-t",
        "--template",
        type=Path,
        default=None,
        help="Path to the portfolio template",
    )
    parser.add_argument(
        "-a",
        "--ask",
        action="store_true",
        help="Prompt for every template placeholder "
        "(default only when config.yaml is missing or incomplete)",
    )

    return parser.parse_args()


def main() -> None:
    args = parse_arguments()

    try:
        class_dir = validate_class_dir(args.class_directory)
        template = load_template(args.template, class_dir)

        context = load_texts(class_dir)
        placeholders = find_placeholders(template)
        context |= resolve_answers(class_dir, placeholders, ask_all=args.ask)

        context["works"] = build_works(template, scan_works(class_dir / "images"))

        output_path = portfolio_output_path(class_dir)
        render_document(template, context, output_path)
    except PflmakeError as error:
        console.error(str(error))
        sys.exit(1)
    except KeyboardInterrupt:
        sys.exit(130)

    console.success(f"Document successfully saved at path '{output_path}'")
