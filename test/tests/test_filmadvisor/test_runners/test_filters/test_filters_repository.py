# tests/test_filmadvisor/test_filters/test_filters_repository.py

import pytest
from unittest.mock import MagicMock
from filmadvisor.runners.filters.filters_repository import search_films
from filmadvisor.runners.filters.filters_builder import FilmFilters

# ======================
# Minimal test for search_films
# ======================
def test_search_films_basic():
    # Create a mock cursor
    mock_cursor = MagicMock()
    
    # Simulate fetchall() from the database
    mock_cursor.fetchall.return_value = [
        (1, "Matrix", "1999-03-31", 8.7, 200.0, 63000000, 460000000, 136, "Action,Sci-Fi")
    ]
    
    # Empty filter
    f = FilmFilters()
    
    result = search_films(mock_cursor, f)
    
    # Verify that cursor.execute was called
    assert mock_cursor.execute.called
    # Verify that fetchall returns our simulated result
    assert result == [
        (1, "Matrix", "1999-03-31", 8.7, 200.0, 63000000, 460000000, 136, "Action,Sci-Fi")
    ]

# ======================
# Test with multiple filters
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
        genres_any=["Action", "Sci-Fi"],
        limit=10,
        offset=0
    )
    
    search_films(mock_cursor, f, sort_by="vote_average", sort_dir="ASC")
    
    # Verify that cursor.execute was called
    assert mock_cursor.execute.called
    
    # Retrieve the SQL query used
    sql_arg, params_arg = mock_cursor.execute.call_args[0]
    
    # Check that certain filters are present in the query
    assert "LOWER(title) LIKE %s" in sql_arg
    assert "EXTRACT(YEAR FROM release_date) >= %s" in sql_arg
    assert "vote_average >= %s" in sql_arg
    assert "(" in sql_arg and "OR" in sql_arg  # Check the genres_any filter
    
    # Verify that the settings are correct 
    assert "%matrix%" in params_arg
    assert 1999 in params_arg
    assert 2000 in params_arg
    assert 8.0 in params_arg
    assert 9.0 in params_arg
    assert "%action%" in params_arg
    assert "%sci-fi%" in params_arg
    assert 10 in params_arg  # limit
    assert 0 in params_arg   # offset

# ======================
# Test that sort_by et sort_dir are correct
# ======================
def test_search_films_sort_defaults_and_invalid():
    mock_cursor = MagicMock()
    mock_cursor.fetchall.return_value = []
    
    f = FilmFilters()
    
    # Valid sort
    search_films(mock_cursor, f, sort_by="vote_average", sort_dir="ASC")
    sql_arg, _ = mock_cursor.execute.call_args[0]
    assert "ORDER BY vote_average ASC" in sql_arg
    
    # Invalide sort -> # Should default to popularity DESC
    search_films(mock_cursor, f, sort_by="invalid", sort_dir="WRONG")
    sql_arg, _ = mock_cursor.execute.call_args[0]
    assert "ORDER BY popularity DESC" in sql_arg