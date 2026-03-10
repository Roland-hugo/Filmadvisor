import sys
import os
import pytest

# Ajouter src au PYTHONPATH
sys.path.insert(0, os.path.abspath("src"))

from filmadvisor.runners.filters.filters_menu import (
    _ask_int,
    _ask_float,
    _ask_list,
    _show_current_filters,
    filters_menu,
)

from filmadvisor.runners.filters.filters_builder import FilmFilters


# ======================
# Tests _ask_int
# ======================

def test_ask_int_valid(monkeypatch):
    monkeypatch.setattr("builtins.input", lambda _: "42")
    assert _ask_int("prompt") == 42


def test_ask_int_empty(monkeypatch):
    monkeypatch.setattr("builtins.input", lambda _: "")
    assert _ask_int("prompt") is None


def test_ask_int_invalid(monkeypatch):
    monkeypatch.setattr("builtins.input", lambda _: "abc")
    assert _ask_int("prompt") is None


# ======================
# Tests _ask_float
# ======================

def test_ask_float_valid(monkeypatch):
    monkeypatch.setattr("builtins.input", lambda _: "3.14")
    assert _ask_float("prompt") == 3.14


def test_ask_float_empty(monkeypatch):
    monkeypatch.setattr("builtins.input", lambda _: "")
    assert _ask_float("prompt") is None


def test_ask_float_invalid(monkeypatch):
    monkeypatch.setattr("builtins.input", lambda _: "abc")
    assert _ask_float("prompt") is None


# ======================
# Tests _ask_list
# ======================

def test_ask_list_valid(monkeypatch):
    monkeypatch.setattr("builtins.input", lambda _: "Action, Comedy ,Drama")
    assert _ask_list("prompt") == ["Action", "Comedy", "Drama"]


def test_ask_list_empty(monkeypatch):
    monkeypatch.setattr("builtins.input", lambda _: "")
    assert _ask_list("prompt") is None


def test_ask_list_single(monkeypatch):
    monkeypatch.setattr("builtins.input", lambda _: "Action")
    assert _ask_list("prompt") == ["Action"]


# ======================
# Test affichage filtres
# ======================

def test_show_current_filters(capsys):

    f = FilmFilters(
        title_contains="Matrix",
        year_min=1999,
        vote_min=8.5,
        genres_any=["Action", "Comedy"],
    )

    _show_current_filters(f)

    out = capsys.readouterr().out

    assert "Matrix" in out
    assert "1999" in out
    assert "8.5" in out
    assert "Action" in out


# ======================
# Menu : retour (back)
# ======================

def test_filters_menu_back(monkeypatch):

    inputs = iter(["12"])

    monkeypatch.setattr("builtins.input", lambda _: next(inputs))

    class DummyCursor:
        pass

    filters_menu(DummyCursor())


# ======================
# Menu : invalid choice
# ======================

def test_filters_menu_invalid_choice(monkeypatch, capsys):

    inputs = iter(["99", "12"])

    monkeypatch.setattr("builtins.input", lambda _: next(inputs))

    class DummyCursor:
        pass

    filters_menu(DummyCursor())

    out = capsys.readouterr().out
    assert "Invalid" in out


# ======================
# Menu : quitter
# ======================

def test_filters_menu_quit(monkeypatch):

    inputs = iter(["0"])

    monkeypatch.setattr("builtins.input", lambda _: next(inputs))

    class DummyCursor:
        pass

    with pytest.raises(SystemExit):
        filters_menu(DummyCursor())


# ======================
# Menu : modifier year_min
# ======================

def test_filters_menu_set_year_min(monkeypatch):

    inputs = iter([
        "2",      # choisir year
        "2000",   # year_min
        "",       # year_max
        "12"      # back
    ])

    monkeypatch.setattr("builtins.input", lambda _: next(inputs))

    class DummyCursor:
        pass

    filters_menu(DummyCursor())


# ======================
# Menu : modifier vote_min
# ======================

def test_filters_menu_set_vote_min(monkeypatch):

    inputs = iter([
        "3",     # vote min/max
        "8.5",   # vote_min
        "",      # vote_max
        "12"     # back
    ])

    monkeypatch.setattr("builtins.input", lambda _: next(inputs))

    class DummyCursor:
        pass

    filters_menu(DummyCursor())


# ======================
# Menu : afficher filtres
# ======================

def test_filters_menu_show_filters(monkeypatch):

    inputs = iter([
        "11",  # Run search
        "1",   # Sort by popularity
        "1",   # Descending
        "12"   # Back
    ])

    monkeypatch.setattr("builtins.input", lambda _: next(inputs))

    class DummyCursor:
        def execute(self, *args, **kwargs):
            pass

        def fetchall(self):
            return []

    filters_menu(DummyCursor())

# ======================
# Menu : reset filters
# ======================

def test_filters_menu_reset(monkeypatch):

    inputs = iter([
        "10",  # reset
        "12"   # back
    ])

    monkeypatch.setattr("builtins.input", lambda _: next(inputs))

    class DummyCursor:
        pass

    filters_menu(DummyCursor())