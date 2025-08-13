import requests
from datetime import datetime
from ..database.connection import get_db_connection

def list_photos(creds, page_size=10):
    """
    Lists photos from the Google Photos API.
    """
    url = f"https://photoslibrary.googleapis.com/v1/mediaItems?pageSize={page_size}"
    headers = {"Authorization": f"Bearer {creds.token}"}
    res = requests.get(url, headers=headers)
    res.raise_for_status()
    items = res.json().get('mediaItems', [])
    return items

def download_photo(photo_url, filename, dest_path='./download'):
    """
    Downloads a photo to the specified path.
    """
    import os
    # Create destination directory if it doesn't exist
    os.makedirs(dest_path, exist_ok=True)
    
    full_path = os.path.join(dest_path, filename)
    res = requests.get(photo_url)
    with open(full_path, 'wb') as f:
        f.write(res.content)
    print(f"Photo saved: {full_path}")

def save_photos_to_cache(photos, user_id):
    """
    Saves photos to the local cache (database).
    """
    conn = get_db_connection()
    cursor = conn.cursor()
    
    for photo in photos:
        cursor.execute("""
            INSERT OR IGNORE INTO photos 
            (id, user_id, filename, base_url, download_date, downloaded, error)
            VALUES (?, ?, ?, ?, ?, ?, ?)
        """, (
            photo['id'],
            user_id,
            photo.get('filename', f"photo_{photo['id']}.jpg"),
            photo['baseUrl'],
            None,  # download_date
            False, # downloaded
            False  # error
        ))
    
    conn.commit()
    conn.close()

def get_cached_photos(user_id, limit=None, order='asc'):
    """
    Retrieves photos from the local cache.
    """
    conn = get_db_connection()
    cursor = conn.cursor()
    
    query = "SELECT * FROM photos WHERE user_id = ?"
    params = [user_id]
    
    if limit:
        query += " LIMIT ?"
        params.append(limit)
    
    if order.lower() == 'desc':
        query += " ORDER BY filename DESC"
    else:
        query += " ORDER BY filename ASC"
    
    cursor.execute(query, params)
    photos = cursor.fetchall()
    conn.close()
    return photos

def get_photos_count(user_id):
    """
    Returns the total count of user photos.
    """
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT COUNT(*) FROM photos WHERE user_id = ?", (user_id,))
    count = cursor.fetchone()[0]
    conn.close()
    return count

def update_download_status(photo_id, user_id, downloaded=True, error=False):
    """
    Updates the download status of a photo.
    """
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("""
        UPDATE photos 
        SET downloaded = ?, error = ?, download_date = ?
        WHERE id = ? AND user_id = ?
    """, (downloaded, error, datetime.now() if downloaded else None, photo_id, user_id))
    conn.commit()
    conn.close()