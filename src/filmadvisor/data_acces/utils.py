import sqlite3
import os
from .tables.movies_tables import CREATE_TABLE_FILMS
from filmadvisor.config.constants import DB_PATH

def create_db():
    """
    Crée la DB et retourne la connexion + le curseur.
    """
    os.makedirs(os.path.dirname(DB_PATH), exist_ok=True)
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute(CREATE_TABLE_FILMS)
    conn.commit()
    return conn, cursor

def create_db_if_needed():
    """
    Crée la DB si elle n'existe pas.
    """
    if not os.path.exists(DB_PATH):
        print("Base non trouvée, création de la DB...")
        conn, cursor = create_db()
        conn.close()
        print("Base créée :", DB_PATH)
    else:
        print("Base existante :", DB_PATH)
