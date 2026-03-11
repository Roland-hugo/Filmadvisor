import sys
from pathlib import Path
import pytest
from unittest.mock import Mock

# Add src to PYTHONPATH so imports work
sys.path.append(str(Path(__file__).resolve().parents[4] / "src"))

from filmadvisor.runners.search_by_title.movies_search_by_title import search_by_title


@pytest.fixture()
def sample_movies():
    # Example of movies that the cursor can return
    return [
        ("Inception", "2010-07-16", 8.8, 148, "Sci-Fi"),
        ("Interstellar", "2014-11-07", 8.6, 169, "Sci-Fi"),
    ]


@pytest.fixture()
def mock_cursor(sample_movies):
    cursor = Mock()
    cursor.fetchall.return_value = sample_movies
    return cursor


def test_search_by_title_found(monkeypatch, mock_cursor, sample_movies):
    # Simulate input to search for a movie and quit
    inputs = iter(["1", "Inception", "2"])
    monkeypatch.setattr("builtins.input", lambda _: next(inputs))
    monkeypatch.setattr("builtins.print", lambda *args, **kwargs: None)

    # Call the function
    search_by_title(mock_cursor)

    # Check that execute was called with the correct query and parameter
    mock_cursor.execute.assert_called_once_with(
        "SELECT title, release_date, vote_average, runtime, genres FROM films WHERE title ILIKE %s",
        ("%Inception%",)
    )


def test_search_by_title_not_found(monkeypatch, mock_cursor):
    # Cursor returns an empty list
    mock_cursor.fetchall.return_value = []

    inputs = iter(["1", "NonExistingMovie", "2"])
    monkeypatch.setattr("builtins.input", lambda _: next(inputs))

    printed = []
    monkeypatch.setattr("builtins.print", lambda *args, **kwargs: printed.append(" ".join(map(str, args))))

    search_by_title(mock_cursor)

    # Check that the message "No movie found." was printed
    assert any("No movie found." in line for line in printed)


def test_back_option(monkeypatch, mock_cursor):
    # Simulate choice '2' to go back
    inputs = iter(["2"])
    monkeypatch.setattr("builtins.input", lambda _: next(inputs))

    result = search_by_title(mock_cursor)

    #The function has to return None
    assert result is None


def test_quit_option(monkeypatch):
    # Simulate choice '0' to quit
    inputs = iter(["0"])
    monkeypatch.setattr("builtins.input", lambda _: next(inputs))

    with pytest.raises(SystemExit) as exc:
        search_by_title(Mock())

    assert "Goodbye" in str(exc.value)


def test_invalid_choice(monkeypatch):
    inputs = iter(["9", "2"])
    printed = []
    monkeypatch.setattr("builtins.input", lambda _: next(inputs))
    monkeypatch.setattr("builtins.print", lambda *args, **kwargs: printed.append(" ".join(map(str, args))))

    search_by_title(Mock())

    # Verify that the error message is displayed
    assert any("Invalid choice" in line for line in printed)