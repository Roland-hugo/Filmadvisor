from __future__ import annotations
from typing import Any, Callable
import sys

def rankings_basic_menu(cursor) -> None:

    
    actions: dict[str, Callable[[Any, int], None]] = {
        "1": show_newest,
        "2": show_oldest,
        "3": show_best_rated,
        "4": show_worst_rated,
        "5": show_longest,
        "6": show_shortest,
    }

    while True:
        print("\n--- RANKINGS - BASIC ---")
        print("1. Newest movies")
        print("2. Oldest movies")
        print("3. Best rated movies")
        print("4. Worst rated movies")
        print("5. Longest movies")
        print("6. Shortest movies")
        print("7. Return")
        print("0. Quit")

        choice = input("Choose an option (0-7): ").strip()

        if choice == "0":
            sys.exit("Goodbye ! ")
       
        if choice == "7":
            return

        if choice not in actions:
            print("Invalid choice. Try again.")
            continue

        top_n = _ask_top_n(default=10, min_n=1, max_n=100)
        actions[choice](cursor, top_n)


def _ask_top_n(default: int = 10, min_n: int = 1, max_n: int = 100) -> int:
    while True:
        s = input(f"How many movies? (default {default}): ").strip()
        if s == "":
            return default
        try:
            n = int(s)
            if n < min_n:
                print(f"Must be >= {min_n}.")
                continue
            if n > max_n:
                print(f"Must be <= {max_n}.")
                continue
            return n
        except ValueError:
            print("Invalid number. Try again.")

def _print_rows(rows: list[tuple[Any, ...]], title: str, metric_name: str) -> None:
    print("\n" + "-" * 80)
    print(title)
    print("-" * 80)

    if not rows:
        print("No results.")
        return

    for i, (fid, name, rdate, metric) in enumerate(rows, start=1):
        rdate_str = str(rdate) if rdate is not None else "-"
        metric_str = "-" if metric is None else metric
        print(f"{i:>2}. [{fid}] {name} | {rdate_str} | {metric_name}={metric_str}")


def show_newest(cursor, n: int = 10) -> None:
    cursor.execute(
         """
        SELECT id, title, release_date, release_date
        FROM films
        WHERE release_date IS NOT NULL
        AND release_date <= CURRENT_DATE
        ORDER BY release_date DESC, id ASC
        LIMIT %s
        """,
        (n,),
    )
    _print_rows(cursor.fetchall(), f"Top {n} - Newest movies", "release_date")


def show_oldest(cursor, n: int = 10) -> None:
    cursor.execute(
        """
        SELECT id, title, release_date, release_date
        FROM films
        WHERE release_date IS NOT NULL
        ORDER BY release_date ASC, id ASC
        LIMIT %s
        """,
        (n,),
    )
    _print_rows(cursor.fetchall(), f"Top {n} - Oldest movies", "release_date")


def show_best_rated(cursor, n: int = 10) -> None:
    cursor.execute(
        """
        SELECT id, title, release_date, vote_average
        FROM films
        WHERE vote_average IS NOT NULL
        ORDER BY vote_average DESC NULLS LAST, id ASC
        LIMIT %s
        """,
        (n,),
    )
    _print_rows(cursor.fetchall(), f"Top {n} - Best rated movies", "vote_average")


def show_worst_rated(cursor, n: int = 10) -> None:
    cursor.execute(
        """
        SELECT id, title, release_date, vote_average
        FROM films
        WHERE vote_average IS NOT NULL
        ORDER BY vote_average ASC NULLS LAST, id ASC
        LIMIT %s
        """,
        (n,),
    )
    _print_rows(cursor.fetchall(), f"Top {n} - Worst rated movies", "vote_average")


def show_longest(cursor, n: int = 10) -> None:
   cursor.execute(
        """
        SELECT id, title, release_date, runtime
        FROM films
        WHERE runtime IS NOT NULL
        AND runtime > 0
        ORDER BY runtime DESC NULLS LAST, id ASC
        LIMIT %s
        """,
        (n,),
    )
   _print_rows(cursor.fetchall(), f"Top {n} - Longest movies", "runtime")


def show_shortest(cursor, n: int = 10) -> None:
    cursor.execute(
        """
        SELECT id, title, release_date, runtime
        FROM films
        WHERE runtime IS NOT NULL
        AND runtime > 0
        ORDER BY runtime ASC NULLS LAST, id ASC
        LIMIT %s
        """,
        (n,),
    )
    _print_rows(cursor.fetchall(), f"Top {n} - Shortest movies", "runtime")