import random

def random_movie_sugestion(films):
    if not films:
        return "No movies available."
    else:
        return random.choice(films)