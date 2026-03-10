# test/tests/test_filmadvisor/test_data_acces/test_tables/test_create_table_films.py
import sqlite3
import pytest
from filmadvisor.data_acces.tables.movies_tables import CREATE_TABLE_FILMS


def test_create_table_films_type():
    """Vérifie que CREATE_TABLE_FILMS est une chaîne de caractères"""
    assert isinstance(CREATE_TABLE_FILMS, str)


def test_create_table_films_content():
    """Vérifie que la requête contient toutes les colonnes attendues"""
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
    """Vérifie que la requête commence par CREATE TABLE"""
    assert CREATE_TABLE_FILMS.strip().upper().startswith("CREATE TABLE")


def test_create_table_films_executes():
    """
    Vérifie que la requête s'exécute correctement dans une base SQLite en mémoire
    et que toutes les colonnes sont créées.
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