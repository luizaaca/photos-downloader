from ..services.photo_service import get_photos_count

def handle_count(user_id):
    """
    Handles the count command, returning the total number of user photos.
    """
    try:
        count = get_photos_count(user_id)
        return f"Total photos: {count}"
    except Exception as e:
        return f"Error counting photos: {str(e)}"