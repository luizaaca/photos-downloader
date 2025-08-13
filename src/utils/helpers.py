import webbrowser
import os

def open_docs():
    """
    Opens the project documentation in the browser.
    """
    webbrowser.open("https://github.com/luizaaca/photos-downloader")

def show_help():
    """
    Displays the help message with available commands.
    """
    help_text = """
    Available commands:
      login keep=true            - Logs in and maintains a persistent session
      logoff                     - Logs out but keeps the application running
      download batch=15 dest='c:' - Downloads photos in batches of 15 to C:
      list 50 order=desc format=table - Lists 50 photos in a table, ordered descending
      refresh                    - Refreshes the local photo list
      count                      - Shows total number of photos
      docs                       - Opens documentation in the browser
      help                       - Shows this help message
      exit                       - Clears token and exits application
    """
    print(help_text)