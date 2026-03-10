# tests/test_filters_builder.py
import pytest
import sys
import os
sys.path.append(os.path.abspath("src"))
from filmadvisor.runners.filters.filters_builder import (
    FilmFilters,
    ask_int,
    ask_float,
    ask_list,
    build_filters_from_cli,
)

# ======================
# Tests unitaires simples
# ======================

def test_filmfilters_defaults():
    filters = FilmFilters()
    assert filters.title_contains is None
    assert filters.limit == 20
    assert filters.offset == 0
    assert filters.genres_any is None

# ======================
# Tests pour les fonctions ask_*
# ======================

def test_ask_int(monkeypatch):
    # Simule input "42"
    monkeypatch.setattr("builtins.input", lambda _: "42")
    assert ask_int("prompt") == 42
    
    # Simule input vide
    monkeypatch.setattr("builtins.input", lambda _: "")
    assert ask_int("prompt") is None

def test_ask_float(monkeypatch):
    # Simule input "3.14"
    monkeypatch.setattr("builtins.input", lambda _: "3.14")
    assert ask_float("prompt") == 3.14
    
    # Simule input vide
    monkeypatch.setattr("builtins.input", lambda _: "")
    assert ask_float("prompt") is None

def test_ask_list(monkeypatch):
    # Simule input "Action, Comedy ,Drama"
    monkeypatch.setattr("builtins.input", lambda _: "Action, Comedy ,Drama")
    assert ask_list("prompt") == ["Action", "Comedy", "Drama"]
    
    # Simule input vide
    monkeypatch.setattr("builtins.input", lambda _: "")
    assert ask_list("prompt") is None

# ======================
# Test build_filters_from_cli
# ======================

def test_build_filters_from_cli(monkeypatch):
    # Liste des réponses simulées pour chaque input dans l'ordre
    inputs = iter([
        "Matrix",  # title_contains
        "1999",    # year_min
        "2003",    # year_max
        "8.5",     # vote_min
        "9.0",     # vote_max
        "150.0",   # popularity_min
        "300.0",   # popularity_max
        "120",     # runtime_min
        "150",     # runtime_max
        "10000000",# budget_min
        "50000000",# budget_max
        "1000000", # revenue_min
        "5000000", # revenue_max
        "Action,Comedy", # genres_any
        "50"       # limit
    ])
    monkeypatch.setattr("builtins.input", lambda _: next(inputs))
    
    filters = build_filters_from_cli()
    
    assert filters.title_contains == "Matrix"
    assert filters.year_min == 1999
    assert filters.year_max == 2003
    assert filters.vote_min == 8.5
    assert filters.vote_max == 9.0
    assert filters.popularity_min == 150.0
    assert filters.popularity_max == 300.0
    assert filters.runtime_min == 120
    assert filters.runtime_max == 150
    assert filters.budget_min == 10000000
    assert filters.budget_max == 50000000
    assert filters.revenue_min == 1000000
    assert filters.revenue_max == 5000000
    assert filters.genres_any == ["Action", "Comedy"]
    assert filters.limit == 50

def test_minimal():
    assert True