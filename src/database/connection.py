import sqlite3

def get_db_connection():
    """
    Creates and returns a connection to the SQLite database.
    """
    conn = sqlite3.connect('photos_cache.db')
    conn.row_factory = sqlite3.Row
    return conn