# test/tests/test_filmadvisor/test_data_acces/test_schemas/test_movies_schemas.py
import pytest
from filmadvisor.data_acces.schemas.movies_schemas import Film


def test_film_creation():
    film = Film(
        id=1,
        title="Inception",
        release_date="2010-07-16",
        vote_average=8.8,
        popularity=150.0,
        budget=160000000,
        revenue=830000000,
        runtime=148,
        genres=[1, 2, 3]
    )

    assert film.id == 1
    assert film.title == "Inception"
    assert film.release_date == "2010-07-16"
    assert film.vote_average == 8.8
    assert film.popularity == 150.0
    assert film.budget == 160000000
    assert film.revenue == 830000000
    assert film.runtime == 148
    assert film.genres == [1, 2, 3]


def test_film_equality():
    film1 = Film(1, "Inception", "2010-07-16", 8.8, 150.0, 160000000, 830000000, 148, [1,2,3])
    film2 = Film(1, "Inception", "2010-07-16", 8.8, 150.0, 160000000, 830000000, 148, [1,2,3])
    film3 = Film(2, "Avatar", "2009-12-18", 7.9, 200.0, 237000000, 2780000000, 162, [4,5,6])

    assert film1 == film2
    assert film1 != film3


def test_film_repr():
    film = Film(1, "Inception", "2010-07-16", 8.8, 150.0, 160000000, 830000000, 148, [1,2,3])
    repr_str = repr(film)
    assert "Inception" in repr_str
    assert "8.8" in repr_str
    assert "148" in repr_str