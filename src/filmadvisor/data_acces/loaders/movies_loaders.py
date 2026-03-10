import time
import requests
from filmadvisor.config.settings import API_KEY, NB_PAGES, LANGUAGE
from filmadvisor.config.constants import API_BASE_URL


def fetch_movies(nb_pages: int | None = None):
    pages = nb_pages if nb_pages is not None else NB_PAGES
    all_movies = []

    url = f"{API_BASE_URL}/movie/popular"

    for page in range(1, pages + 1):
        params = {"api_key": API_KEY, "language": LANGUAGE, "page": page}
        r = requests.get(url, params=params, timeout=20)
        r.raise_for_status()
        data = r.json()
        all_movies.extend(data.get("results", []))

    return all_movies


def fetch_movie_details(movie_id: int) -> dict:
    
    url = f"{API_BASE_URL}/movie/{movie_id}"
    params = {"api_key": API_KEY, "language": LANGUAGE}
    r = requests.get(url, params=params, timeout=20)
    r.raise_for_status()
    return r.json()


def _to_none_if_zero(value):
    
    if value is None:
        return None
    try:
        v = int(value)
    except Exception:
        return None
    return None if v == 0 else v


def _genres_to_text(details: dict) -> str | None:
    
    genres = details.get("genres") or []
    names = [g.get("name") for g in genres if g.get("name")]
    return ", ".join(names) if names else None


def insert_movies(cursor, conn, movies, *, sleep_seconds: float = 0.25):
    
    for i, movie in enumerate(movies, start=1):
        movie_id = movie.get("id")
        if movie_id is None:
            continue

       
        title = movie.get("title")

        release_date = movie.get("release_date") or None
        vote_average = movie.get("vote_average")  # float
        popularity = movie.get("popularity")      # float

        
        try:
            details = fetch_movie_details(movie_id)
        except Exception as e:
            # We don't block everything if one movie fails
            print(f"[WARN] details failed for id={movie_id}: {e}")
            details = {}

        runtime = _to_none_if_zero(details.get("runtime"))
        budget = _to_none_if_zero(details.get("budget"))
        revenue = _to_none_if_zero(details.get("revenue"))
        genres_text = _genres_to_text(details)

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
                movie_id,
                title,
                release_date,
                vote_average,
                popularity,
                budget,
                revenue,
                runtime,
                genres_text,
            ),
        )

        if i % 50 == 0:
            conn.commit()
            print(f"Inserted/updated: {i}")

        time.sleep(sleep_seconds)

    conn.commit()
    cursor.execute("SELECT COUNT(*) FROM films")
    print("Total number of films in the database :", cursor.fetchone()[0])