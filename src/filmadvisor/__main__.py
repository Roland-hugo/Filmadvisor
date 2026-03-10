from filmadvisor.data_acces.utils import create_db_if_needed, create_db
from filmadvisor.data_acces.loaders.movies_loaders import insert_movies, fetch_movies
from filmadvisor.runners.menu import menu


def main():

    # Create the table if it does not exist
    create_db_if_needed()

    # Connect and create the table if needed
    conn, cursor = create_db()

    # Check if the table already contains movies
    cursor.execute("SELECT COUNT(*) FROM films")
    nb_films = cursor.fetchone()[0]    

    if nb_films == 0:
        print("Database is empty, downloading movies...")
        movies = fetch_movies()
        insert_movies(cursor, conn, movies)
    else:
        print("Database already contains films.")

    cursor.close()
    conn.close()
    
    menu()


if __name__ == "__main__":
    main()