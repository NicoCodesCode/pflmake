from pathlib import Path

from pflmake.errors import PflmakeError
from pflmake.inputs.text import load_paragraphs


def validate_class_dir(path: Path) -> Path:
    if not path.is_dir():
        raise PflmakeError(f"Error: '{path}' is not a directory")
    return path


def load_texts(class_dir: Path) -> dict[str, list[str]]:
    return {
        "intro": load_paragraphs(class_dir / "intro.txt", required=True),
        "conclusion": load_paragraphs(class_dir / "conclusion.txt", required=True),
        "references": load_paragraphs(class_dir / "references.txt", required=False),
    }
