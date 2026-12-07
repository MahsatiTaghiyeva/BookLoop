"""Read-only book discovery through Open Library's Search API."""

import json
import re
from urllib.error import URLError
from urllib.parse import urlencode
from urllib.request import Request, urlopen


class OpenLibraryError(Exception):
    """Open Library did not return usable search results."""


def search_books(query):
    parameters = urlencode({
        "q": query,
        "fields": "key,title,author_name,first_publish_year,cover_i",
        "limit": 12,
    })
    request = Request(
        f"https://openlibrary.org/search.json?{parameters}",
        headers={"Accept": "application/json", "User-Agent": "BookLoop/1.0"},
    )
    try:
        with urlopen(request, timeout=4) as response:
            payload = json.loads(response.read(256 * 1024 + 1))
    except (URLError, OSError, ValueError) as error:
        raise OpenLibraryError() from error

    if not isinstance(payload, dict) or not isinstance(payload.get("docs"), list):
        raise OpenLibraryError()

    results = []
    seen = set()
    for document in payload["docs"]:
        if not isinstance(document, dict):
            continue
        key = document.get("key")
        title = document.get("title")
        if not isinstance(key, str) or not isinstance(title, str) or not title.strip():
            continue
        match = re.fullmatch(r"(?:/works/)?(OL[0-9]+W)", key)
        if match is None or match[1] in seen:
            continue
        seen.add(match[1])
        authors = document.get("author_name")
        cover = document.get("cover_i")
        year = document.get("first_publish_year")
        results.append({
            "title": title,
            "author": ", ".join(author for author in authors if isinstance(author, str))
            if isinstance(authors, list) else "",
            "year": year if type(year) is int else None,
            "cover": f"https://covers.openlibrary.org/b/id/{cover}-M.jpg?default=false"
            if type(cover) is int and cover > 0 else None,
            "url": f"https://openlibrary.org/works/{match[1]}",
        })
    return results
