from src.database.models import init_database
from src.cli.app import main

def run():
    """
    Main function that starts the application.
    """
    # Initialize database
    init_database()
    
    # Start CLI application
    main()

if __name__ == "__main__":
    run()