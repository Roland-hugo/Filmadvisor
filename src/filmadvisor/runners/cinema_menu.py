from filmadvisor.data_acces.utils import get_conn, create_db_if_needed
#from filmadvisor.features.top import show_top_popular, show_top_rated
#from filmadvisor.features.search import search_by_title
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
            print("FILM ADVISOR - MENU PRINCIPAL")
            print("=" * 40)
            print("1. Classement ")
            print("2. Rechercher un film par titre")
            print("3. Filtres avancés")
            print("4. Analyses & statistiques")
            print("5. Suggestion aléatoire")
            print("0. Quitter")

            choix = input("Choisis une option : ").strip()

            if choix == "1":
                filter_menu(cursor)

            elif choix == "0":
                print("Au revoir")
                break

            else:
                print("❌ Option invalide, merci de choisir un numéro valide.")

    finally:
        cursor.close()
        conn.close()