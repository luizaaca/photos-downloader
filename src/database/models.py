from .connection import get_db_connection

def init_database():
    """
    Initializes the database, creating the photos table if it doesn't exist.
    """
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS photos (
            id TEXT PRIMARY KEY,
            user_id TEXT,
            filename TEXT,
            base_url TEXT,
            download_date DATETIME,
            downloaded BOOLEAN DEFAULT FALSE,
            error BOOLEAN DEFAULT FALSE
        );
    """)
    conn.commit()
    conn.close()