from unittest.mock import Mock
import filmadvisor.__main__ as main_module


def test_main_when_database_is_empty(monkeypatch):
    mock_create_db_if_needed = Mock()
    mock_fetch_movies = Mock(return_value=[{"id": 1}, {"id": 2}])
    mock_insert_movies = Mock()
    mock_menu = Mock()

    mock_conn = Mock()
    mock_cursor = Mock()
    mock_cursor.fetchone.return_value = [0]

    mock_create_db = Mock(return_value=(mock_conn, mock_cursor))

    monkeypatch.setattr(main_module, "create_db_if_needed", mock_create_db_if_needed)
    monkeypatch.setattr(main_module, "create_db", mock_create_db)
    monkeypatch.setattr(main_module, "fetch_movies", mock_fetch_movies)
    monkeypatch.setattr(main_module, "insert_movies", mock_insert_movies)
    monkeypatch.setattr(main_module, "menu", mock_menu)

    main_module.main()

    mock_create_db_if_needed.assert_called_once()
    mock_create_db.assert_called_once()
    mock_cursor.execute.assert_called_with("SELECT COUNT(*) FROM films")
    mock_fetch_movies.assert_called_once()
    mock_insert_movies.assert_called_once_with(
        mock_cursor,
        mock_conn,
        [{"id": 1}, {"id": 2}],
    )
    mock_cursor.close.assert_called_once()
    mock_conn.close.assert_called_once()
    mock_menu.assert_called_once()


def test_main_when_database_is_not_empty(monkeypatch):
    mock_create_db_if_needed = Mock()
    mock_fetch_movies = Mock()
    mock_insert_movies = Mock()
    mock_menu = Mock()

    mock_conn = Mock()
    mock_cursor = Mock()
    mock_cursor.fetchone.return_value = [10]

    mock_create_db = Mock(return_value=(mock_conn, mock_cursor))

    monkeypatch.setattr(main_module, "create_db_if_needed", mock_create_db_if_needed)
    monkeypatch.setattr(main_module, "create_db", mock_create_db)
    monkeypatch.setattr(main_module, "fetch_movies", mock_fetch_movies)
    monkeypatch.setattr(main_module, "insert_movies", mock_insert_movies)
    monkeypatch.setattr(main_module, "menu", mock_menu)

    main_module.main()

    mock_create_db_if_needed.assert_called_once()
    mock_create_db.assert_called_once()
    mock_cursor.execute.assert_called_with("SELECT COUNT(*) FROM films")
    mock_fetch_movies.assert_not_called()
    mock_insert_movies.assert_not_called()
    mock_cursor.close.assert_called_once()
    mock_conn.close.assert_called_once()
    mock_menu.assert_called_once()