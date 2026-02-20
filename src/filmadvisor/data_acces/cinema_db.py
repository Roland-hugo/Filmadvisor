# src/filmadvisor/data_access/cinema_db.py
import requests
import sqlite3
import os
from filmadvisor.config.constants import API_KEY, DB_PATH, NB_PAGES, LANGUAGE

def fetch_movies(api_key=API_KEY, nb_pages=NB_PAGES, language=LANGUAGE):
    """Télécharge les films populaires depuis TMDb"""
    all_movies = []

    for page in range(1, nb_pages + 1):
        print(f"Téléchargement page {page}...")
        url = f"https://api.themoviedb.org/3/movie/popular?api_key={api_key}&language={language}&page={page}"
        response = requests.get(url)
        data = response.json()

        if "results" not in data:
            print("Erreur API :", data)
            break

        all_movies.extend(data["results"])

    return all_movies

def create_db():
    """Crée la base si elle n'existe pas"""
    os.makedirs(os.path.dirname(DB_PATH), exist_ok=True)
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
    """Insère la liste de films dans la base"""
    for movie in movies:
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

def create_db_if_needed():
    """Crée la DB vide si elle n'existe pas"""
    if not os.path.exists(DB_PATH):
        print("Base non trouvée, création de la DB...")
        conn, cursor = create_db()
        conn.close()
        print("Base créée :", DB_PATH)
    else:
        print("Base existante :", DB_PATH)
