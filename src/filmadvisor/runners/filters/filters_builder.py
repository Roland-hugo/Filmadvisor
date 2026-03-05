from dataclasses import dataclass
from typing import Optional, List


@dataclass
class FilmFilters:
    title_contains: Optional[str] = None
    year_min: Optional[int] = None
    year_max: Optional[int] = None

    vote_min: Optional[float] = None
    vote_max: Optional[float] = None

    popularity_min: Optional[float] = None
    popularity_max: Optional[float] = None

    runtime_min: Optional[int] = None
    runtime_max: Optional[int] = None

    budget_min: Optional[int] = None
    budget_max: Optional[int] = None

    revenue_min: Optional[int] = None
    revenue_max: Optional[int] = None

    genres_any: Optional[List[str]] = None

    limit: int = 20
    offset: int = 0


def ask_int(prompt: str):
    value = input(prompt).strip()
    return int(value) if value else None


def ask_float(prompt: str):
    value = input(prompt).strip()
    return float(value) if value else None


def ask_list(prompt: str):
    value = input(prompt).strip()

    if not value:
        return None

    return [x.strip() for x in value.split(",") if x.strip()]


def build_filters_from_cli():

    print("\nLeave empty to skip a filter\n")

    return FilmFilters(

        title_contains=input("Title contains: ").strip() or None,

        year_min=ask_int("Year min: "),
        year_max=ask_int("Year max: "),

        vote_min=ask_float("Vote average min: "),
        vote_max=ask_float("Vote average max: "),

        popularity_min=ask_float("Popularity min: "),
        popularity_max=ask_float("Popularity max: "),

        runtime_min=ask_int("Runtime min (minutes): "),
        runtime_max=ask_int("Runtime max (minutes): "),

        budget_min=ask_int("Budget min: "),
        budget_max=ask_int("Budget max: "),

        revenue_min=ask_int("Revenue min: "),
        revenue_max=ask_int("Revenue max: "),

        genres_any=ask_list("Genres (example: Action,Comedy): "),

        limit=ask_int("Limit (default 20): ") or 20,
        offset=0,
    )