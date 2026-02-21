import requests
from filmadvisor.config.settings import API_KEY, NB_PAGES, LANGUAGE

def fetch_movies(api_key=API_KEY, nb_pages=NB_PAGES, language=LANGUAGE):
    all_movies = []
    for page in range(1, nb_pages + 1):
        print(f"Téléchargement page {page}...")
        url = f"https://api.themoviedb.org/3/movie/popular?api_key={api_key}&language={language}&page={page}"
        response = requests.get(url)

        # petit garde-fou (optionnel mais utile)
        if response.status_code != 200:
            print("Erreur HTTP :", response.status_code, response.text)
            break

        data = response.json()
        if "results" not in data:
            print("Erreur API :", data)
            break
        all_movies.extend(data["results"])
    return all_movies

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