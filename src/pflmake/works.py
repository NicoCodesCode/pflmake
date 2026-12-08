from docxtpl import DocxTemplate
from pathlib import Path
from pflmake.fs import list_sorted_directory
from pflmake.images import is_image_file, prepare_inline_images
import re


def make_title(name: str) -> str:
    name = re.sub(r"^\d+[_\-\s]+", "", name)
    return re.sub(r"[_\-]+", " ", name).strip()


def scan_works(images_dir: Path) -> list[tuple[str, list[Path]]]:
    dir_contents = list_sorted_directory(images_dir)

    works = []
    for c in dir_contents:
        if c.is_dir():
            images = [p for p in list_sorted_directory(c) if is_image_file(p)]
            if not images:
                print(
                    f"Warning: '{c}' directory did not contain any images and was skipped"
                )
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
