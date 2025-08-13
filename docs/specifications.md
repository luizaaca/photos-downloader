# Photos Downloader - Specifications

## Architecture

### Project Structure
```
photos-downloader/
├── src/
│   ├── __init__.py
│   ├── main.py                 # Entry point
│   ├── cli/                    # Command line interface
│   │   ├── __init__.py
│   │   ├── app.py             # CLI application
│   │   └── commands.py        # Command processing
│   ├── services/               # Core services
│   │   ├── __init__.py
│   │   ├── auth_service.py    # Authentication
│   │   └── photo_service.py   # Photo management
│   ├── use_cases/              # Use cases
│   │   ├── __init__.py
│   │   ├── list_photos.py     # Listing
│   │   ├── download_photos.py # Downloading
│   │   ├── refresh_photos.py  # Refreshing
│   │   └── count_photos.py    # Counting
│   ├── database/               # Data layer
│   │   ├── __init__.py
│   │   ├── connection.py      # SQLite connection
│   │   └── models.py          # Data models
│   └── utils/                  # Utilities
│       ├── __init__.py
│       └── helpers.py         # Helper functions
├── tests/                      # Unit and integration tests
│   ├── __init__.py
│   ├── test_services/
│   ├── test_use_cases/
│   └── test_cli/
├── docs/                       # Documentation
│   └── specifications.md      # Project specifications
├── requirements.txt            # Dependencies
├── setup.py                   # Package configuration
└── README.md                  # Main documentation
```

## Layered Architecture

- **CLI Layer**: User interface
- **Use Cases Layer**: Specific application logic
- **Services Layer**: Reusable services (authentication, photos)
- **Database Layer**: Data access with SQLite
- **Utils Layer**: Helper functions

## Available Commands

### `login`

**NAME**
`login` - Authenticates the user.

**SYNOPSIS**
`login [keep=true]`

**DESCRIPTION**
Initiates the authentication process using Google OAuth. On first use, it opens a browser window for authorization.

**OPTIONS**
- `keep=true`: Persists the authentication token, keeping the user logged in across sessions until `logoff` is used.

**EXAMPLES**
- `login`: Starts the standard authentication process.
- `login keep=true`: Authenticates and saves the session.

---

### `logoff`

**NAME**
`logoff` - Logs the user out.

**SYNOPSIS**
`logoff`

**DESCRIPTION**
Clears the locally stored authentication token, effectively logging the user out. The application remains running.

**EXAMPLES**
- `logoff`: Clears the current session token.

---

### `list`

**NAME**
`list` - Lists photos from the local cache.

**SYNOPSIS**
`list [n] [order=asc|desc] [format=raw|table]`

**DESCRIPTION**
Displays a list of photos that have been previously fetched and stored in the local cache.

**OPTIONS**
- `n`: (Optional) The number of photos to display. Default is 10, max is 100.
- `order`: (Optional) The sort order of the photos. Can be `asc` (ascending) or `desc` (descending). Default is `asc`.
- `format`: (Optional) The output format. Can be `raw` (simple list) or `table` (formatted table). Default is `raw`.

**EXAMPLES**
- `list`: Shows the first 10 photos in ascending order.
- `list 25`: Shows the first 25 photos.
- `list order=desc`: Shows the first 10 photos in descending order.
- `list 50 order=desc format=table`: Shows 50 photos in descending order, formatted as a table.

---

### `download`

**NAME**
`download` - Downloads photos from the cache.

**SYNOPSIS**
`download [batch=n] [dest='path']`

**DESCRIPTION**
Downloads photos that are listed in the local cache but have not yet been downloaded.

**OPTIONS**
- `batch=n`: (Optional) The number of photos to download in a single batch. Default is 10, max is 100.
- `dest='path'`: (Optional) The destination directory for the downloaded photos. Default is `./download`.

**EXAMPLES**
- `download`: Downloads 10 photos to the default `./download` directory.
- `download batch=20`: Downloads 20 photos in a batch.
- `download dest='C:\MyPhotos'`: Downloads photos to the `C:\MyPhotos` directory.
- `download batch=15 dest='D:\Vacation'` : Downloads 15 photos to `D:\Vacation`.

---

### `refresh`

**NAME**
`refresh` - Refreshes the local photo cache.

**SYNOPSIS**
`refresh`

**DESCRIPTION**
Connects to the Google Photos API to find new photos and adds them to the local cache.

**EXAMPLES**
- `refresh`: Updates the local cache with new photos.

---

### `count`

**NAME**
`count` - Counts the total number of photos in the cache.

**SYNOPSIS**
`count`

**DESCRIPTION**
Displays the total number of photo records stored in the local database.

**EXAMPLES**
- `count`: Shows the total photo count.

---

### `docs`

**NAME**
`docs` - Opens the project documentation.

**SYNOPSIS**
`docs`

**DESCRIPTION**
Opens the `specifications.md` file in the default web browser.

**EXAMPLES**
- `docs`: Opens the documentation.

---

### `help`

**NAME**
`help` - Shows available commands.

**SYNOPSIS**
`help`

**DESCRIPTION**
Displays a list of available commands based on the current login status.

**EXAMPLES**
- `help`: Shows the help menu.

---

### `exit`

**NAME**
`exit` - Exits the application.

**SYNOPSIS**
`exit`

**DESCRIPTION**
Closes the application. If the user was not logged in with `keep=true`, the token is cleared.

**EXAMPLES**
- `exit`: Exits the application.

## Database Structure

```sql
CREATE TABLE IF NOT EXISTS photos (
    id TEXT PRIMARY KEY,
    user_id TEXT,
    filename TEXT,
    base_url TEXT,
    download_date DATETIME,
    downloaded BOOLEAN DEFAULT FALSE,
    error BOOLEAN DEFAULT FALSE
);
```

## Authentication Flow

1. On startup, check for token and persistence
2. If `keep=true` is specified, authentication will be maintained until `logoff`, but not upon `exit`
3. The `logoff` command clears the token but keeps the application running
4. The `exit` command clears the token (if necessary) and exits

## Data Management

- Each user has access only to their own data
- When listing or refreshing, only add new records
- Download status control (downloaded/date/error)
- Local cache in SQLite for performance
