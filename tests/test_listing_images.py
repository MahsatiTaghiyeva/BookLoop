from decimal import Decimal
from io import BytesIO
from pathlib import Path
from flask import g

import pytest
from PIL import Image

from src.bookloop.models import (
    User,
    Book,
    Category,
    Listing,
    ListingImage,
)


@pytest.fixture
def image_data(app, database, tmp_path):
    app.config["LISTING_UPLOAD_FOLDER"] = str(tmp_path)

    category = Category(name="Fantasy")
    database.session.add(category)
    database.session.flush()

    book = Book(
        title="The Hobbit",
        author="J.R.R. Tolkien",
        category_id=category.id,
    )

    seller = User(
        name="Test Seller",
        email="seller@example.com",
    )
    seller.set_password("TestPassword123")

    other_user = User(
        name="Other User",
        email="other@example.com",
    )
    other_user.set_password("TestPassword123")

    database.session.add_all([
        book,
        seller,
        other_user,
    ])
    database.session.flush()

    listing = Listing(
        book_id=book.id,
        seller_id=seller.id,
        listing_type="for_sale",
        condition="good",
        price=Decimal("10.00"),
        status="active",
    )

    database.session.add(listing)
    database.session.commit()

    return {
        "listing_id": listing.id,
        "seller_id": seller.id,
        "other_user_id": other_user.id,
        "upload_folder": tmp_path,
    }


def login_as(client, user_id):
    with client.session_transaction() as session:
        session.clear()
        session["_user_id"] = str(user_id)
        session["_fresh"] = True

    g.pop("_login_user", None)


def create_test_image(image_format="PNG"):
    buffer = BytesIO()

    image = Image.new(
        "RGB",
        (100, 100),
        color="blue",
    )

    image.save(buffer, format=image_format)
    buffer.seek(0)

    return buffer


def upload_image(client, listing_id):
    return client.post(
        f"/listings/{listing_id}/images/upload",
        data={
            "image": (
                create_test_image(),
                "book.png",
            ),
        },
        content_type="multipart/form-data",
    )


def test_upload_image(client, database, image_data):
    login_as(client, image_data["seller_id"])

    response = upload_image(
        client,
        image_data["listing_id"],
    )

    assert response.status_code == 302

    image = ListingImage.query.filter_by(
        listing_id=image_data["listing_id"]
    ).first()

    assert image is not None
    assert image.image_path.startswith("uploads/listings/")
    assert image.image_path.endswith(".jpg")

    filename = Path(image.image_path).name
    saved_file = image_data["upload_folder"] / filename

    assert saved_file.exists()

    with Image.open(saved_file) as saved_image:
        assert saved_image.format == "JPEG"


def test_display_uploaded_image(
    client, database, image_data
):
    login_as(client, image_data["seller_id"])

    upload_image(client, image_data["listing_id"])

    image = ListingImage.query.first()

    assert image is not None

    response = client.get(
        f"/listings/{image_data['listing_id']}"
    )

    assert response.status_code == 200
    assert image.image_path.encode() in response.data


def test_listing_without_images(client, image_data):
    response = client.get(
        f"/listings/{image_data['listing_id']}"
    )

    assert response.status_code == 200
    assert b"No images available." in response.data


def test_delete_image(client, database, image_data):
    login_as(client, image_data["seller_id"])

    upload_image(client, image_data["listing_id"])

    image = ListingImage.query.first()
    assert image is not None

    image_id = image.id
    filename = Path(image.image_path).name
    saved_file = image_data["upload_folder"] / filename

    response = client.post(
        f"/listings/images/{image_id}/delete"
    )

    assert response.status_code == 302
    assert database.session.get(
        ListingImage, image_id
    ) is None

    assert not saved_file.exists()


def test_invalid_file_extension(
    client, database, image_data
):
    login_as(client, image_data["seller_id"])

    response = client.post(
        f"/listings/{image_data['listing_id']}/images/upload",
        data={
            "image": (
                BytesIO(b"Invalid file"),
                "malicious.txt",
            ),
        },
        content_type="multipart/form-data",
        follow_redirects=True,
    )

    assert response.status_code == 200
    assert b"Only JPG" in response.data
    assert ListingImage.query.count() == 0


def test_fake_image_content(
    client, database, image_data
):
    login_as(client, image_data["seller_id"])

    response = client.post(
        f"/listings/{image_data['listing_id']}/images/upload",
        data={
            "image": (
                BytesIO(b"This is not an image"),
                "fake.jpg",
            ),
        },
        content_type="multipart/form-data",
        follow_redirects=True,
    )

    assert response.status_code == 200
    assert b"Invalid image file." in response.data
    assert ListingImage.query.count() == 0


def test_image_extension_mismatch(
    client, database, image_data
):
    login_as(client, image_data["seller_id"])

    response = client.post(
        f"/listings/{image_data['listing_id']}/images/upload",
        data={
            "image": (
                create_test_image("PNG"),
                "fake.jpg",
            ),
        },
        content_type="multipart/form-data",
        follow_redirects=True,
    )

    assert response.status_code == 200
    assert b"does not match its extension" in response.data
    assert ListingImage.query.count() == 0


def test_image_size_limit(
    client, database, image_data
):
    login_as(client, image_data["seller_id"])

    oversized_file = BytesIO(
        b"x" * (5 * 1024 * 1024 + 1)
    )

    response = client.post(
        f"/listings/{image_data['listing_id']}/images/upload",
        data={
            "image": (
                oversized_file,
                "large.jpg",
            ),
        },
        content_type="multipart/form-data",
        follow_redirects=True,
    )

    assert response.status_code == 200
    assert b"Image size must not exceed 5 MB." in response.data
    assert ListingImage.query.count() == 0


def test_maximum_five_images(
    client, database, image_data
):
    login_as(client, image_data["seller_id"])

    for _ in range(5):
        response = upload_image(
            client,
            image_data["listing_id"],
        )

        assert response.status_code == 302

    assert ListingImage.query.count() == 5

    response = upload_image(
        client,
        image_data["listing_id"],
    )

    assert response.status_code == 302
    assert ListingImage.query.count() == 5


def test_other_user_cannot_upload_image(
    client, database, image_data
):
    login_as(client, image_data["other_user_id"])

    response = upload_image(
        client,
        image_data["listing_id"],
    )

    assert response.status_code == 403
    assert ListingImage.query.count() == 0


def test_other_user_cannot_delete_image(
    client, database, image_data
):
    login_as(client, image_data["seller_id"])

    upload_image(client, image_data["listing_id"])

    image = ListingImage.query.first()
    assert image is not None

    image_id = image.id

    login_as(client, image_data["other_user_id"])

    response = client.post(
        f"/listings/images/{image_id}/delete"
    )

    assert response.status_code == 403

    assert database.session.get(
        ListingImage, image_id
    ) is not None


def test_anonymous_user_cannot_upload(
    client, database, image_data
):
    response = upload_image(
        client,
        image_data["listing_id"],
    )

    assert response.status_code in (401, 302)

    if response.status_code == 302:
        assert "/auth/login" in response.headers["Location"]

    assert ListingImage.query.count() == 0


def test_upload_to_unavailable_listing(
    client, database, image_data
):
    login_as(client, image_data["seller_id"])

    listing = database.session.get(
        Listing,
        image_data["listing_id"],
    )

    listing.status = "unavailable"
    database.session.commit()

    response = upload_image(
        client,
        image_data["listing_id"],
    )

    assert response.status_code == 400
    assert ListingImage.query.count() == 0


def test_upload_without_file(
    client, database, image_data
):
    login_as(client, image_data["seller_id"])

    response = client.post(
        f"/listings/{image_data['listing_id']}/images/upload",
        data={},
        content_type="multipart/form-data",
        follow_redirects=True,
    )

    assert response.status_code == 200
    assert b"Please select an image." in response.data
    assert ListingImage.query.count() == 0