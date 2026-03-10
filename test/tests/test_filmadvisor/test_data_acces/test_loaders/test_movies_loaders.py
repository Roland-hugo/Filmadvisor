from unittest.mock import Mock
import pytest

import filmadvisor.data_acces.loaders.movies_loaders as loaders


def test_to_none_if_zero():
    assert loaders._to_none_if_zero(None) is None
    assert loaders._to_none_if_zero(0) is None
    assert loaders._to_none_if_zero("0") is None
    assert loaders._to_none_if_zero(10) == 10
    assert loaders._to_none_if_zero("20") == 20
    assert loaders._to_none_if_zero("abc") is None


def test_genres_to_text():
    details = {
        "genres": [
            {"id": 1, "name": "Action"},
            {"id": 2, "name": "Comedy"},
        ]
    }

    result = loaders._genres_to_text(details)

    assert result == "Action, Comedy"


def test_genres_to_text_empty():
    assert loaders._genres_to_text({}) is None
    assert loaders._genres_to_text({"genres": []}) is None


def test_fetch_movies(monkeypatch):

    mock_response = Mock()
    mock_response.json.return_value = {
        "results": [{"id": 1}, {"id": 2}]
    }
    mock_response.raise_for_status = Mock()

    mock_get = Mock(return_value=mock_response)

    monkeypatch.setattr(loaders.requests, "get", mock_get)

    movies = loaders.fetch_movies(nb_pages=1)

    assert len(movies) == 2
    mock_get.assert_called_once()


def test_fetch_movie_details(monkeypatch):

    mock_response = Mock()
    mock_response.json.return_value = {"id": 1, "runtime": 120}
    mock_response.raise_for_status = Mock()

    mock_get = Mock(return_value=mock_response)

    monkeypatch.setattr(loaders.requests, "get", mock_get)

    result = loaders.fetch_movie_details(1)

    assert result["runtime"] == 120
    mock_get.assert_called_once()


def test_insert_movies(monkeypatch):

    mock_cursor = Mock()
    mock_conn = Mock()

    movies = [
        {
            "id": 1,
            "title": "Inception",
            "release_date": "2010-07-16",
            "vote_average": 8.8,
            "popularity": 100
        }
    ]

    monkeypatch.setattr(
        loaders,
        "fetch_movie_details",
        Mock(
            return_value={
                "runtime": 148,
                "budget": 160000000,
                "revenue": 800000000,
                "genres": [{"name": "Sci-Fi"}],
            }
        ),
    )

    monkeypatch.setattr(loaders.time, "sleep", Mock())

    mock_cursor.fetchone.return_value = [1]

    loaders.insert_movies(mock_cursor, mock_conn, movies, sleep_seconds=0)

    assert mock_cursor.execute.called
    assert mock_conn.commit.called