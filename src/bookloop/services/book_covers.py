import re
from pathlib import Path

from flask import current_app, url_for

from src.bookloop.models import ListingImage
from src.bookloop.listings.image_service import get_listing_image_url


def get_book_cover(book):
    isbn = re.sub(
        r"[^0-9Xx]",
        "",
        book.isbn or "",
    ).upper()

    if len(isbn) in (10, 13):
        local_cover = f"images/covers/{isbn}.jpg"

        if (Path(current_app.static_folder) / local_cover).is_file():
            return url_for("static", filename=local_cover)

        return (
            "https://covers.openlibrary.org/b/isbn/"
            f"{isbn}-M.jpg?default=false"
        )

    return url_for(
        "static",
        filename="images/default-book.svg",
    )


def get_listing_cover(listing):
    image = (
        ListingImage.query
        .filter_by(listing_id=listing.id)
        .order_by(ListingImage.id.asc())
        .first()
    )

    if image:
        return get_listing_image_url(image.image_path)

    return get_book_cover(listing.book)
