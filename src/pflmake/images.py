from docxtpl import DocxTemplate, InlineImage
from docx.shared import Mm
from io import BytesIO
from pathlib import Path
from PIL import Image, ImageOps, UnidentifiedImageError

from pflmake.errors import PflmakeError

MAX_WIDTH = 140
MAX_HEIGHT = 170
IMAGE_EXTS = (".jpg", ".jpeg", ".png")
EXIF_ORIENTATION_TAG = 0x0112


def is_image_file(file: Path) -> bool:
    return file.suffix.lower() in IMAGE_EXTS


def prepare_inline_images(tpl: DocxTemplate, files: list[Path]) -> list[InlineImage]:
    images = []

    for p in files:
        try:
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
        except (UnidentifiedImageError, OSError) as error:
            raise PflmakeError(
                f"Error: Unrecognized or corrupted image file '{p}'."
            ) from error

        scale = min(MAX_WIDTH / w, MAX_HEIGHT / h)
        images.append(InlineImage(tpl, source, Mm(w * scale), Mm(h * scale)))

    return images
