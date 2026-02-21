from filmadvisor.data_acces.utils import create_db_if_needed, create_db
from filmadvisor.data_acces.loaders.movies_loaders import fetch_movies, insert_movies
from filmadvisor.runners.cinema_menu import menu


def main():
    # Création de la base si elle n'existe pas
    create_db_if_needed()

    # Connexion + création table si besoin
    conn, cursor = create_db()

    # Vérifie si la table contient déjà des films
    cursor.execute("SELECT COUNT(*) FROM films")
    nb_films = cursor.fetchone()[0]

    if nb_films == 0:
        print("Base vide, téléchargement des films...")
        movies = fetch_movies()
        insert_movies(cursor, conn, movies)
    else:
        print("La base contient déjà des films.")

    conn.close()

    # Lancement du menu
    menu()


if __name__ == "__main__":
    main()