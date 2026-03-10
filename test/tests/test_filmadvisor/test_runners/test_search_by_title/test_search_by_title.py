import sys
from pathlib import Path
import pytest
from unittest.mock import Mock

# Ajouter src au PYTHONPATH pour que l'import fonctionne
sys.path.append(str(Path(__file__).resolve().parents[4] / "src"))

from filmadvisor.runners.search_by_title.movies_search_by_title import search_by_title


@pytest.fixture()
def sample_movies():
    # Exemple de films que le curseur peut retourner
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
    # Simule l'input pour rechercher un film et quitter
    inputs = iter(["1", "Inception", "2"])
    monkeypatch.setattr("builtins.input", lambda _: next(inputs))
    monkeypatch.setattr("builtins.print", lambda *args, **kwargs: None)

    # Appel de la fonction
    search_by_title(mock_cursor)

    # Vérifie que execute a été appelé avec la requête et le paramètre correct
    mock_cursor.execute.assert_called_once_with(
        "SELECT title, release_date, vote_average, runtime, genres FROM films WHERE title ILIKE %s",
        ("%Inception%",)
    )


def test_search_by_title_not_found(monkeypatch, mock_cursor):
    # Curseur retourne une liste vide
    mock_cursor.fetchall.return_value = []

    inputs = iter(["1", "NonExistingMovie", "2"])
    monkeypatch.setattr("builtins.input", lambda _: next(inputs))

    printed = []
    monkeypatch.setattr("builtins.print", lambda *args, **kwargs: printed.append(" ".join(map(str, args))))

    search_by_title(mock_cursor)

    # Vérifie que le message "No movie found." a été imprimé
    assert any("No movie found." in line for line in printed)


def test_back_option(monkeypatch, mock_cursor):
    # Simule le choix '2' pour revenir
    inputs = iter(["2"])
    monkeypatch.setattr("builtins.input", lambda _: next(inputs))

    result = search_by_title(mock_cursor)

    # La fonction doit retourner None
    assert result is None


def test_quit_option(monkeypatch):
    # Simule le choix '0' pour quitter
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

    # Vérifie que le message d'erreur est affiché
    assert any("Invalid choice" in line for line in printed)