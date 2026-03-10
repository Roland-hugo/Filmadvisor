import pytest
from unittest.mock import Mock
import sys
from filmadvisor.runners.statistical_analytics import analytics_menu as menu

@pytest.fixture
def mock_cursor():
    return Mock()

def test_average_rating(monkeypatch, mock_cursor):
    mock_vote = Mock(return_value=8.5)
    mock_print = Mock()
    mock_exit = Mock()

    monkeypatch.setattr(menu, "get_average_vote", mock_vote)
    monkeypatch.setattr(menu, "print_single_stat", mock_print)
    monkeypatch.setattr(menu.sys, "exit", mock_exit)

    inputs = iter(["1", "10"])  # "1" pour average rating, "10" pour back
    monkeypatch.setattr("builtins.input", lambda _: next(inputs))

    menu.analytics_menu(mock_cursor)
    mock_vote.assert_called_once_with(mock_cursor)
    mock_print.assert_called_once_with("Average rating", 8.5)

def test_average_runtime(monkeypatch, mock_cursor):
    mock_runtime = Mock(return_value=120)
    mock_print = Mock()
    mock_exit = Mock()

    monkeypatch.setattr(menu, "get_average_runtime", mock_runtime)
    monkeypatch.setattr(menu, "print_single_stat", mock_print)
    monkeypatch.setattr(menu.sys, "exit", mock_exit)

    inputs = iter(["2", "10"])
    monkeypatch.setattr("builtins.input", lambda _: next(inputs))

    menu.analytics_menu(mock_cursor)
    mock_runtime.assert_called_once_with(mock_cursor)
    mock_print.assert_called_once_with("Average runtime (minutes)", 120)

def test_movies_count_by_year(monkeypatch, mock_cursor):
    mock_data = Mock(return_value=[(2020, 10), (2021, 15)])
    mock_print = Mock()
    mock_exit = Mock()

    monkeypatch.setattr(menu, "get_movies_count_by_year", mock_data)
    monkeypatch.setattr(menu, "print_movies_count_by_year", mock_print)
    monkeypatch.setattr(menu.sys, "exit", mock_exit)

    inputs = iter(["5", "10"])
    monkeypatch.setattr("builtins.input", lambda _: next(inputs))

    menu.analytics_menu(mock_cursor)
    mock_data.assert_called_once_with(mock_cursor)
    mock_print.assert_called_once_with([(2020, 10), (2021, 15)])

def test_most_popular_movies(monkeypatch, mock_cursor):
    mock_data = Mock(return_value=[("Movie1", "2020", 9.5)])
    mock_print = Mock()
    mock_exit = Mock()

    monkeypatch.setattr(menu, "get_most_popular_movies", mock_data)
    monkeypatch.setattr(menu, "print_most_popular_movies", mock_print)
    monkeypatch.setattr(menu.sys, "exit", mock_exit)

    inputs = iter(["6", "10"])
    monkeypatch.setattr("builtins.input", lambda _: next(inputs))

    menu.analytics_menu(mock_cursor)
    mock_data.assert_called_once_with(mock_cursor)
    mock_print.assert_called_once_with([("Movie1", "2020", 9.5)])

def test_best_roi(monkeypatch, mock_cursor):
    mock_roi = Mock(return_value=[("Movie1", "2020", 1000, 5000, 5.0)])
    mock_print = Mock()
    mock_exit = Mock()

    monkeypatch.setattr(menu, "get_best_roi", mock_roi)
    monkeypatch.setattr(menu, "print_roi_movies", mock_print)
    monkeypatch.setattr(menu.sys, "exit", mock_exit)

    inputs = iter(["7", "10"])
    monkeypatch.setattr("builtins.input", lambda _: next(inputs))

    menu.analytics_menu(mock_cursor)
    mock_roi.assert_called_once_with(mock_cursor)
    mock_print.assert_called_once_with([("Movie1", "2020", 1000, 5000, 5.0)])

def test_invalid_choice(monkeypatch, capsys, mock_cursor):
    mock_exit = Mock()
    monkeypatch.setattr(menu.sys, "exit", mock_exit)

    inputs = iter(["11", "10"])
    monkeypatch.setattr("builtins.input", lambda _: next(inputs))

    menu.analytics_menu(mock_cursor)
    captured = capsys.readouterr()
    assert "Invalid choice, please try again." in captured.out

def test_sys_exit(monkeypatch, mock_cursor):
    def mock_exit():
        raise SystemExit

    monkeypatch.setattr(menu.sys, "exit", mock_exit)

    inputs = iter(["0"])
    monkeypatch.setattr("builtins.input", lambda _: next(inputs))

    # pytest doit s'attendre à SystemExit
    import pytest
    with pytest.raises(SystemExit):
        menu.analytics_menu(mock_cursor)

def test_top_revenue_movies(monkeypatch, mock_cursor):
    mock_data = Mock(return_value=[("Avatar", "2009-12-18", 2900000000)])
    mock_print = Mock()
    mock_exit = Mock()

    monkeypatch.setattr(menu, "get_top_revenue_movies", mock_data)
    monkeypatch.setattr(menu, "print_top_revenue_movies", mock_print)
    monkeypatch.setattr(menu.sys, "exit", mock_exit)

    inputs = iter(["8", "10"])
    monkeypatch.setattr("builtins.input", lambda _: next(inputs))

    menu.analytics_menu(mock_cursor)
    mock_data.assert_called_once_with(mock_cursor)
    mock_print.assert_called_once_with([("Avatar", "2009-12-18", 2900000000)])


def test_hype_traps(monkeypatch, mock_cursor):
    mock_data = Mock(return_value=[("Movie X", "2020-01-01", 5.2, 88.4)])
    mock_print = Mock()
    mock_exit = Mock()

    monkeypatch.setattr(menu, "get_hype_traps", mock_data)
    monkeypatch.setattr(menu, "print_hype_traps", mock_print)
    monkeypatch.setattr(menu.sys, "exit", mock_exit)

    inputs = iter(["9", "10"])
    monkeypatch.setattr("builtins.input", lambda _: next(inputs))

    menu.analytics_menu(mock_cursor)
    mock_data.assert_called_once_with(mock_cursor)
    mock_print.assert_called_once_with([("Movie X", "2020-01-01", 5.2, 88.4)])