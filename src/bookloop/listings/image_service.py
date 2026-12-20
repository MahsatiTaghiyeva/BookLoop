import re
from io import BytesIO
from pathlib import Path
from uuid import uuid4

import cloudinary
import cloudinary.uploader
import cloudinary.utils

from flask import current_app, url_for
from PIL import Image, ImageOps, UnidentifiedImageError


MAX_IMAGE_SIZE = 5 * 1024 * 1024
MAX_IMAGE_PIXELS = 20_000_000

ALLOWED_EXTENSIONS = {
    ".jpg": "JPEG",
    ".jpeg": "JPEG",
    ".png": "PNG",
    ".webp": "WEBP",
}

CLOUDINARY_PREFIX = "cloudinary:"
CLOUDINARY_PUBLIC_ID_PATTERN = re.compile(
    r"^bookloop/listings/[a-f0-9]{32}$"
)


def get_upload_folder():
    folder = Path(
        current_app.config.get(
            "LISTING_UPLOAD_FOLDER",
            Path(current_app.static_folder) / "uploads" / "listings",
        )
    )

    folder.mkdir(parents=True, exist_ok=True)

    return folder


def cloudinary_is_configured():
    return all(
        current_app.config.get(key)
        for key in (
            "CLOUDINARY_CLOUD_NAME",
            "CLOUDINARY_API_KEY",
            "CLOUDINARY_API_SECRET",
        )
    )


def configure_cloudinary():
    if not cloudinary_is_configured():
        return False

    cloudinary.config(
        cloud_name=current_app.config["CLOUDINARY_CLOUD_NAME"],
        api_key=current_app.config["CLOUDINARY_API_KEY"],
        api_secret=current_app.config["CLOUDINARY_API_SECRET"],
        secure=True,
    )

    return True


def get_listing_image_url(image_path):
    if image_path.startswith(CLOUDINARY_PREFIX):
        public_id = image_path[len(CLOUDINARY_PREFIX):]

        if not CLOUDINARY_PUBLIC_ID_PATTERN.fullmatch(public_id):
            raise ValueError("Invalid Cloudinary image reference.")

        if not current_app.config.get("CLOUDINARY_CLOUD_NAME"):
            raise RuntimeError(
                "CLOUDINARY_CLOUD_NAME must be configured to display this image."
            )

        image_url, _ = cloudinary.utils.cloudinary_url(
            public_id,
            cloud_name=current_app.config["CLOUDINARY_CLOUD_NAME"],
            secure=True,
            format="jpg",
        )

        return image_url

    filename = Path(image_path).name

    if image_path != f"uploads/listings/{filename}":
        raise ValueError("Invalid image path.")

    return url_for("static", filename=image_path)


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

            output = BytesIO()
            clean_image.save(
                output,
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

    image_bytes = output.getvalue()
    filename = f"{uuid4().hex}.jpg"

    if configure_cloudinary():
        public_id = f"bookloop/listings/{Path(filename).stem}"

        upload_file = BytesIO(image_bytes)
        upload_file.name = filename

        try:
            result = cloudinary.uploader.upload(
                upload_file,
                public_id=public_id,
                resource_type="image",
                overwrite=False,
            )

        except Exception as error:
            raise ValueError(
                "The image could not be uploaded to cloud storage. Please try again."
            ) from error

        returned_public_id = result.get("public_id")

        if returned_public_id != public_id:
            raise ValueError(
                "Cloud storage returned an unexpected image reference."
            )

        return f"{CLOUDINARY_PREFIX}{public_id}"

    if current_app.config.get("APP_ENV") == "production":
        raise ValueError(
            "Cloudinary is not configured. Image uploads are temporarily unavailable."
        )

    destination = get_upload_folder() / filename
    destination.write_bytes(image_bytes)

    return f"uploads/listings/{filename}"


def delete_listing_image(image_path):
    if image_path.startswith(CLOUDINARY_PREFIX):
        public_id = image_path[len(CLOUDINARY_PREFIX):]

        if not CLOUDINARY_PUBLIC_ID_PATTERN.fullmatch(public_id):
            raise ValueError("Invalid Cloudinary image reference.")

        if not configure_cloudinary():
            raise ValueError("Cloudinary is not configured.")

        try:
            cloudinary.uploader.destroy(
                public_id,
                resource_type="image",
            )
        except Exception as error:
            raise OSError(
                "The image could not be deleted from cloud storage."
            ) from error

        return

    filename = Path(image_path).name

    if image_path != f"uploads/listings/{filename}":
        raise ValueError("Invalid image path.")

    destination = get_upload_folder() / filename

    destination.unlink(missing_ok=True)
