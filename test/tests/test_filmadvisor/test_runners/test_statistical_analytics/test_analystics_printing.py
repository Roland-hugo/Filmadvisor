import pytest
from filmadvisor.runners.statistical_analytics import analytics_printing as printing


def test_print_single_stat(capsys):
    # Test avec float
    printing.print_single_stat("Average rating", 8.5)
    captured = capsys.readouterr().out
    assert "Average rating" in captured
    assert "8.50" in captured

    # Test avec None
    printing.print_single_stat("Average rating", None)
    captured = capsys.readouterr().out
    assert "No data available." in captured

    # Test avec entier
    printing.print_single_stat("Count", 42)
    captured = capsys.readouterr().out
    assert "Count" in captured
    assert "42" in captured


def test_print_movies_count_by_year(capsys):
    # Test avec données
    printing.print_movies_count_by_year([(2020, 10), (2021, 15)])
    captured = capsys.readouterr().out

    assert "Movies count by year" in captured
    assert "2020 : 10 movie(s)" in captured
    assert "2021 : 15 movie(s)" in captured

    # Test sans données
    printing.print_movies_count_by_year([])
    captured = capsys.readouterr().out
    assert "No data available." in captured


def test_print_most_popular_movies(capsys):
    # Test avec résultat
    printing.print_most_popular_movies([("Movie1", "2020", 9.5)])
    captured = capsys.readouterr().out

    assert "Most popular movies" in captured
    assert "1. Movie1 | Release: 2020 | Popularity: 9.5" in captured

    # Test sans résultat
    printing.print_most_popular_movies([])
    captured = capsys.readouterr().out
    assert "No results." in captured


def test_print_roi_movies(capsys):
    # Test avec résultat
    printing.print_roi_movies([("Movie1", "2020", 1000000, 5000000, 5.0)])
    captured = capsys.readouterr().out

    assert "Top ROI Movies" in captured
    assert "1. Movie1 | Release: 2020 | Budget: 1000000 | Revenue: 5000000 | ROI: 5.00" in captured

    # Test sans résultat
    printing.print_roi_movies([])
    captured = capsys.readouterr().out
    assert "No results." in captured

def test_print_top_revenue_movies(capsys):
    printing.print_top_revenue_movies([("Avatar", "2009-12-18", 2900000000)])
    captured = capsys.readouterr().out

    assert "Top revenue movies" in captured
    assert "1. Avatar | Release: 2009-12-18 | Revenue: 2900000000" in captured

    printing.print_top_revenue_movies([])
    captured = capsys.readouterr().out
    assert "No results." in captured


def test_print_hype_traps(capsys):
    printing.print_hype_traps([("Movie X", "2020-01-01", 5.2, 88.4)])
    captured = capsys.readouterr().out

    assert "Hype traps" in captured
    assert "1. Movie X | Release: 2020-01-01 | Rating: 5.2 | Popularity: 88.4" in captured

    printing.print_hype_traps([])
    captured = capsys.readouterr().out
    assert "No results." in captured