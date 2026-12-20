from io import BytesIO

import pytest
from PIL import Image
from werkzeug.datastructures import FileStorage

from src.bookloop.listings import image_service


def make_image_upload():
    image = Image.new("RGB", (100, 100), "red")
    buffer = BytesIO()
    image.save(buffer, format="PNG")
    buffer.seek(0)

    return FileStorage(
        stream=buffer,
        filename="test.png",
        content_type="image/png",
    )


def configure_cloudinary(app):
    app.config.update(
        CLOUDINARY_CLOUD_NAME="test-cloud",
        CLOUDINARY_API_KEY="test-key",
        CLOUDINARY_API_SECRET="test-secret",
    )


def test_cloudinary_upload(monkeypatch, app):
    configure_cloudinary(app)

    uploaded = {}

    def fake_upload(file, **kwargs):
        uploaded["filename"] = file.name
        uploaded["kwargs"] = kwargs
        return {"public_id": kwargs["public_id"]}

    monkeypatch.setattr(
        image_service.cloudinary.uploader,
        "upload",
        fake_upload,
    )

    result = image_service.save_listing_image(make_image_upload())

    assert result.startswith("cloudinary:bookloop/listings/")
    assert uploaded["filename"].endswith(".jpg")
    assert uploaded["kwargs"]["resource_type"] == "image"
    assert uploaded["kwargs"]["overwrite"] is False


def test_cloudinary_image_url(monkeypatch, app):
    configure_cloudinary(app)

    captured = {}

    def fake_cloudinary_url(public_id, **kwargs):
        captured["public_id"] = public_id
        captured["kwargs"] = kwargs
        return "https://res.cloudinary.com/test/image/upload/test.jpg", {}

    monkeypatch.setattr(
        image_service.cloudinary.utils,
        "cloudinary_url",
        fake_cloudinary_url,
    )

    result = image_service.get_listing_image_url(
        "cloudinary:bookloop/listings/0123456789abcdef0123456789abcdef"
    )

    assert result == "https://res.cloudinary.com/test/image/upload/test.jpg"
    assert captured["public_id"] == (
        "bookloop/listings/0123456789abcdef0123456789abcdef"
    )
    assert captured["kwargs"]["secure"] is True
    assert captured["kwargs"]["format"] == "jpg"
    assert captured["kwargs"]["cloud_name"] == "test-cloud"


def test_cloudinary_image_deletion(monkeypatch, app):
    configure_cloudinary(app)

    deleted = {}

    def fake_destroy(public_id, **kwargs):
        deleted["public_id"] = public_id
        deleted["kwargs"] = kwargs
        return {"result": "ok"}

    monkeypatch.setattr(
        image_service.cloudinary.uploader,
        "destroy",
        fake_destroy,
    )

    image_service.delete_listing_image(
        "cloudinary:bookloop/listings/0123456789abcdef0123456789abcdef"
    )

    assert deleted["public_id"] == (
        "bookloop/listings/0123456789abcdef0123456789abcdef"
    )
    assert deleted["kwargs"]["resource_type"] == "image"


def test_production_upload_requires_cloudinary(app):
    app.config.update(
        APP_ENV="production",
        CLOUDINARY_CLOUD_NAME=None,
        CLOUDINARY_API_KEY=None,
        CLOUDINARY_API_SECRET=None,
    )

    with pytest.raises(ValueError, match="Cloudinary is not configured"):
        image_service.save_listing_image(make_image_upload())


def test_invalid_cloudinary_reference_is_rejected(app):
    with pytest.raises(ValueError, match="Invalid Cloudinary image reference"):
        image_service.get_listing_image_url(
            "cloudinary:somewhere/else/image"
        )

    with pytest.raises(ValueError, match="Invalid Cloudinary image reference"):
        image_service.delete_listing_image(
            "cloudinary:somewhere/else/image"
        )
