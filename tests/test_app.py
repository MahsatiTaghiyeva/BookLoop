def test_application_starts(client):
    response = client.get("/")

    assert response.status_code == 200


def test_homepage_contains_bookloop(client):
    response = client.get("/")

    assert b"BookLoop" in response.data


def test_greeting_route(client):
    response = client.get("/greet/Mahsati")

    assert response.status_code == 200
    assert b"Hello, Mahsati!" in response.data


def test_greeting_route_with_different_name(client):
    response = client.get("/greet/Alex")

    assert response.status_code == 200
    assert b"Hello, Alex!" in response.data


def test_unknown_route_returns_404(client):
    response = client.get("/this-page-does-not-exist")

    assert response.status_code == 404
