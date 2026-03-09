import sys
from pathlib import Path
import pytest
from unittest.mock import Mock, patch
sys.path.append(str(Path(__file__).resolve().parents[2] / "src"))

from filmadvisor.runners.random_movie_suggestion.random_movie_suggestion import RandomMovieSuggestion


@pytest.fixture()
def get_films_sample() -> Generator[list[tuple], None, None]:
    yield [
        ("Inception", "2010-07-16", 8.8, 148, "Sci-Fi"),
        ("Interstellar", "2014-11-07", 8.6, 169, "Sci-Fi"),
    ]


@pytest.fixture()
def mock_cursor(get_films_sample) -> Generator[Mock, None, None]:
    cursor = Mock()
    cursor.fetchall.return_value = get_films_sample
    yield cursor


class TestRandomMovieSuggestion:

    def test_empty_table_returns_none(self):
        cursor = Mock()
        cursor.fetchall.return_value = []

        suggestion = RandomMovieSuggestion(cursor)

        result = suggestion.get_random_movie()

        assert result is None

    def test_execute_query_called(self, mock_cursor):
        suggestion = RandomMovieSuggestion(mock_cursor)

        suggestion.get_random_movie()

        mock_cursor.execute.assert_called_once_with(
            "SELECT title, release_date, vote_average, runtime, genres FROM films"
        )

    def test_return_movie_from_list(self, mock_cursor, get_films_sample):
        suggestion = RandomMovieSuggestion(mock_cursor)

        movie = suggestion.get_random_movie()

        assert movie in get_films_sample

    def test_random_choice_controlled(self, mock_cursor, get_films_sample):
        with patch(
            "filmadvisor.runners.random_movie_suggestion.random_movie_suggestion.random.choice",
            return_value=get_films_sample[0],
        ):
            suggestion = RandomMovieSuggestion(mock_cursor)

            movie = suggestion.get_random_movie()

        assert movie == get_films_sample[0]