CREATE_TABLE_FILMS = """
CREATE TABLE IF NOT EXISTS films (
    id INTEGER PRIMARY KEY,
    title TEXT,
    release_date DATE,
    vote_average REAL,
    popularity REAL,
    budget INTEGER,
    revenue INTEGER,
    runtime INTEGER,
    genres TEXT
);
"""