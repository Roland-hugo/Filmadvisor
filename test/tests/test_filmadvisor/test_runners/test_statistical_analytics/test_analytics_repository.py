# test/tests/test_filmadvisor/test_runners/test_statistical_analytics/test_analytics_repository.py
import pytest
from unittest.mock import Mock
from filmadvisor.runners.statistical_analytics import analytics_repository as repo

@pytest.fixture
def mock_cursor():
    return Mock()

def test_get_average_vote(mock_cursor):
    mock_cursor.fetchone.return_value = [7.5]
    result = repo.get_average_vote(mock_cursor)
    mock_cursor.execute.assert_called_once()
    assert result == 7.5

def test_get_average_runtime(mock_cursor):
    mock_cursor.fetchone.return_value = [120]
    result = repo.get_average_runtime(mock_cursor)
    mock_cursor.execute.assert_called_once()
    assert result == 120

def test_get_average_budget(mock_cursor):
    mock_cursor.fetchone.return_value = [1000000]
    result = repo.get_average_budget(mock_cursor)
    mock_cursor.execute.assert_called_once()
    assert result == 1000000

def test_get_average_revenue(mock_cursor):
    mock_cursor.fetchone.return_value = [5000000]
    result = repo.get_average_revenue(mock_cursor)
    mock_cursor.execute.assert_called_once()
    assert result == 5000000

def test_get_movies_count_by_year(mock_cursor):
    mock_cursor.fetchall.return_value = [(2020, 10), (2021, 15)]
    result = repo.get_movies_count_by_year(mock_cursor)
    mock_cursor.execute.assert_called_once()
    assert result == [(2020, 10), (2021, 15)]

def test_get_most_popular_movies(mock_cursor):
    mock_cursor.fetchall.return_value = [("Movie2", "2021-01-01", 95.5)]
    result = repo.get_most_popular_movies(mock_cursor, limit=1)
    mock_cursor.execute.assert_called_once()
    assert result == [("Movie2", "2021-01-01", 95.5)]

def test_get_best_roi(mock_cursor):
    mock_cursor.fetchall.return_value = [("Movie3", "2022-01-01", 1000, 5000, 4.0)]
    result = repo.get_best_roi(mock_cursor, limit=1)
    mock_cursor.execute.assert_called_once()
    assert result == [("Movie3", "2022-01-01", 1000, 5000, 4.0)]

def test_get_top_revenue_movies(mock_cursor):
    mock_cursor.fetchall.return_value = [("Avatar", "2009-12-18", 2900000000)]
    result = repo.get_top_revenue_movies(mock_cursor, limit=1)

    mock_cursor.execute.assert_called_once()
    assert result == [("Avatar", "2009-12-18", 2900000000)]


def test_get_hype_traps(mock_cursor):
    mock_cursor.fetchall.return_value = [("Movie X", "2020-01-01", 5.2, 88.4)]
    result = repo.get_hype_traps(mock_cursor, limit=1)

    mock_cursor.execute.assert_called_once()
    assert result == [("Movie X", "2020-01-01", 5.2, 88.4)]