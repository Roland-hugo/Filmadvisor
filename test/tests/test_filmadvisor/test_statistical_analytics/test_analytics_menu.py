# test/tests/test_filmadvisor/test_statistical_analytics/test_analytics_menu.py

import sys
from pathlib import Path
import pytest
from unittest.mock import Mock

# --- Ajouter src au sys.path pour que filmadvisor soit importable ---
src_path = Path(__file__).resolve().parents[4] / "src"
if str(src_path) not in sys.path:
    sys.path.insert(0, str(src_path))

# --- Importer le module à tester ---
import filmadvisor.runners.statistical_analytics.analytics_menu as menu


# --------------------- TESTS ---------------------

def test_average_rating(monkeypatch):
    mock_vote = Mock(return_value=8.5)
    mock_print = Mock()
    mock_exit = Mock()

    # patcher les fonctions/statistiques
    monkeypatch.setattr(menu, "get_average_vote", mock_vote)
    monkeypatch.setattr(menu, "print_single_stat", mock_print)
    monkeypatch.setattr(menu.sys, "exit", mock_exit)

    # input = option 1 (Average rating)
    inputs = iter(["1", "0"])
    monkeypatch.setattr("builtins.input", lambda _: next(inputs))

    menu.analytics_menu()

    mock_vote.assert_called_once()
    mock_print.assert_called_once_with("Average rating", 8.5)


def test_average_runtime(monkeypatch):
    mock_runtime = Mock(return_value=120)
    mock_print = Mock()
    mock_exit = Mock()

    monkeypatch.setattr(menu, "get_average_runtime", mock_runtime)
    monkeypatch.setattr(menu, "print_single_stat", mock_print)
    monkeypatch.setattr(menu.sys, "exit", mock_exit)

    inputs = iter(["2", "0"])
    monkeypatch.setattr("builtins.input", lambda _: next(inputs))

    menu.analytics_menu()

    mock_runtime.assert_called_once()
    mock_print.assert_called_once_with("Average runtime (minutes)", 120)


def test_movies_count_by_year(monkeypatch):
    mock_data = Mock(return_value=[(2020, 10), (2021, 15)])
    mock_print = Mock()
    mock_exit = Mock()

    monkeypatch.setattr(menu, "get_movies_count_by_year", mock_data)
    monkeypatch.setattr(menu, "print_movies_count_by_year", mock_print)
    monkeypatch.setattr(menu.sys, "exit", mock_exit)

    inputs = iter(["5", "0"])
    monkeypatch.setattr("builtins.input", lambda _: next(inputs))

    menu.analytics_menu()

    mock_data.assert_called_once()
    mock_print.assert_called_once()


def test_best_roi(monkeypatch):
    mock_roi = Mock(return_value=[("Movie1", 5.2)])
    mock_print = Mock()
    mock_exit = Mock()

    monkeypatch.setattr(menu, "get_best_roi", mock_roi)
    monkeypatch.setattr(menu, "print_roi_movies", mock_print)
    monkeypatch.setattr(menu.sys, "exit", mock_exit)

    inputs = iter(["6", "0"])
    monkeypatch.setattr("builtins.input", lambda _: next(inputs))

    menu.analytics_menu()

    mock_roi.assert_called_once()
    mock_print.assert_called_once()


def test_invalid_choice(monkeypatch, capsys):
    mock_exit = Mock()
    monkeypatch.setattr(menu.sys, "exit", mock_exit)

    # input invalide puis quitter
    inputs = iter(["9", "0"])
    monkeypatch.setattr("builtins.input", lambda _: next(inputs))

    menu.analytics_menu()

    captured = capsys.readouterr()
    assert "Invalid choice" in captured.out
    mock_exit.assert_called_once()