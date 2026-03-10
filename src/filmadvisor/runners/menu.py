from filmadvisor.data_acces.utils import get_conn, create_db_if_needed
from filmadvisor.runners.search_by_title.movies_search_by_title import search_by_title
from filmadvisor.runners.rankings_basic.rankings_basic_menu import rankings_basic_menu
from filmadvisor.runners.random_movie_suggestion.random_movie_suggestion import RandomMovieSuggestion
from filmadvisor.runners.filters.filters_menu import filters_menu
from filmadvisor.runners.statistical_analytics.analytics_menu import analytics_menu


def menu():
    create_db_if_needed()
    conn = get_conn()
    cursor = conn.cursor()

    try:
        while True:
            print("\n" + "=" * 40)
            print("FILM ADVISOR - MAIN MENU")
            print("=" * 40)
            print("1. Rankings Basic")
            print("2. Search Movies by title")
            print("3. Advanced Filters")
            print("4. Analyses & statistiques")
            print("5. Random Suggestion")
            print("0. Quit")

            choix = input("Choose an option (0-5): ").strip()

            if choix == "1":
                rankings_basic_menu(cursor)

            elif choix == "2":
                search_by_title(cursor)

            elif choix == "3":
                filters_menu(cursor)

            elif choix == "4":
                analytics_menu(cursor)

            elif choix == "5":
                service = RandomMovieSuggestion(cursor)
                movie = service.get_random_movie()

                if movie:
                    print("\nRandom movie suggestion:")
                    print(f"{movie[0]} - Release: {movie[1]} - Rating: {movie[2]} - Runtime: {movie[3]} - Genres: {movie[4]}")
                else:
                    print("No movies available.")

            elif choix == "0":
                print("Goodbye !")
                break

            else:
                print("Invalid choice, please try again.")

    finally:
        cursor.close()
        conn.close()