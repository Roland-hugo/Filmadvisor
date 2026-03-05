import random

class RandomMovieSuggestion:

    def __init__(self, cursor):
        self.cursor = cursor

    def get_random_movie(self):
        self.cursor.execute("SELECT title, release_date, vote_average, runtime, genres FROM films")
        films = self.cursor.fetchall()

        if not films:
            return None

        movie = random.choice(films)
        return movie[0:5]