# Photos Downloader

An interactive console application for downloading photos from Google Photos with local cache and advanced management.

## Features

- Interactive CLI interface with intuitive commands
- OAuth2 authentication with Google Photos API
- Local cache in SQLite for performance
- Batch download with progress control
- Photo listing with sorting and formatting
- Support for multiple users with data isolation
- Optional login persistence

## Requirements

- Python 3.7+
- Google account with photos in Google Photos

## Installation

```bash
pip install -r requirements.txt
```

## Configuration

1. Create a project in the [Google Cloud Console](https://console.cloud.google.com/)
2. Enable the Google Photos API
3. Create OAuth2 credentials of type "Desktop Application"
4. Download the JSON credentials file
5. Rename it to `credentials.json` and place it in the project root

## Usage

```bash
python -m src.main
```

## Available Commands

- `login keep=true` - Logs in and maintains a persistent session
- `logoff` - Logs out but keeps the application running
- `download batch=15 dest='c:'` - Downloads photos in batches
- `list 50 order=desc format=table` - Lists photos with formatting
- `refresh` - Refreshes the local list of photos
- `count` - Shows the total number of photos
- `docs` - Opens the documentation in the browser
- `help` - Shows help
- `exit` - Clears the token and closes the application

## Architecture

The project follows a modular layered architecture:

- **CLI Layer**: User interface
- **Use Cases Layer**: Specific application logic
- **Services Layer**: Reusable services (authentication, photos)
- **Database Layer**: Data access with SQLite
- **Utils Layer**: Helper functions

For more details, see [Specifications](docs/specifications.md).