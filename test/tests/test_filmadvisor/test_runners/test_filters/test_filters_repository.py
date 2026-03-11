# tests/test_filmadvisor/test_filters/test_filters_repository.py

import pytest
from unittest.mock import MagicMock
from filmadvisor.runners.filters.filters_repository import search_films
from filmadvisor.runners.filters.filters_builder import FilmFilters

# ======================
# Minimal test for search_films
# ======================
def test_search_films_basic():
    # Création d'un cursor fictif
    mock_cursor = MagicMock()
    
    # Simule fetchall() de la DB
    mock_cursor.fetchall.return_value = [
        (1, "Matrix", "1999-03-31", 8.7, 200.0, 63000000, 460000000, 136, "Action,Sci-Fi")
    ]
    
    # Filtre vide
    f = FilmFilters()
    result = search_films(mock_cursor, f)
    
    # Vérifie que cursor.execute a été appelé
    assert mock_cursor.execute.called
    # Vérifie que fetchall retourne bien notre résultat simulé
    assert result == [
        (1, "Matrix", "1999-03-31", 8.7, 200.0, 63000000, 460000000, 136, "Action,Sci-Fi")
    ]

# ======================
# Test avec plusieurs filtres
# ======================
def test_search_films_with_filters():
    mock_cursor = MagicMock()
    mock_cursor.fetchall.return_value = []
    f = FilmFilters(
        title_contains="matrix",
        year_min=1999,
        year_max=2000,
        vote_min=8.0,
        vote_max=9.0,
        popularity_min=100,
        popularity_max=300,
        runtime_min=90,
        runtime_max=150,
        budget_min=60000000,
        budget_max=70000000,
        revenue_min=400000000,
        revenue_max=500000000,
        genres_any=["Action", "Sci-Fi"],
        limit=10,
        offset=0
    )

    search_films(mock_cursor, f, sort_by="vote_average", sort_dir="ASC")
    
    # Vérifie que cursor.execute a été appelé
    assert mock_cursor.execute.called
    
    # Récupère la requête SQL utilisée
    sql_arg, params_arg = mock_cursor.execute.call_args[0]
    
    # Vérifie que certains filtres sont bien dans la requête
    assert "LOWER(title) LIKE %s" in sql_arg
    assert "EXTRACT(YEAR FROM release_date) >= %s" in sql_arg
    assert "vote_average >= %s" in sql_arg
    assert "(" in sql_arg and "OR" in sql_arg  # vérifie le filtre genres_any
    
    # Vérifie que les paramètres sont corrects
    assert "%matrix%" in params_arg
    assert 1999 in params_arg
    assert 2000 in params_arg
    assert 8.0 in params_arg
    assert 9.0 in params_arg
    assert 100 in params_arg
    assert 300 in params_arg
    assert 90 in params_arg
    assert 150 in params_arg
    assert 60000000 in params_arg
    assert 70000000 in params_arg
    assert 400000000 in params_arg
    assert 500000000 in params_arg
    assert "%action%" in params_arg
    assert "%sci-fi%" in params_arg
    assert 10 in params_arg
    assert 0 in params_arg

# ======================
# Test que sort_by et sort_dir sont corrects
# ======================
def test_search_films_sort_defaults_and_invalid():
    mock_cursor = MagicMock()
    mock_cursor.fetchall.return_value = []
    
    f = FilmFilters()
    
    # Sort valide
    search_films(mock_cursor, f, sort_by="vote_average", sort_dir="ASC")
    sql_arg, _ = mock_cursor.execute.call_args[0]
    assert "ORDER BY vote_average ASC" in sql_arg
    
    # Sort invalide -> doit revenir à popularity DESC
    search_films(mock_cursor, f, sort_by="invalid", sort_dir="WRONG")
    sql_arg, _ = mock_cursor.execute.call_args[0]
    assert "ORDER BY popularity DESC" in sql_arg

# ----------------------------
# Test résultat vide
# ----------------------------
def test_search_films_empty_result():
    mock_cursor = MagicMock()
    mock_cursor.fetchall.return_value = []
    f = FilmFilters(title_contains="nonexistent")
    result = search_films(mock_cursor, f)
    assert result == []

# ----------------------------
# Test limites et offset
# ----------------------------
def test_search_films_limit_offset():
    mock_cursor = MagicMock()
    mock_cursor.fetchall.return_value = []
    f = FilmFilters(limit=5, offset=10)
    search_films(mock_cursor, f)
    _, params_arg = mock_cursor.execute.call_args[0]
    assert 5 in params_arg
    assert 10 in params_arg