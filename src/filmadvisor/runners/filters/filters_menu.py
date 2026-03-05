from filmadvisor.runners.filters.filters_repository import search_films
from filmadvisor.runners.filters.filters_builder import FilmFilters
from filmadvisor.runners.filters.printing import print_films_table
import sys 


def _show_current_filters(f: FilmFilters):
    def fmt(v):
        return v if v not in (None, [], "") else "—"

    print("\nCurrent filters:")
    print(f"  title_contains    : {fmt(f.title_contains)}")
    print(f"  year_min/year_max : {fmt(f.year_min)} / {fmt(f.year_max)}")
    print(f"  vote_min/vote_max : {fmt(f.vote_min)} / {fmt(f.vote_max)}")
    print(f"  pop_min/pop_max   : {fmt(f.popularity_min)} / {fmt(f.popularity_max)}")
    print(f"  runtime_min/max   : {fmt(f.runtime_min)} / {fmt(f.runtime_max)}")
    print(f"  budget_min/max    : {fmt(f.budget_min)} / {fmt(f.budget_max)}")
    print(f"  revenue_min/max   : {fmt(f.revenue_min)} / {fmt(f.revenue_max)}")
    print(f"  genres_any        : {fmt(f.genres_any)}")
    print(f"  limit/offset      : {f.limit} / {f.offset}")


def _ask_int(prompt: str):
    s = input(prompt).strip()
    return int(s) if s else None


def _ask_float(prompt: str):
    s = input(prompt).strip()
    return float(s) if s else None


def _ask_list(prompt: str):
    s = input(prompt).strip()
    if not s:
        return None
    return [x.strip() for x in s.split(",") if x.strip()]


def filters_menu(cursor):
    f = FilmFilters()

    while True:
        print("\n --- FILTERS MENU ---")

        _show_current_filters(f)

        print("\nActions:")
        print("1. Set title_contains")
        print("2. Set year min/max")
        print("3. Set vote (rating) min/max")
        print("4. Set popularity min/max")
        print("5. Set runtime min/max")
        print("6. Set budget min/max")
        print("7. Set revenue min/max")
        print("8. Set genres_any")
        print("9. Pagination (limit/offset)")
        print("10. Reset all filters")
        print("11. Run search")
        print("12. Back")
        print("0. Quit")

        choice = input("Choice: ").strip()

        if choice == "1":
            val = input("Title contains (empty to remove): ").strip()
            f.title_contains = val or None

        elif choice == "2":
            f.year_min = _ask_int("Year min (empty to remove): ")
            f.year_max = _ask_int("Year max (empty to remove): ")

        elif choice == "3":
            f.vote_min = _ask_float("Vote min (empty to remove): ")
            f.vote_max = _ask_float("Vote max (empty to remove): ")

        elif choice == "4":
            f.popularity_min = _ask_float("Popularity min (empty to remove): ")
            f.popularity_max = _ask_float("Popularity max (empty to remove): ")

        elif choice == "5":
            f.runtime_min = _ask_int("Runtime min (minutes): ")
            f.runtime_max = _ask_int("Runtime max (minutes): ")

        elif choice == "6":
            f.budget_min = _ask_int("Budget min: ")
            f.budget_max = _ask_int("Budget max: ")

        elif choice == "7":
            f.revenue_min = _ask_int("Revenue min: ")
            f.revenue_max = _ask_int("Revenue max: ")

        elif choice == "8":
            f.genres_any = _ask_list("Genres (example: Action,Comedy): ")

        elif choice == "9":
            f.limit = _ask_int("Limit (default 20): ") or 20
            f.offset = _ask_int("Offset (default 0): ") or 0

        elif choice == "10":
            f = FilmFilters()
            print("Filters reset.")

        elif choice == "11":

            sort_by = input(
                "Sort by (popularity, vote_average, release_date, revenue, budget, runtime): "
            ).strip() or "popularity"

            sort_dir = input("Sort direction (ASC/DESC): ").strip().upper() or "DESC"
            if sort_dir not in ("ASC", "DESC"):
                sort_dir = "DESC"

            rows = search_films(cursor, f, sort_by=sort_by, sort_dir=sort_dir)
            print_films_table(rows)

            nav = input("n = next page, p = previous page, other = return: ").strip().lower()

            if nav == "n":
                f.offset += f.limit

            elif nav == "p":
                f.offset = max(0, f.offset - f.limit)

        elif choice == "12":
            break

        elif choice == "0":
            sys.exit("Goodbye ! ")

        else:
            print("Invalid choice.")