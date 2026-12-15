from pathlib import Path
import re

import pflmake.console as console
from pflmake.errors import PflmakeError

def read_paragraphs(path: Path) -> list[str]:
    content = path.read_text(encoding="utf-8")
    paragraphs = re.split(r"\n\s*\n", content)
    return [" ".join(p.split()) for p in paragraphs if p.strip()]


def load_paragraphs(file: Path, required: bool) -> list[str]:
    if not file.is_file():
        if required:
            raise PflmakeError(f"Could not find file '{file}'.")
        return []

    paragraphs = read_paragraphs(file)

    if required and not paragraphs:
        console.warn(f"File '{file}' is empty.")

    return paragraphs
