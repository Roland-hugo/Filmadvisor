from filmadvisor.data_acces.utils import get_conn, create_db_if_needed
from filmadvisor.runners.search_by_title.movies_search_by_title import search_by_title
#from filmadvisor.features.top import show_top_popular, show_top_rated
#from filmadvisor.filter_menu import filter_menu
#from filmadvisor.features.analytics import analytics_menu
#from filmadvisor.features.random import random_suggestion


def menu():

    create_db_if_needed()   
    conn = get_conn()       
    cursor = conn.cursor()

    try:
        while True:
            print("\n" + "=" * 40)
            print("FILM ADVISOR - MAIN MENU")
            print("=" * 40)
            print("1. Classement ")
            print("2. Search movies by title")
            print("3. Filtres avancés")
            print("4. Analyses & statistiques")
            print("5. Suggestion aléatoire")
            print("0. Quit")

            choix = input("Choose an option (0-5): ").strip()

            if choix == "1":
                search_by_title(cursor)

            elif choix == "0":
                print("Goodbye !")
                break

            else:
                print("Invalid choice, please try again.")

    finally:
        cursor.close()
        conn.close()