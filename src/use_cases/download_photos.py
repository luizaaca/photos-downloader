import os
from ..services.photo_service import download_photo, update_download_status

def handle_download(photos, batch_size=10, dest_path='./download'):
    """
    Handles the command to download photos in batches.
    """
    if not photos:
        return "No photos to download."
    
    # Create destination directory if it doesn't exist
    os.makedirs(dest_path, exist_ok=True)
    
    # Limit to batch size
    photos_to_download = photos[:batch_size]
    
    downloaded_count = 0
    error_count = 0
    
    print(f"Starting batch download of {len(photos_to_download)} items...")
    
    for photo in photos_to_download:
        try:
            photo_id = photo['id']
            base_url = photo['base_url']
            filename = photo.get('filename', f"photo_{photo_id}.jpg")
            
            # Download the photo
            download_photo(base_url + "=d", filename, dest_path)
            
            # Update status in the database
            update_download_status(photo_id, photo['user_id'], downloaded=True, error=False)
            downloaded_count += 1
            
        except Exception as e:
            print(f"Error downloading photo {photo.get('filename', photo_id)}: {str(e)}")
            # Update error status in the database
            update_download_status(photo_id, photo['user_id'], downloaded=False, error=True)
            error_count += 1
    
    return f"Download complete: {downloaded_count} photos downloaded, {error_count} errors."