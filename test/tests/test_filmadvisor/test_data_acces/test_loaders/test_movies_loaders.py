import pytest
from unittest.mock import Mock

from filmadvisor.data_acces.loaders import (
    fetch_movies,
    fetch_movie_details,
    _to_none_if_zero,
    _genres_to_text,
    insert_movies,
)


class FakeResponse:
    def __init__(self, data=None, must_fail=False):
        self.data = data or {}
        self.must_fail = must_fail

    def raise_for_status(self):
        if self.must_fail:
            raise Exception("HTTP error")

    def json(self):
        return self.data


def test_fetch_movies_one_page(monkeypatch):
    def fake_get(url, params=None, timeout=None):
        return FakeResponse({"results": [{"id": 1}, {"id": 2}]})

    monkeypatch.setattr("filmadvisor.data_acces.loaders.requests.get", fake_get)

    movies = fetch_movies(nb_pages=1)

    assert len(movies) == 2
    assert movies[0]["id"] == 1
    assert movies[1]["id"] == 2


def test_fetch_movies_multiple_pages(monkeypatch):
    def fake_get(url, params=None, timeout=None):
        page = params["page"]
        return FakeResponse({"results": [{"id": page}]})

    monkeypatch.setattr("filmadvisor.data_acces.loaders.requests.get", fake_get)

    movies = fetch_movies(nb_pages=3)

    assert len(movies) == 3
    assert [m["id"] for m in movies] == [1, 2, 3]


def test_fetch_movies_http_error(monkeypatch):
    def fake_get(url, params=None, timeout=None):
        return FakeResponse(must_fail=True)

    monkeypatch.setattr("filmadvisor.data_acces.loaders.requests.get", fake_get)

    with pytest.raises(Exception, match="HTTP error"):
        fetch_movies(nb_pages=1)


def test_fetch_movie_details_ok(monkeypatch):
    def fake_get(url, params=None, timeout=None):
        return FakeResponse({"id": 10, "runtime": 120})

    monkeypatch.setattr("filmadvisor.data_acces.loaders.requests.get", fake_get)

    details = fetch_movie_details(10)

    assert details["id"] == 10
    assert details["runtime"] == 120


def test_fetch_movie_details_http_error(monkeypatch):
    def fake_get(url, params=None, timeout=None):
        return FakeResponse(must_fail=True)

    monkeypatch.setattr("filmadvisor.data_acces.loaders.requests.get", fake_get)

    with pytest.raises(Exception, match="HTTP error"):
        fetch_movie_details(10)


@pytest.mark.parametrize(
    "value, expected",
    [
        (None, None),
        (0, None),
        ("0", None),
        (120, 120),
        ("120", 120),
        ("abc", None),
    ],
)
def test_to_none_if_zero(value, expected):
    assert _to_none_if_zero(value) == expected


def test_genres_to_text_normal_case():
    details = {"genres": [{"name": "Action"}, {"name": "Comedy"}]}
    assert _genres_to_text(details) == "Action, Comedy"


def test_genres_to_text_empty_or_missing():
    assert _genres_to_text({"genres": []}) is None
    assert _genres_to_text({}) is None


def test_insert_movies_normal_case(monkeypatch):
    cursor = Mock()
    conn = Mock()

    movies = [
        {
            "id": 1,
            "title": "Test Movie",
            "release_date": "2024-01-01",
            "vote_average": 7.5,
            "popularity": 10.0,
        }
    ]

    monkeypatch.setattr(
        "filmadvisor.data_acces.loaders.fetch_movie_details",
        lambda movie_id: {
            "runtime": 120,
            "budget": 1000,
            "revenue": 2000,
            "genres": [{"name": "Action"}],
        },
    )
    monkeypatch.setattr("filmadvisor.data_acces.loaders.time.sleep", lambda x: None)

    cursor.fetchone.return_value = [1]

    insert_movies(cursor, conn, movies, sleep_seconds=0)

    assert cursor.execute.call_count == 2
    conn.commit.assert_called_once()

    params = cursor.execute.call_args_list[0][0][1]
    assert params == (
        1,
        "Test Movie",
        "2024-01-01",
        7.5,
        10.0,
        1000,
        2000,
        120,
        "Action",
    )


def test_insert_movies_skip_movie_without_id(monkeypatch):
    cursor = Mock()
    conn = Mock()

    movies = [
        {
            "title": "No ID",
            "release_date": "2024-01-01",
            "vote_average": 5.0,
            "popularity": 1.0,
        }
    ]

    monkeypatch.setattr("filmadvisor.data_acces.loaders.time.sleep", lambda x: None)
    cursor.fetchone.return_value = [0]

    insert_movies(cursor, conn, movies, sleep_seconds=0)

    cursor.execute.assert_called_once_with("SELECT COUNT(*) FROM films")
    conn.commit.assert_called_once()


def test_insert_movies_details_error_does_not_block(monkeypatch, capsys):
    cursor = Mock()
    conn = Mock()

    movies = [
        {
            "id": 2,
            "title": "Broken Movie",
            "release_date": "2024-02-01",
            "vote_average": 6.0,
            "popularity": 5.0,
        }
    ]

    def fake_fetch_details(movie_id):
        raise Exception("API failure")

    monkeypatch.setattr(
        "filmadvisor.data_acces.loaders.fetch_movie_details",
        fake_fetch_details,
    )
    monkeypatch.setattr("filmadvisor.data_acces.loaders.time.sleep", lambda x: None)

    cursor.fetchone.return_value = [1]

    insert_movies(cursor, conn, movies, sleep_seconds=0)

    out = capsys.readouterr().out
    assert "details failed for id=2" in out

    params = cursor.execute.call_args_list[0][0][1]
    assert params == (
        2,
        "Broken Movie",
        "2024-02-01",
        6.0,
        5.0,
        None,
        None,
        None,
        None,
    )


def test_insert_movies_zero_values_become_none(monkeypatch):
    cursor = Mock()
    conn = Mock()

    movies = [
        {
            "id": 3,
            "title": "Zeros Movie",
            "release_date": "2024-03-01",
            "vote_average": 8.0,
            "popularity": 15.0,
        }
    ]

    monkeypatch.setattr(
        "filmadvisor.data_acces.loaders.fetch_movie_details",
        lambda movie_id: {
            "runtime": 0,
            "budget": 0,
            "revenue": 0,
            "genres": [],
        },
    )
    monkeypatch.setattr("filmadvisor.data_acces.loaders.time.sleep", lambda x: None)

    cursor.fetchone.return_value = [1]

    insert_movies(cursor, conn, movies, sleep_seconds=0)

    params = cursor.execute.call_args_list[0][0][1]
    assert params == (
        3,
        "Zeros Movie",
        "2024-03-01",
        8.0,
        15.0,
        None,
        None,
        None,
        None,
    )


def test_insert_movies_commit_every_50(monkeypatch):
    cursor = Mock()
    conn = Mock()

    movies = [
        {
            "id": i,
            "title": f"Movie {i}",
            "release_date": "2024-01-01",
            "vote_average": 7.0,
            "popularity": 10.0,
        }
        for i in range(1, 51)
    ]

    monkeypatch.setattr(
        "filmadvisor.data_acces.loaders.fetch_movie_details",
        lambda movie_id: {
            "runtime": 100,
            "budget": 1,
            "revenue": 2,
            "genres": [{"name": "Drama"}],
        },
    )
    monkeypatch.setattr("filmadvisor.data_acces.loaders.time.sleep", lambda x: None)

    cursor.fetchone.return_value = [50]

    insert_movies(cursor, conn, movies, sleep_seconds=0)

    assert conn.commit.call_count == 2