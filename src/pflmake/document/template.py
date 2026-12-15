from pathlib import Path

from docxtpl import DocxTemplate
from jinja2 import TemplateSyntaxError
from platformdirs import user_config_path

from pflmake.errors import PflmakeError

TEMPLATE_FILE_NAME = "template.docx"

# Names filled from the class folder
RESERVED_NAMES = ("intro", "conclusion", "references", "works")


def resolve_template_path(explicit: Path | None, class_dir: Path) -> Path:
    if explicit is not None:
        if not explicit.is_file():
            raise PflmakeError(f"Template file not found at '{explicit}'.")
        if explicit.suffix.lower() != ".docx":
            raise PflmakeError(f"'{explicit}' must be a .docx file.")
        return explicit

    in_class_dir = class_dir / TEMPLATE_FILE_NAME
    if in_class_dir.is_file():
        return in_class_dir

    default = (
        user_config_path("pflmake", appauthor=False, roaming=True) / TEMPLATE_FILE_NAME
    )
    if default.is_file():
        return default

    raise PflmakeError(
        f"No template found. Pass a .docx path with --template.\nChecked:\n- {in_class_dir}\n- {default}"
    )


def load_template(explicit: Path | None, class_dir: Path) -> DocxTemplate:
    return DocxTemplate(resolve_template_path(explicit, class_dir))


def build_template_syntax_error(exception_message: str) -> PflmakeError:
    return PflmakeError(
        f"The template has a mistake: {exception_message}\n"
        "Check that:\n"
        "- every 'for' and 'if' has exactly one closing 'endfor' or 'endif', with no extra ones\n"
        "- each of those lines sits alone in its own paragraph\n"
        "- every placeholder has both '{{' and '}}'"
    )


def find_placeholders(template: DocxTemplate) -> list[str]:
    """Names the template uses that must be answered by the user."""
    reserved = dict.fromkeys(RESERVED_NAMES)
    try:
        return sorted(template.get_undeclared_template_variables(context=reserved))
    except TemplateSyntaxError as error:
        raise build_template_syntax_error(error.message) from error
