def get_average_vote(cursor):
    cursor.execute("""
        SELECT AVG(vote_average)
        FROM films
        WHERE vote_average IS NOT NULL;
    """)
    return cursor.fetchone()[0]


def get_average_runtime(cursor):
    cursor.execute("""
        SELECT AVG(runtime)
        FROM films
        WHERE runtime IS NOT NULL;
    """)
    return cursor.fetchone()[0]


def get_average_budget(cursor):
    cursor.execute("""
        SELECT AVG(budget)
        FROM films
        WHERE budget IS NOT NULL AND budget > 0;
    """)
    return cursor.fetchone()[0]


def get_average_revenue(cursor):
    cursor.execute("""
        SELECT AVG(revenue)
        FROM films
        WHERE revenue IS NOT NULL AND revenue > 0;
    """)
    return cursor.fetchone()[0]


def get_movies_count_by_year(cursor):
    cursor.execute("""
        SELECT EXTRACT(YEAR FROM release_date) AS year, COUNT(*)
        FROM films
        WHERE release_date IS NOT NULL
        GROUP BY year
        ORDER BY year;
    """)
    return cursor.fetchall()


def get_top_rated_movies(cursor, limit=10):
    cursor.execute("""
        SELECT title, release_date, vote_average
        FROM films
        WHERE vote_average IS NOT NULL
        ORDER BY vote_average DESC, title ASC
        LIMIT %s;
    """, (limit,))
    return cursor.fetchall()


def get_most_popular_movies(cursor, limit=10):
    cursor.execute("""
        SELECT title, release_date, popularity
        FROM films
        WHERE popularity IS NOT NULL
        ORDER BY popularity DESC, title ASC
        LIMIT %s;
    """, (limit,))
    return cursor.fetchall()


def get_best_roi(cursor, limit=10):
    cursor.execute("""
        SELECT title, release_date, budget, revenue,
               ROUND(((revenue - budget)::numeric / budget), 2) AS roi
        FROM films
        WHERE budget IS NOT NULL
          AND revenue IS NOT NULL
          AND budget > 0
          AND revenue > 0
        ORDER BY roi DESC
        LIMIT %s;
    """, (limit,))
    return cursor.fetchall()