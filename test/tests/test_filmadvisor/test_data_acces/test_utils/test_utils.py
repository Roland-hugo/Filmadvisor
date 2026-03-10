import pytest

from unittest.mock import Mock

import filmadvisor.data_acces.utils as db


def test_get_conn(monkeypatch):
    mock_connect = Mock()
    monkeypatch.setattr(db.psycopg, "connect", mock_connect)

    db.get_conn()

    mock_connect.assert_called_once()


def test_create_db(monkeypatch):
    mock_conn = Mock()
    mock_cursor = Mock()

    mock_conn.cursor.return_value = mock_cursor

    monkeypatch.setattr(db, "get_conn", lambda: mock_conn)
    monkeypatch.setattr(db, "CREATE_TABLE_FILMS", "CREATE TABLE films(id INT)")

    conn, cursor = db.create_db()

    mock_cursor.execute.assert_called_once_with("CREATE TABLE films(id INT)")
    mock_conn.commit.assert_called_once()

    assert conn == mock_conn
    assert cursor == mock_cursor


def test_create_db_if_needed_table_exists(monkeypatch, capsys):
    mock_conn = Mock()
    mock_cursor = Mock()

    mock_conn.cursor.return_value = mock_cursor
    mock_cursor.fetchone.return_value = [True]

    monkeypatch.setattr(db, "get_conn", lambda: mock_conn)

    db.create_db_if_needed()

    mock_cursor.execute.assert_called_once()
    mock_conn.commit.assert_not_called()

    out = capsys.readouterr().out
    assert "Table films already exists." in out


def test_create_db_if_needed_table_missing(monkeypatch, capsys):
    mock_conn = Mock()
    mock_cursor = Mock()

    mock_conn.cursor.return_value = mock_cursor
    mock_cursor.fetchone.return_value = [False]

    monkeypatch.setattr(db, "get_conn", lambda: mock_conn)
    monkeypatch.setattr(db, "CREATE_TABLE_FILMS", "CREATE TABLE films(id INT)")

    db.create_db_if_needed()

    assert mock_cursor.execute.call_count == 2
    mock_conn.commit.assert_called_once()

    out = capsys.readouterr().out
    assert "Table films created." in out