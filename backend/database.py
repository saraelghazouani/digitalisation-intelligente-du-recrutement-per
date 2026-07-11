import os
import psycopg2
from psycopg2 import pool
from dotenv import load_dotenv

# Charger les variables d'environnement
load_dotenv()

DB_HOST = os.getenv("DB_HOST", "localhost")
DB_NAME = os.getenv("DB_NAME", "cv_db")
DB_USER = os.getenv("DB_USER", "postgres")
DB_PASSWORD = os.getenv("DB_PASSWORD", "secure_recruit_pass")
DB_PORT = os.getenv("DB_PORT", "5432")

_connection_pool = None

def init_db_pool():
    """Initialise le pool de connexions PostgreSQL."""
    global _connection_pool
    if not _connection_pool:
        try:
            _connection_pool = psycopg2.pool.SimpleConnectionPool(
                1, 20,
                host=DB_HOST,
                database=DB_NAME,
                user=DB_USER,
                password=DB_PASSWORD,
                port=DB_PORT
            )
            print("Pool de connexions PostgreSQL initialisé avec succès.")
        except Exception as e:
            print(f"Erreur d'initialisation du pool PostgreSQL : {e}")

def get_db_connection():
    """Récupère une connexion du pool."""
    global _connection_pool
    if not _connection_pool:
        init_db_pool()
    if _connection_pool:
        return _connection_pool.getconn()
    else:
        # Fallback si le pool a échoué
        return psycopg2.connect(
            host=DB_HOST,
            database=DB_NAME,
            user=DB_USER,
            password=DB_PASSWORD,
            port=DB_PORT
        )

def release_db_connection(conn):
    """Libère la connexion et la renvoie au pool."""
    global _connection_pool
    if _connection_pool and conn:
        _connection_pool.putconn(conn)
    elif conn:
        conn.close()

def init_db():
    """Initialise la table `condidat` si elle n'existe pas."""
    conn = None
    try:
        conn = get_db_connection()
        cur = conn.cursor()
        
        # Création de la table condidat
        # Ajout de la colonne created_at pour pouvoir faire des analyses temporelles (PFE/Data Analyst)
        create_table_query = """
        CREATE TABLE IF NOT EXISTS condidat (
            id SERIAL PRIMARY KEY,
            name VARCHAR(255) NOT NULL,
            mail VARCHAR(255),
            phone VARCHAR(50),
            profil VARCHAR(100),
            department VARCHAR(100),
            cv_text TEXT,
            cv_path TEXT,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        );
        """
        cur.execute(create_table_query)
        conn.commit()
        cur.close()
        print("Initialisation de la base de données terminée (table condidat vérifiée).")
    except Exception as e:
        print(f"Erreur d'initialisation de la table : {e}")
    finally:
        if conn:
            release_db_connection(conn)
