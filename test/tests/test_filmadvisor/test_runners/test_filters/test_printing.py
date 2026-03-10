# tests/test_filmadvisor/test_filters/test_printing.py

import pytest
from filmadvisor.runners.filters.printing import print_films_table

def test_print_films_table_empty(capsys):
    # Cas où il n'y a pas de films
    print_films_table([])
    captured = capsys.readouterr()
    assert "No movies found" in captured.out

def test_print_films_table_some_rows(capsys):
    # Simule quelques lignes de films
    rows = [
        (1, "Matrix", "1999-03-31", 8.7, 200.0, 63000000, 460000000, 136, "Action,Sci-Fi"),
        (2, "Inception", "2010-07-16", 8.8, 250.0, 160000000, 829000000, 148, "Action,Sci-Fi,Thriller"),
    ]
    print_films_table(rows)
    captured = capsys.readouterr()
    
    # Vérifie que le titre et l'année des films sont affichés
    assert "Matrix (1999-03-31)" in captured.out
    assert "Inception (2010-07-16)" in captured.out
    
    # Vérifie que certaines informations sont présentes
    assert "rating=8.7" in captured.out
    assert "runtime=148 min" in captured.out
    assert "genres=Action,Sci-Fi" in captured.out