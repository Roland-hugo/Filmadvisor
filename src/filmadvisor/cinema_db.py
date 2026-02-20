import requests
import sqlite3
import os

API_KEY = "92c9213880b8e363d724245ea701aa1b" 
DB_PATH = "films.db"

# Supprime l'ancienne base si elle existe
if os.path.exists(DB_PATH):
    os.remove(DB_PATH)

def fetch_movies(api_key, nb_pages=25):
    all_movies = []

    for page in range(1, nb_pages + 1):
        print(f"Téléchargement page {page}...")
        url = f"https://api.themoviedb.org/3/movie/popular?api_key={api_key}&language=fr&page={page}"
        response = requests.get(url)
        data = response.json()

        if "results" not in data:
            print("Erreur API :", data)
            break

        all_movies.extend(data["results"])

    return all_movies

def create_db():
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS films (
        id INTEGER PRIMARY KEY,
        title TEXT,
        release_date TEXT,
        vote_average REAL,
        popularity REAL,
        budget INTEGER,
        revenue INTEGER,
        runtime INTEGER,
        genres TEXT
    )
    """)
    conn.commit()
    return conn, cursor

def insert_movies(cursor, conn, movies):
    for movie in movies:
        # Certaines informations peuvent être manquantes
        cursor.execute("""
        INSERT OR REPLACE INTO films 
        (id, title, release_date, vote_average, popularity, budget, revenue, runtime, genres)
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
        """, (
            movie.get("id"),
            movie.get("title"),
            movie.get("release_date"),
            movie.get("vote_average"),
            movie.get("popularity"),
            movie.get("budget", 0),
            movie.get("revenue", 0),
            movie.get("runtime", 0),
            str(movie.get("genre_ids", []))  
        ))
    conn.commit()
    cursor.execute("SELECT COUNT(*) FROM films")
    print("Nombre total de films dans la base :", cursor.fetchone()[0])

def main():
    print("Chemin de la base :", os.path.abspath(DB_PATH))
    movies = fetch_movies(API_KEY, nb_pages=50)

    if not movies:
        print("Aucun film récupéré. Vérifie ta clé API.")
        return

    conn, cursor = create_db()
    insert_movies(cursor, conn, movies)
    conn.close()
    print("Base remplie avec succès.")

if __name__ == "__main__":
    main()
