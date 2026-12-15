from pathlib import Path
import re
from typing import Any

from docxtpl import DocxTemplate
from jinja2 import TemplateSyntaxError

from pflmake.errors import PflmakeError
from pflmake.document.template import build_template_syntax_error


def prepare_output_path(directory: Path, file_name: str) -> Path:
    output_dir = directory / "output"
    output_dir.mkdir(exist_ok=True)
    return output_dir / file_name


def render_document(tpl: DocxTemplate, context: dict[str, Any], output: Path) -> None:
    try:
        tpl.render(context)
        tpl.save(output)
    except PermissionError as error:
        raise PflmakeError(
            f"Could not save '{output}'. Close the file if it is open and run again."
        ) from error
    except TemplateSyntaxError as error:
        raise build_template_syntax_error(error.message) from error


def portfolio_output_path(class_dir: Path) -> Path:
    name = re.sub(r"[-\s]+", "_", class_dir.name) + "_portfolio.docx"
    return prepare_output_path(class_dir, name)
