import re
from ..services.auth_service import authenticate, logoff, is_logged_in
from ..services.photo_service import get_cached_photos
from ..use_cases.list_photos import handle_list
from ..use_cases.download_photos import handle_download
from ..use_cases.refresh_photos import handle_refresh
from ..use_cases.count_photos import handle_count
from ..utils.helpers import open_docs
from .header import show_header as show_help_commands

# Application state
current_creds = None
current_user_id = None
keep_logged_in = False

def parse_command(command):
    """
    Parses and processes the command entered by the user.
    """
    global current_creds, current_user_id, keep_logged_in
    
    command = command.strip()
    
    if not command:
        return ""

    logged_in = is_logged_in

    # Authentication commands
    if command.startswith("login"):
        if logged_in:
            return "You are already logged in."
        try:
            # Check for the 'keep=true' parameter
            keep_logged_in = "keep=true" in command
            current_creds, current_user_id = authenticate(keep_logged_in)
            if current_user_id:
                return f"Login successful. User ID: {current_user_id}"
            else:
                return "Login successful."
        except Exception as e:
            return f"Login error: {str(e)}"
    
    if command == "logoff":
        if not logged_in:
            return "You are not logged in."
        try:
            logoff()
            current_creds = None
            current_user_id = None
            return "Logout successful."
        except Exception as e:
            return f"Logout error: {str(e)}"
    
    # Commands that require authentication
    if command.startswith("list"):
        if not logged_in:
            return "You need to log in first. Type 'login' to authenticate."
        try:
            # Parse parameters
            limit = 10  # default value
            order = 'asc'
            format_type = 'raw'
            
            # Extract number of items
            limit_match = re.search(r'list\s+(\d+)', command)
            if limit_match:
                limit = int(limit_match.group(1))
                if limit <= 0 or limit > 100:
                    return "Error: n must be > 0 and ≤ 100."
            
            # Extract order
            if 'order=desc' in command:
                order = 'desc'
            elif 'order=asc' in command:
                order = 'asc'
            
            # Extract format
            if 'format=table' in command:
                format_type = 'table'
            elif 'format=raw' in command:
                format_type = 'raw'
            
            # Get photos from cache
            photos = get_cached_photos(current_user_id, limit, order)
            return handle_list(photos, format_type, order)
        except Exception as e:
            return f"Error listing photos: {str(e)}"
    
    if command.startswith("download"):
        if not logged_in:
            return "You need to log in first. Type 'login' to authenticate."
        try:
            # Parse parameters
            batch_size = 10  # default value
            dest_path = './download'  # default value
            
            # Extract batch size
            batch_match = re.search(r'batch=(\d+)', command)
            if batch_match:
                batch_size = int(batch_match.group(1))
                if batch_size <= 0 or batch_size > 100:
                    return "Error: batch must be > 0 and ≤ 100."
            
            # Extract destination path
            dest_match = re.search(r'dest=[\'\"]([^\'\"]+)[\'\"]', command)
            if dest_match:
                dest_path = dest_match.group(1)
            
            # Get photos from cache
            photos = get_cached_photos(current_user_id)
            return handle_download(photos, batch_size, dest_path)
        except Exception as e:
            return f"Error downloading photos: {str(e)}"
    
    if command == "refresh":
        if not logged_in:
            return "You need to log in first. Type 'login' to authenticate."
        try:
            return handle_refresh(current_creds, current_user_id)
        except Exception as e:
            return f"Error refreshing list: {str(e)}"
    
    if command == "count":
        if not logged_in:
            return "You need to log in first. Type 'login' to authenticate."
        try:
            return handle_count(current_user_id)
        except Exception as e:
            return f"Error counting photos: {str(e)}"
    
    if command == "docs":
        try:
            open_docs()
            return "Opening documentation in browser..."
        except Exception as e:
            return f"Error opening documentation: {str(e)}"
    
    if command == "help":
        show_help_commands()
        return ""
    
    # Fallback for other commands when not logged in
    if not logged_in:
        return "You need to log in first. Type 'login' to authenticate."

    return "Invalid command. Type 'help' for assistance."

def cleanup():
    """
    Cleans up resources when the application exits.
    """
    global keep_logged_in
    if not keep_logged_in:
        logoff()