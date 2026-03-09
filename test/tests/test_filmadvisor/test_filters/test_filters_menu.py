# tests/test_filmadvisor/test_filters/test_filters_menu.py

import sys
import os
import pytest

# Ajouter src au PYTHONPATH pour trouver filmadvisor
sys.path.insert(0, os.path.abspath("src"))

from filmadvisor.runners.filters.filters_menu import (
    _ask_int,
    _ask_float,
    _ask_list,
    _show_current_filters,
    filters_menu
)
from filmadvisor.runners.filters.filters_builder import FilmFilters

# ======================
# Tests simples pour _ask_int, _ask_float, _ask_list
# ======================
def test_ask_int(monkeypatch):
    monkeypatch.setattr("builtins.input", lambda _: "42")
    assert _ask_int("prompt") == 42
    monkeypatch.setattr("builtins.input", lambda _: "")
    assert _ask_int("prompt") is None

def test_ask_float(monkeypatch):
    monkeypatch.setattr("builtins.input", lambda _: "3.14")
    assert _ask_float("prompt") == 3.14
    monkeypatch.setattr("builtins.input", lambda _: "")
    assert _ask_float("prompt") is None

def test_ask_list(monkeypatch):
    monkeypatch.setattr("builtins.input", lambda _: "Action, Comedy ,Drama")
    assert _ask_list("prompt") == ["Action", "Comedy", "Drama"]
    monkeypatch.setattr("builtins.input", lambda _: "")
    assert _ask_list("prompt") is None

# ======================
# Test _show_current_filters (vérifie juste qu'il ne crash pas)
# ======================
def test_show_current_filters(capsys):
    f = FilmFilters(
        title_contains="Matrix",
        year_min=1999,
        vote_min=8.5,
        genres_any=["Action", "Comedy"]
    )
    _show_current_filters(f)
    captured = capsys.readouterr()
    assert "Matrix" in captured.out
    assert "1999" in captured.out
    assert "8.5" in captured.out
    assert "Action" in captured.out

# ======================
# Test minimal de filters_menu
# ======================
def test_filters_menu_exit(monkeypatch):
    """Teste que le menu se ferme correctement sur choix '12' (back)"""
    # Simule que l'utilisateur choisit directement "12" pour sortir
    inputs = iter(["12"])
    monkeypatch.setattr("builtins.input", lambda _: next(inputs))
    # Simule un cursor fictif
    class DummyCursor:
        pass
    filters_menu(DummyCursor())  # Ne doit pas lever d'exception

# ======================
# Test exit du menu (choix '0')
# ======================
def test_filters_menu_quit(monkeypatch):
    inputs = iter(["0"])
    monkeypatch.setattr("builtins.input", lambda _: next(inputs))
    class DummyCursor:
        pass
    with pytest.raises(SystemExit, match="Goodbye !"):
        filters_menu(DummyCursor())