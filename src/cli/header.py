from ..services.auth_service import is_logged_in

COMMANDS = {
    "logged_in": {
        "docs": "Opens documentation",
        "count": "Counts the total number of photos",
        "list": "Lists photos (e.g., list 50 order=desc format=table)",
        "refresh": "Refreshes the list",
        "download": "Batch download (e.g., download batch=15 dest='c:\\')",
        "logoff": "Clears token and logs out",
        "exit": "Clears token and exits"
    },
    "logged_out": {
        "docs": "Opens documentation",
        "login": "Persists login until logoff (if, login keep=true)",
        "exit": "Exits the application"
    }
}



def show_header():
    """
    Displays the application header with available commands based on login status.
    """
    print("=" * 60)
    print("Photos Downloader - Interactive Console")
    print("=" * 60)
    
    if is_logged_in():
        print("Available commands (logged in):")
        commands_to_show = COMMANDS["logged_in"]
    else:
        print("Available commands (logged out):")
        commands_to_show = COMMANDS["logged_out"]
        
    for command, description in commands_to_show.items():
        print(f"- `{command}`: {description}")
        
    print("\nType 'help' to see this list again.")
    print()