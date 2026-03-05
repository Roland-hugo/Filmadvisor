from typing import Any, List
from filmadvisor.runners.filters.filters_builder import FilmFilters


ALLOWED_SORTS = {
    "id", "title", "release_date", "vote_average",
    "popularity", "budget", "revenue", "runtime"
}


def search_films(cursor, f: FilmFilters, sort_by="popularity", sort_dir="DESC"):

    sort_by_sql = sort_by if sort_by in ALLOWED_SORTS else "popularity"
    sort_dir_sql = "ASC" if sort_dir.upper() == "ASC" else "DESC"

    where = []
    params: List[Any] = []

    if f.title_contains:
        where.append("LOWER(title) LIKE %s")
        params.append(f"%{f.title_contains.lower()}%")

    if f.year_min is not None:
        where.append("EXTRACT(YEAR FROM release_date) >= %s")
        params.append(f.year_min)

    if f.year_max is not None:
        where.append("EXTRACT(YEAR FROM release_date) <= %s")
        params.append(f.year_max)

    if f.vote_min is not None:
        where.append("vote_average >= %s")
        params.append(f.vote_min)

    if f.vote_max is not None:
        where.append("vote_average <= %s")
        params.append(f.vote_max)

    if f.popularity_min is not None:
        where.append("popularity >= %s")
        params.append(f.popularity_min)

    if f.popularity_max is not None:
        where.append("popularity <= %s")
        params.append(f.popularity_max)

    if f.runtime_min is not None:
        where.append("runtime >= %s")
        params.append(f.runtime_min)

    if f.runtime_max is not None:
        where.append("runtime <= %s")
        params.append(f.runtime_max)

    if f.budget_min is not None:
        where.append("budget >= %s")
        params.append(f.budget_min)

    if f.budget_max is not None:
        where.append("budget <= %s")
        params.append(f.budget_max)

    if f.revenue_min is not None:
        where.append("revenue >= %s")
        params.append(f.revenue_min)

    if f.revenue_max is not None:
        where.append("revenue <= %s")
        params.append(f.revenue_max)

    if f.genres_any:
        sub = []
        for g in f.genres_any:
            sub.append("LOWER(genres) LIKE %s")
            params.append(f"%{g.lower()}%")

        where.append("(" + " OR ".join(sub) + ")")

    where_sql = "WHERE " + " AND ".join(where) if where else ""

    sql = f"""
    SELECT id, title, release_date, vote_average, popularity, budget, revenue, runtime, genres
    FROM films
    {where_sql}
    ORDER BY {sort_by_sql} {sort_dir_sql}
    LIMIT %s OFFSET %s
    """

    params.extend([f.limit, f.offset])

    cursor.execute(sql, params)

    return cursor.fetchall()