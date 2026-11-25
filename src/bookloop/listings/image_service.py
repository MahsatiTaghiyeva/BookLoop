from io import BytesIO
from pathlib import Path
from uuid import uuid4

from flask import current_app
from PIL import Image, ImageOps, UnidentifiedImageError


MAX_IMAGE_SIZE = 5 * 1024 * 1024
MAX_IMAGE_PIXELS = 20_000_000

ALLOWED_EXTENSIONS = {
    ".jpg": "JPEG",
    ".jpeg": "JPEG",
    ".png": "PNG",
    ".webp": "WEBP",
}


def get_upload_folder():
    folder = Path(
        current_app.config.get(
            "LISTING_UPLOAD_FOLDER",
            Path(current_app.static_folder)
            / "uploads"
            / "listings",
        )
    )

    folder.mkdir(parents=True, exist_ok=True)

    return folder


def save_listing_image(file):
    if file is None or not file.filename:
        raise ValueError("Please select an image.")

    extension = Path(file.filename).suffix.lower()

    if extension not in ALLOWED_EXTENSIONS:
        raise ValueError(
            "Only JPG, JPEG, PNG and WEBP images are allowed."
        )

    content = file.stream.read(MAX_IMAGE_SIZE + 1)

    if len(content) > MAX_IMAGE_SIZE:
        raise ValueError("Image size must not exceed 5 MB.")

    try:
        with Image.open(BytesIO(content)) as image:
            if image.format != ALLOWED_EXTENSIONS[extension]:
                raise ValueError(
                    "Image content does not match its extension."
                )

            if image.width * image.height > MAX_IMAGE_PIXELS:
                raise ValueError("Image dimensions are too large.")

            image.verify()

        with Image.open(BytesIO(content)) as image:
            image.load()

            clean_image = ImageOps.exif_transpose(image)
            clean_image = clean_image.convert("RGB")
            clean_image.thumbnail((2000, 2000))

            filename = f"{uuid4().hex}.jpg"
            destination = get_upload_folder() / filename

            clean_image.save(
                destination,
                format="JPEG",
                quality=90,
            )

    except (
        UnidentifiedImageError,
        Image.DecompressionBombError,
        OSError,
        SyntaxError,
    ) as error:
        raise ValueError("Invalid image file.") from error

    return f"uploads/listings/{filename}"


def delete_listing_image(image_path):
    filename = Path(image_path).name

    if image_path != f"uploads/listings/{filename}":
        raise ValueError("Invalid image path.")

    destination = get_upload_folder() / filename

    destination.unlink(missing_ok=True)