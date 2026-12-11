from pathlib import Path
from platformdirs import user_config_path
import sys


def list_sorted_directory(directory: Path) -> list[Path]:
    return sorted(p for p in directory.iterdir())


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
