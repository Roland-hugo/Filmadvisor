import os
from dotenv import load_dotenv
import psycopg  
from .tables.movies_tables import CREATE_TABLE_FILMS  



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
    Makes sure that the table exists et returns conn + cursor.
    """
    conn = get_conn()
    cursor = conn.cursor()
    cursor.execute(CREATE_TABLE_FILMS)
    conn.commit()
    return conn, cursor

def create_db_if_needed():
    """
    In PostgreSQL, we don't test a file. We test if the table exists.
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
        print("Table films not found, creation...")
        cursor.execute(CREATE_TABLE_FILMS)
        conn.commit()
        print("Table films created.")
    else:
        print("Table films already exists.")
    cursor.close()
    conn.close()