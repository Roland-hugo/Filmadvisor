from data_acces import create_db_if_needed, create_db, fetch_movies, insert_movies

def main():
    create_db_if_needed()
    conn, cursor = create_db()
    movies = fetch_movies()
    insert_movies(cursor, conn, movies)
    conn.close()

if __name__ == "__main__":
    main()
