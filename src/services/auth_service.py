import os
import pickle
from google_auth_oauthlib.flow import InstalledAppFlow
from google.auth.transport.requests import Request
import json
import base64

SCOPES = ['https://www.googleapis.com/auth/photoslibrary.readonly']
TOKEN_FILE = 'token.pickle'
CREDENTIALS_FILE = 'credentials.json'

def authenticate(keep_logged_in=False):
    """
    Authenticates the user with the Google Photos API.
    Returns credentials and user ID.
    """
    creds = None
    if os.path.exists(TOKEN_FILE):
        with open(TOKEN_FILE, 'rb') as token:
            creds = pickle.load(token)

    if not creds or not creds.valid:
        if creds and creds.expired and creds.refresh_token:
            creds.refresh(Request())
        else:
            flow = InstalledAppFlow.from_client_secrets_file(CREDENTIALS_FILE, SCOPES)
            creds = flow.run_local_server(port=0)
        
        if keep_logged_in:
            with open(TOKEN_FILE, 'wb') as token:
                pickle.dump(creds, token)

    user_id = get_user_id(creds)
    return creds, user_id

def get_user_id(creds):
    """
    Extracts the user ID from the credentials.
    """
    # The ID token is a JWT that contains user information
    id_token = creds.id_token
    if id_token:
        # Decode the token (without verifying the signature, as we trust the source)
        _, payload, _ = id_token.split('.')
        # Add padding if necessary
        payload += '=' * (-len(payload) % 4)
        user_info = json.loads(base64.b64decode(payload).decode('utf-8'))
        return user_info.get('sub') # 'sub' is the user ID
    return None

def logoff():
    """
    Logs out the user, removing the authentication token.
    """
    if os.path.exists(TOKEN_FILE):
        os.remove(TOKEN_FILE)

def is_logged_in():
    """
    Checks if the user is logged in.
    """
    return os.path.exists(TOKEN_FILE)