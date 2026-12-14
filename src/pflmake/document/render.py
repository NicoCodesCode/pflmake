from docxtpl import DocxTemplate
from pathlib import Path
import re
from typing import Any

from pflmake.errors import PflmakeError


def prepare_output_path(directory: Path, file_name: str) -> Path:
    output_dir = directory / "output"
    output_dir.mkdir(exist_ok=True)
    return output_dir / file_name


def render_document(tpl: DocxTemplate, context: dict[str, Any], output: Path) -> None:
    tpl.render(context)

    try:
        tpl.save(output)
    except PermissionError as error:
        raise PflmakeError(
            f"Error: Could not save '{output}'. Close the file if it is open and run again."
        ) from error


def portfolio_output_path(class_dir: Path) -> Path:
    name = re.sub(r"[-\s]+", "_", class_dir.name) + "_portfolio.docx"
    return prepare_output_path(class_dir, name)
