from ..services.photo_service import list_photos, save_photos_to_cache

def handle_refresh(creds, user_id, page_size=50):
    """
    Handles the refresh command, updating the local photo listing.
    """
    try:
        print("Refreshing photo list...")
        photos = list_photos(creds, page_size)
        save_photos_to_cache(photos, user_id)
        return f"List updated with {len(photos)} new photos."
    except Exception as e:
        return f"Error refreshing list: {str(e)}"