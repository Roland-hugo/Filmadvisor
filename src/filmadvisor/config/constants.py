import os

# Dossier racine du projet (automatique)
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# Chemin vers le dossier data
DATA_PATH = os.path.join(BASE_DIR, "data")

# Chemin complet vers la base SQLite
DB_PATH = os.path.join(DATA_PATH, "movies.db")

API_BASE_URL = "https://api.themoviedb.org/3"
LANGUAGE = "en"

NB_PAGES_DEFAULT = 50