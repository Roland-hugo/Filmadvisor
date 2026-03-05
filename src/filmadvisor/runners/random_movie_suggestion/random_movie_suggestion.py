import random

def random_movie_suggestion(cursor):

    cursor.execute("SELECT title FROM films")
    films = cursor.fetchall()

    if not films:
        print("No movies available.")
        return

    movie = random.choice(films)

    print("\nRandom movie suggestion:")
    print(movie[0])