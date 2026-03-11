# test/tests/test_filmadvisor/test_data_acces/test_tables/test_create_table_films.py
import sqlite3
import pytest
from filmadvisor.data_acces.tables.movies_tables import CREATE_TABLE_FILMS


def test_create_table_films_type():
    """Check that CREATE_TABLE_FILMS is a string"""
    assert isinstance(CREATE_TABLE_FILMS, str)


def test_create_table_films_content():
    """Check that the query contains all expected columns"""
    expected_columns = [
        "id INTEGER PRIMARY KEY",
        "title TEXT",
        "release_date DATE",
        "vote_average REAL",
        "popularity REAL",
        "budget INTEGER",
        "revenue INTEGER",
        "runtime INTEGER",
        "genres TEXT"
    ]

    for col in expected_columns:
        assert col in CREATE_TABLE_FILMS


def test_create_table_films_syntax():
    """Check that the query starts with CREATE TABLE"""
    assert CREATE_TABLE_FILMS.strip().upper().startswith("CREATE TABLE")


def test_create_table_films_executes():
    """
    Check that the query executes correctly in an in-memory SQLite database
    and that all columns are created.
    """
    conn = sqlite3.connect(":memory:")
    cursor = conn.cursor()
    cursor.execute(CREATE_TABLE_FILMS)

    cursor.execute("PRAGMA table_info(films);")
    columns = [info[1] for info in cursor.fetchall()]

    expected_columns = [
        "id",
        "title",
        "release_date",
        "vote_average",
        "popularity",
        "budget",
        "revenue",
        "runtime",
        "genres"
    ]

    assert columns == expected_columns

    conn.close()