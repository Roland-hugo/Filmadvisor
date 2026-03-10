# tests/test_filmadvisor/test_filters/test_filters_repository.py

import pytest
from unittest.mock import MagicMock
from filmadvisor.runners.filters.filters_repository import search_films
from filmadvisor.runners.filters.filters_builder import FilmFilters

# ----------------------------
# Test basique : aucun filtre
# ----------------------------
def test_search_films_basic():
    mock_cursor = MagicMock()
    mock_cursor.fetchall.return_value = [
        (1, "Matrix", "1999-03-31", 8.7, 200.0, 63000000, 460000000, 136, "Action,Sci-Fi")
    ]
    f = FilmFilters()
    result = search_films(mock_cursor, f)
    assert mock_cursor.execute.called
    assert result == [
        (1, "Matrix", "1999-03-31", 8.7, 200.0, 63000000, 460000000, 136, "Action,Sci-Fi")
    ]

# ----------------------------
# Test avec tous les filtres
# ----------------------------
def test_search_films_all_filters():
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
    sql_arg, params_arg = mock_cursor.execute.call_args[0]

    # Vérifie que tous les filtres sont bien dans la requête
    for clause in [
        "LOWER(title) LIKE %s",
        "EXTRACT(YEAR FROM release_date) >= %s",
        "EXTRACT(YEAR FROM release_date) <= %s",
        "vote_average >= %s",
        "vote_average <= %s",
        "popularity >= %s",
        "popularity <= %s",
        "runtime >= %s",
        "runtime <= %s",
        "budget >= %s",
        "budget <= %s",
        "revenue >= %s",
        "revenue <= %s",
        "LOWER(genres) LIKE %s"
    ]:
        assert clause in sql_arg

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

# ----------------------------
# Test genres_any vide ou unique
# ----------------------------
def test_search_films_genres_edge_cases():
    mock_cursor = MagicMock()
    mock_cursor.fetchall.return_value = []

    # genres_any vide
    f_empty = FilmFilters(genres_any=[])
    search_films(mock_cursor, f_empty)
    sql_arg, _ = mock_cursor.execute.call_args[0]
    assert "LOWER(genres)" not in sql_arg  # pas de clause genres

    # genres_any unique
    f_single = FilmFilters(genres_any=["Comedy"])
    search_films(mock_cursor, f_single)
    _, params_arg = mock_cursor.execute.call_args[0]
    assert "%comedy%" in params_arg

# ----------------------------
# Test tri : sort_by et sort_dir
# ----------------------------
@pytest.mark.parametrize(
    "sort_by,sort_dir,expected_order",
    [
        ("vote_average", "ASC", "ORDER BY vote_average ASC"),
        ("popularity", "DESC", "ORDER BY popularity DESC"),
        ("release_date", "ASC", "ORDER BY release_date ASC"),
        ("budget", "DESC", "ORDER BY budget DESC"),
        ("revenue", "ASC", "ORDER BY revenue ASC"),
        ("runtime", "DESC", "ORDER BY runtime DESC"),
        ("invalid", "WRONG", "ORDER BY popularity DESC")  # fallback
    ]
)
def test_search_films_sorting_all(sort_by, sort_dir, expected_order):
    mock_cursor = MagicMock()
    mock_cursor.fetchall.return_value = []
    f = FilmFilters()
    search_films(mock_cursor, f, sort_by=sort_by, sort_dir=sort_dir)
    sql_arg, _ = mock_cursor.execute.call_args[0]
    assert expected_order in sql_arg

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