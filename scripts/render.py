from docxtpl import DocxTemplate, InlineImage
from docx.shared import Mm
from io import BytesIO
from pathlib import Path
from PIL import Image, ImageOps
import re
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
                print(p.name, img.getexif().get(0x0112, 1))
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
                print(f"'{c}' directory did not contain any images and was skipped")
            else:
                works.append((make_title(c.name), images))
        elif is_image_file(c):
            works.append((make_title(c.stem), [c]))

    return works


def build_works(tpl: DocxTemplate, works: list[tuple[str, list[Path]]]) -> list[dict]:
    return [{"title": title, "images": prepare_inline_images(tpl, paths)} for title, paths in works]


def render_document(tpl: DocxTemplate, context: dict[str, Any], doc_name: str) -> None:
    tpl.render(context)
    tpl.save(doc_name)


doc = DocxTemplate("template.docx")
images_dir = Path("C:\\Users\\nico\\Pictures\\test\\")

works = scan_works(images_dir)
built_works = build_works(doc, works)

context = {
    "materia": "Cálculo Diferencial",
    "catedrático": "Dr. Manuel A. Zúñiga Castillo",
    "fecha": "23 de noviembre del 2026",
    "intro": [
        "El cálculo diferencial es la rama de las matemáticas enfocada en el estudio del cambio continuo.",
        "Esta asignatura constituye una base analítica indispensable.",
        "El presente portafolio de evidencias recopila el trabajo realizado a lo largo del semestre.",
    ],
    "conclusion": [
        "El desarrollo de este portafolio me permitió consolidar de manera ordenada los conceptos fundamentales del cálculo.",
        "El dominio de estas herramientas resulta directamente relevante para mi formación en esta carrera.",
        "La constancia en la resolución de ejercicios a lo largo del curso me ayudó a desarrollar mayor agilidad mental.",
    ],
    "references": [
        "colaboradores de Wikipedia. (2026, 23 febrero). Cálculo diferencial. Wikipedia, la Enciclopedia Libre. https://es.wikipedia.org/wiki/C%C3%A1lculo_diferencial",
        "Madrigal, A. M. G. (s. f.). Cálculo diferencial, ¿por qué y para qué? https://repositorio-uapa.cuaed.unam.mx/repositorio/moodle/pluginfile.php/2763/mod_resource/content/1/UAPA-Calculo-Diferencial/index.html",
    ],
    "works": built_works,
}

render_document(doc, context, "test.docx")
