import requests
from filmadvisor.config.settings import API_KEY, NB_PAGES, LANGUAGE
from filmadvisor.config.constants import API_BASE_URL


def fetch_movies(nb_pages: int | None = None):
    
    pages = nb_pages if nb_pages is not None else NB_PAGES
    all_movies = []

    url = f"{API_BASE_URL}/movie/popular"

    for page in range(1, pages + 1):
        params = {
            "api_key": API_KEY,
            "language": LANGUAGE,
            "page": page,
        }

        r = requests.get(url, params=params, timeout=20)
        r.raise_for_status()
        data = r.json()

        results = data.get("results", [])
        all_movies.extend(results)

    return all_movies


def insert_movies(cursor, conn, movies):
    for movie in movies:
        release_date = movie.get("release_date")
        if not release_date:  # couvre "" et None
            release_date = None

        vote_average = movie.get("vote_average")
        if vote_average is None:
            vote_average = 0.0

        popularity = movie.get("popularity")
        if popularity is None:
            popularity = 0.0

        cursor.execute(
            """
            INSERT INTO films
            (id, title, release_date, vote_average, popularity, budget, revenue, runtime, genres)
            VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s)
            ON CONFLICT (id) DO UPDATE SET
              title = EXCLUDED.title,
              release_date = EXCLUDED.release_date,
              vote_average = EXCLUDED.vote_average,
              popularity = EXCLUDED.popularity,
              budget = EXCLUDED.budget,
              revenue = EXCLUDED.revenue,
              runtime = EXCLUDED.runtime,
              genres = EXCLUDED.genres;
            """,
            (
                movie.get("id"),
                movie.get("title"),
                release_date,              
                vote_average,
                popularity,
                movie.get("budget", 0),
                movie.get("revenue", 0),
                movie.get("runtime", 0),
                str(movie.get("genre_ids", [])),
            ),
        )

    conn.commit()
    cursor.execute("SELECT COUNT(*) FROM films")
    print("Nombre total de films dans la base :", cursor.fetchone()[0])