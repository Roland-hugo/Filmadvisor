from unittest.mock import Mock
import filmadvisor.runners.menu as menu_module
import builtins


def _setup_common(monkeypatch):
    mock_create_db_if_needed = Mock()
    mock_conn = Mock()
    mock_cursor = Mock()
    mock_conn.cursor.return_value = mock_cursor

    monkeypatch.setattr(menu_module, "create_db_if_needed", mock_create_db_if_needed)
    monkeypatch.setattr(menu_module, "get_conn", Mock(return_value=mock_conn))

    return mock_create_db_if_needed, mock_conn, mock_cursor


def test_menu_choice_1_calls_rankings_basic_menu(monkeypatch):
    _, mock_conn, mock_cursor = _setup_common(monkeypatch)

    mock_rankings_basic_menu = Mock()
    monkeypatch.setattr(menu_module, "rankings_basic_menu", mock_rankings_basic_menu)
    monkeypatch.setattr(menu_module, "search_by_title", Mock())
    monkeypatch.setattr(menu_module, "filters_menu", Mock())
    monkeypatch.setattr(menu_module, "analytics_menu", Mock())
    monkeypatch.setattr(menu_module, "RandomMovieSuggestion", Mock())

    # Patch correct de input
    inputs = iter(["1", "0"])
    monkeypatch.setattr(builtins, "input", lambda _: next(inputs))

    menu_module.menu()

    mock_rankings_basic_menu.assert_called_once_with(mock_cursor)
    mock_cursor.close.assert_called_once()
    mock_conn.close.assert_called_once()


def test_menu_choice_2_calls_search_by_title(monkeypatch):
    _, mock_conn, mock_cursor = _setup_common(monkeypatch)

    mock_search_by_title = Mock()
    monkeypatch.setattr(menu_module, "rankings_basic_menu", Mock())
    monkeypatch.setattr(menu_module, "search_by_title", mock_search_by_title)
    monkeypatch.setattr(menu_module, "filters_menu", Mock())
    monkeypatch.setattr(menu_module, "analytics_menu", Mock())
    monkeypatch.setattr(menu_module, "RandomMovieSuggestion", Mock())

    inputs = iter(["2", "0"])
    monkeypatch.setattr(builtins, "input", lambda _: next(inputs))

    menu_module.menu()

    mock_search_by_title.assert_called_once_with(mock_cursor)
    mock_cursor.close.assert_called_once()
    mock_conn.close.assert_called_once()


def test_menu_choice_3_calls_filters_menu(monkeypatch):
    _, mock_conn, mock_cursor = _setup_common(monkeypatch)

    mock_filters_menu = Mock()
    monkeypatch.setattr(menu_module, "rankings_basic_menu", Mock())
    monkeypatch.setattr(menu_module, "search_by_title", Mock())
    monkeypatch.setattr(menu_module, "filters_menu", mock_filters_menu)
    monkeypatch.setattr(menu_module, "analytics_menu", Mock())
    monkeypatch.setattr(menu_module, "RandomMovieSuggestion", Mock())

    inputs = iter(["3", "0"])
    monkeypatch.setattr(builtins, "input", lambda _: next(inputs))

    menu_module.menu()

    mock_filters_menu.assert_called_once_with(mock_cursor)
    mock_cursor.close.assert_called_once()
    mock_conn.close.assert_called_once()


def test_menu_choice_4_calls_analytics_menu(monkeypatch):
    _, mock_conn, mock_cursor = _setup_common(monkeypatch)

    mock_analytics_menu = Mock()
    monkeypatch.setattr(menu_module, "rankings_basic_menu", Mock())
    monkeypatch.setattr(menu_module, "search_by_title", Mock())
    monkeypatch.setattr(menu_module, "filters_menu", Mock())
    monkeypatch.setattr(menu_module, "analytics_menu", mock_analytics_menu)
    monkeypatch.setattr(menu_module, "RandomMovieSuggestion", Mock())

    inputs = iter(["4", "0"])
    monkeypatch.setattr(builtins, "input", lambda _: next(inputs))

    menu_module.menu()

    mock_analytics_menu.assert_called_once_with(mock_cursor)
    mock_cursor.close.assert_called_once()
    mock_conn.close.assert_called_once()


def test_menu_choice_5_prints_random_movie(monkeypatch, capsys):
    _, mock_conn, mock_cursor = _setup_common(monkeypatch)

    mock_service = Mock()
    mock_service.get_random_movie.return_value = (
        "Inception",
        "2010-07-16",
        8.8,
        148,
        "Sci-Fi",
    )
    mock_random_movie_suggestion_class = Mock(return_value=mock_service)

    monkeypatch.setattr(menu_module, "rankings_basic_menu", Mock())
    monkeypatch.setattr(menu_module, "search_by_title", Mock())
    monkeypatch.setattr(menu_module, "filters_menu", Mock())
    monkeypatch.setattr(menu_module, "analytics_menu", Mock())
    monkeypatch.setattr(menu_module, "RandomMovieSuggestion", mock_random_movie_suggestion_class)

    inputs = iter(["5", "0"])
    monkeypatch.setattr(builtins, "input", lambda _: next(inputs))

    menu_module.menu()

    out = capsys.readouterr().out
    assert "Random movie suggestion:" in out
    assert "Inception" in out
    mock_random_movie_suggestion_class.assert_called_once_with(mock_cursor)
    mock_service.get_random_movie.assert_called_once()
    mock_cursor.close.assert_called_once()
    mock_conn.close.assert_called_once()


def test_menu_choice_5_with_no_movie(monkeypatch, capsys):
    _, mock_conn, mock_cursor = _setup_common(monkeypatch)

    mock_service = Mock()
    mock_service.get_random_movie.return_value = None
    mock_random_movie_suggestion_class = Mock(return_value=mock_service)

    monkeypatch.setattr(menu_module, "rankings_basic_menu", Mock())
    monkeypatch.setattr(menu_module, "search_by_title", Mock())
    monkeypatch.setattr(menu_module, "filters_menu", Mock())
    monkeypatch.setattr(menu_module, "analytics_menu", Mock())
    monkeypatch.setattr(menu_module, "RandomMovieSuggestion", mock_random_movie_suggestion_class)

    inputs = iter(["5", "0"])
    monkeypatch.setattr(builtins, "input", lambda _: next(inputs))

    menu_module.menu()

    out = capsys.readouterr().out
    assert "No movies available." in out
    mock_cursor.close.assert_called_once()
    mock_conn.close.assert_called_once()


def test_menu_invalid_choice_then_quit(monkeypatch, capsys):
    _, mock_conn, mock_cursor = _setup_common(monkeypatch)

    monkeypatch.setattr(menu_module, "rankings_basic_menu", Mock())
    monkeypatch.setattr(menu_module, "search_by_title", Mock())
    monkeypatch.setattr(menu_module, "filters_menu", Mock())
    monkeypatch.setattr(menu_module, "analytics_menu", Mock())
    monkeypatch.setattr(menu_module, "RandomMovieSuggestion", Mock())

    inputs = iter(["99", "0"])
    monkeypatch.setattr(builtins, "input", lambda _: next(inputs))

    menu_module.menu()

    out = capsys.readouterr().out
    assert "Invalid choice, please try again." in out
    assert "Goodbye" in out
    mock_cursor.close.assert_called_once()
    mock_conn.close.assert_called_once()


def test_menu_choice_0_quits(monkeypatch, capsys):
    _, mock_conn, mock_cursor = _setup_common(monkeypatch)

    monkeypatch.setattr(menu_module, "rankings_basic_menu", Mock())
    monkeypatch.setattr(menu_module, "search_by_title", Mock())
    monkeypatch.setattr(menu_module, "filters_menu", Mock())
    monkeypatch.setattr(menu_module, "analytics_menu", Mock())
    monkeypatch.setattr(menu_module, "RandomMovieSuggestion", Mock())

    inputs = iter(["0"])
    monkeypatch.setattr(builtins, "input", lambda _: next(inputs))

    menu_module.menu()

    out = capsys.readouterr().out
    assert "Goodbye" in out
    mock_cursor.close.assert_called_once()
    mock_conn.close.assert_called_once()