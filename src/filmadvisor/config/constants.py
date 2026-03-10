import os

# Project root directory (automatic)
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# Path to the data folder
DATA_PATH = os.path.join(BASE_DIR, "data")

# Full path to the SQLite database
DB_PATH = os.path.join(DATA_PATH, "movies.db")

API_BASE_URL = "https://api.themoviedb.org/3"
LANGUAGE = "en"

NB_PAGES_DEFAULT = 50