def test_explore_books_page(client):
    response = client.get("/books")

    assert response.status_code == 200
    assert b"The Little Prince" in response.data
    assert b"The Hobbit" in response.data


def test_search_books_by_title(client):
    response = client.get("/books?q=Hobbit")

    assert response.status_code == 200
    assert b"The Hobbit" in response.data
    assert b"The Little Prince" not in response.data


def test_search_books_by_author(client):
    response = client.get("/books?q=Tolkien")

    assert response.status_code == 200
    assert b"The Hobbit" in response.data


def test_search_is_case_insensitive(client):
    for query in ["harry", "HARRY", "HaRrY"]:
        response = client.get(f"/books?q={query}")

        assert response.status_code == 200
        assert b"Harry Potter" in response.data


def test_search_with_no_results(client):
    response = client.get("/books?q=NonexistentBook")

    assert response.status_code == 200
    assert b"The Hobbit" not in response.data
    assert b"The Little Prince" not in response.data
    assert b"No books found." in response.data


def test_book_details_page(client):
    response = client.get("/books/1")

    assert response.status_code == 200
    assert b"The Little Prince" in response.data


def test_nonexistent_book_returns_404(client):
    response = client.get("/books/999")

    assert response.status_code == 404