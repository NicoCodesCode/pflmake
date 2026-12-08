from docxtpl import DocxTemplate, InlineImage
from docx.shared import Mm
from io import BytesIO
import os
from pathlib import Path
from PIL import Image, ImageOps
import re
import sys
from typing import Any

MAX_WIDTH = 140
MAX_HEIGHT = 170
IMAGE_EXTS = (".jpg", ".jpeg", ".png")
EXIF_ORIENTATION_TAG = 0x0112


def list_sorted_directory(directory: Path) -> list[Path]:
    return sorted(p for p in directory.iterdir())


def is_image_file(file: Path) -> bool:
    return file.suffix.lower() in IMAGE_EXTS


def get_image_paths(images_dir: Path) -> list[Path]:
    return [p for p in list_sorted_directory(images_dir) if is_image_file(p)]


def make_title(name: str) -> str:
    name = re.sub(r"^\d+[_\-\s]+", "", name)
    return re.sub(r"[_\-]+", " ", name).strip()


def prepare_inline_images(tpl: DocxTemplate, files: list[Path]) -> list[InlineImage]:
    images = []

    for p in files:
        with Image.open(p) as img:
            if img.getexif().get(EXIF_ORIENTATION_TAG, 1) == 1:
                w, h = img.size
                source = str(p)
            else:
                fmt = img.format
                upright = ImageOps.exif_transpose(img)
                w, h = upright.size
                source = BytesIO()
                upright.save(source, format=fmt, quality=95)
                upright.close()
                source.seek(0)

        scale = min(MAX_WIDTH / w, MAX_HEIGHT / h)
        images.append(InlineImage(tpl, source, Mm(w * scale), Mm(h * scale)))

    return images


def scan_works(images_dir: Path) -> list[tuple[str, list[Path]]]:
    dir_contents = list_sorted_directory(images_dir)

    works = []
    for c in dir_contents:
        if c.is_dir():
            images = get_image_paths(c)
            if not images:
                print(f"Warning: '{c}' directory did not contain any images and was skipped")
            else:
                works.append((make_title(c.name), images))
        elif is_image_file(c):
            works.append((make_title(c.stem), [c]))

    return works


def build_works(tpl: DocxTemplate, works: list[tuple[str, list[Path]]]) -> list[dict]:
    return [
        {"title": title, "images": prepare_inline_images(tpl, paths)}
        for title, paths in works
    ]


def read_paragraphs(path: Path) -> list[str]:
    content = path.read_text(encoding="utf-8")
    paragraphs = re.split(r"\n\s*\n", content)
    return [" ".join(p.split()) for p in paragraphs if p.strip()]


def load_paragraphs(file: Path, required: bool) -> list[str]:
    if not file.is_file():
        if required:
            sys.exit(f"Error: Could not find file '{file}'")
        return []
    
    paragraphs = read_paragraphs(file)

    if required and not paragraphs:
        print(f"Warning: File '{file}' is empty")

    return paragraphs


def prepare_output_path(directory: Path, file_name: str) -> Path:
    output_dir = directory / "output"
    output_dir.mkdir(exist_ok=True)
    return output_dir / file_name


def render_document(tpl: DocxTemplate, context: dict[str, Any], output: Path) -> None:
    tpl.render(context)
    tpl.save(output)


doc = DocxTemplate("template.docx")
class_dir = Path("C:/Users/nico/Documents/test")

# TODO remove unnecessary Path() wrapper
intro = load_paragraphs(Path(class_dir / "intro.txt"), required=True)
conclusion = load_paragraphs(Path(class_dir / "conclusion.txt"), required=True)
references = load_paragraphs(Path(class_dir / ("references.txt")), required=False)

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
