import os
from dotenv import load_dotenv
import psycopg  # psycopg v3 (dans le container)
from .tables.movies_tables import CREATE_TABLE_FILMS  # doit être du SQL compatible Postgres

load_dotenv()

def get_conn():
    return psycopg.connect(
        host=os.getenv("DB_HOST", "localhost"),
        port=os.getenv("DB_PORT", "5432"),
        dbname=os.getenv("DB_NAME", "filmadvisor"),
        user=os.getenv("DB_USER", "postgres"),
        password=os.getenv("DB_PASSWORD", "password"),
    )

def create_db():
    """
    S'assure que la table existe et retourne conn + cursor.
    """
    conn = get_conn()
    cursor = conn.cursor()
    cursor.execute(CREATE_TABLE_FILMS)
    conn.commit()
    return conn, cursor

def create_db_if_needed():
    """
    En PostgreSQL, on ne teste pas un fichier. On teste si la table existe.
    """
    conn = get_conn()
    cursor = conn.cursor()
    cursor.execute("""
        SELECT EXISTS (
            SELECT 1
            FROM information_schema.tables
            WHERE table_name = 'films'
        );
    """)
    exists = cursor.fetchone()[0]
    if not exists:
        print("Table films non trouvée, création...")
        cursor.execute(CREATE_TABLE_FILMS)
        conn.commit()
        print("Table films créée.")
    else:
        print("Table films déjà existante.")
    cursor.close()
    conn.close()