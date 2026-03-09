from filmadvisor.data_acces.utils import get_conn


def get_average_vote():
    conn = get_conn()
    cur = conn.cursor()
    cur.execute("""
        SELECT AVG(vote_average)
        FROM films
        WHERE vote_average IS NOT NULL;
    """)
    result = cur.fetchone()[0]
    cur.close()
    conn.close()
    return result


def get_average_runtime():
    conn = get_conn()
    cur = conn.cursor()
    cur.execute("""
        SELECT AVG(runtime)
        FROM films
        WHERE runtime IS NOT NULL;
    """)
    result = cur.fetchone()[0]
    cur.close()
    conn.close()
    return result


def get_average_budget():
    conn = get_conn()
    cur = conn.cursor()
    cur.execute("""
        SELECT AVG(budget)
        FROM films
        WHERE budget IS NOT NULL AND budget > 0;
    """)
    result = cur.fetchone()[0]
    cur.close()
    conn.close()
    return result


def get_average_revenue():
    conn = get_conn()
    cur = conn.cursor()
    cur.execute("""
        SELECT AVG(revenue)
        FROM films
        WHERE revenue IS NOT NULL AND revenue > 0;
    """)
    result = cur.fetchone()[0]
    cur.close()
    conn.close()
    return result


def get_movies_count_by_year():
    conn = get_conn()
    cur = conn.cursor()
    cur.execute("""
        SELECT EXTRACT(YEAR FROM release_date) AS year, COUNT(*)
        FROM films
        WHERE release_date IS NOT NULL
        GROUP BY year
        ORDER BY year;
    """)
    results = cur.fetchall()
    cur.close()
    conn.close()
    return results


def get_top_rated_movies(limit=10):
    conn = get_conn()
    cur = conn.cursor()
    cur.execute("""
        SELECT title, release_date, vote_average
        FROM films
        WHERE vote_average IS NOT NULL
        ORDER BY vote_average DESC, title ASC
        LIMIT %s;
    """, (limit,))
    results = cur.fetchall()
    cur.close()
    conn.close()
    return results


def get_most_popular_movies(limit=10):
    conn = get_conn()
    cur = conn.cursor()
    cur.execute("""
        SELECT title, release_date, popularity
        FROM films
        WHERE popularity IS NOT NULL
        ORDER BY popularity DESC, title ASC
        LIMIT %s;
    """, (limit,))
    results = cur.fetchall()
    cur.close()
    conn.close()
    return results

def get_best_roi(limit=10):
    conn = get_conn()
    cur = conn.cursor()
    cur.execute("""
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
    results = cur.fetchall()
    cur.close()
    conn.close()
    return results