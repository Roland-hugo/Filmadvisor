import pytest
import sys
import os
sys.path.append(os.path.abspath("."))
from unittest.mock import MagicMock
from filmadvisor.runners.rankings_basic.rankings_basic_menu import (
    rankings_basic_menu,
    _ask_top_n,
    _print_rows,
    show_newest,
    show_oldest,
    show_best_rated,
    show_worst_rated,
    show_longest,
    show_shortest
)

# ----------------------------
# ----------------------------
def fake_cursor():
    cursor = MagicMock()
    cursor.fetchall.return_value = [
        ("Movie A", "2024-01-01", 8.0, 120, "Drama")
    ]
    return cursor

# ----------------------------
# Tests _ask_top_n
# ----------------------------
def test_ask_top_n_default(monkeypatch):
    monkeypatch.setattr("builtins.input", lambda _: "")
    assert _ask_top_n() == 10

def test_ask_top_n_valid(monkeypatch):
    monkeypatch.setattr("builtins.input", lambda _: "5")
    assert _ask_top_n() == 5

def test_ask_top_n_invalid_then_valid(monkeypatch):
    inputs = iter(["abc", "0", "3"])
    monkeypatch.setattr("builtins.input", lambda _: next(inputs))
    assert _ask_top_n(min_n=1) == 3

def test_ask_top_n_too_high(monkeypatch):
    inputs = iter(["999", "50"])
    monkeypatch.setattr("builtins.input", lambda _: next(inputs))
    assert _ask_top_n(max_n=100) == 50

# ----------------------------
# Tests _print_rows
# ----------------------------
def test_print_rows_full_and_none(capsys):
    rows = [
        ("Film A", "2020-01-01", 7.5, 120, "Action"),
        ("Film B", None, None, None, None)
    ]
    _print_rows(rows, "Test ranking", "metric")
    captured = capsys.readouterr()
    assert "Test ranking" in captured.out
    assert "Film A" in captured.out
    assert "120 min" in captured.out
    assert "-" in captured.out  # Film B

def test_print_rows_empty(capsys):
    _print_rows([], "Empty ranking", "metric")
    captured = capsys.readouterr()
    assert "No results." in captured.out

# ----------------------------
# Tests show_*
# ----------------------------
def test_show_newest_and_oldest():
    cursor = fake_cursor()
    show_newest(cursor, 5)
    query = cursor.execute.call_args[0][0]
    assert "ORDER BY release_date DESC" in query

    cursor = fake_cursor()
    show_oldest(cursor, 5)
    query = cursor.execute.call_args[0][0]
    assert "ORDER BY release_date ASC" in query

def test_show_best_and_worst_rated():
    cursor = fake_cursor()
    show_best_rated(cursor, 5)
    query = cursor.execute.call_args[0][0]
    assert "ORDER BY vote_average DESC" in query

    cursor = fake_cursor()
    show_worst_rated(cursor, 5)
    query = cursor.execute.call_args[0][0]
    assert "ORDER BY vote_average ASC" in query

def test_show_longest_and_shortest():
    cursor = fake_cursor()
    show_longest(cursor, 5)
    query = cursor.execute.call_args[0][0]
    assert "ORDER BY runtime DESC" in query

    cursor = fake_cursor()
    show_shortest(cursor, 5)
    query = cursor.execute.call_args[0][0]
    assert "ORDER BY runtime ASC" in query

# ----------------------------
# Tests rankings_basic_menu
# ----------------------------
def test_menu_quit(monkeypatch):
    monkeypatch.setattr("builtins.input", lambda _: "0")
    with pytest.raises(SystemExit):
        rankings_basic_menu(fake_cursor())

def test_menu_back(monkeypatch):
    monkeypatch.setattr("builtins.input", lambda _: "7")
    rankings_basic_menu(fake_cursor())

def test_menu_invalid_then_valid(monkeypatch):
    inputs = iter([
        "999",  # choix invalide
        "1",    # choix valide (show_newest)
        "",     # top_n default
        "7"     # sortir du menu
    ])
    monkeypatch.setattr("builtins.input", lambda _: next(inputs))
    cursor = fake_cursor()
    rankings_basic_menu(cursor)

    # Vérifie que show_newest a été appelé
    query = cursor.execute.call_args[0][0]
    assert "ORDER BY release_date DESC" in query