from pathlib import Path
from docxtpl import DocxTemplate
from platformdirs import user_config_path

from pflmake.errors import PflmakeError

TEMPLATE_FILE_NAME = "template.docx"

# Names filled from the class folder
RESERVED_NAMES = ("intro", "conclusion", "references", "works")


def resolve_template_path(explicit: Path | None, class_dir: Path) -> Path:
    if explicit is not None:
        if not explicit.is_file():
            raise PflmakeError(f"Error: Template file not found at '{explicit}'.")
        if explicit.suffix.lower() != ".docx":
            raise PflmakeError(f"Error: '{explicit}' must be a .docx file.")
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
        "Error: No template found. Checked:\n"
        f"  - {in_class_dir}\n"
        f"  - {default}\n"
        "Pass a .docx path with --template."
    )


def load_template(explicit: Path | None, class_dir: Path) -> DocxTemplate:
    return DocxTemplate(resolve_template_path(explicit, class_dir))


def find_placeholders(template: DocxTemplate) -> list[str]:
    """Names the template uses that must be answered by the user."""
    reserved = dict.fromkeys(RESERVED_NAMES)
    return sorted(template.get_undeclared_template_variables(context=reserved))
