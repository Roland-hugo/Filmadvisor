import os

# Chemin vers le dossier data
DATA_PATH = os.path.join("src", "filmadvisor", "data")

# Chemin complet vers la base SQLite
DB_PATH = os.path.join(DATA_PATH, "moviess.db")

# URL de l'API et langue
API_BASE_URL = "https://api.themoviedb.org/3"
LANGUAGE = "en"

# Valeur par défaut pour le nombre de pages à télécharger
NB_PAGES_DEFAULT = 50
