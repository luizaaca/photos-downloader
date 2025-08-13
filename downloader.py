import os
import requests
import json
from google_auth_oauthlib.flow import InstalledAppFlow
from google.auth.transport.requests import Request
import pickle

# Scope required to read and download photos
SCOPES = ['https://www.googleapis.com/auth/photoslibrary.readonly']

def authenticate():
    creds = None
    if os.path.exists('token.pickle'):
        with open('token.pickle', 'rb') as token:
            creds = pickle.load(token)

    if not creds or not creds.valid:
        if creds and creds.expired and creds.refresh_token:
            creds.refresh(Request())
        else:
            flow = InstalledAppFlow.from_client_secrets_file('credentials.json', SCOPES)
            creds = flow.run_local_server(port=0)
        with open('token.pickle', 'wb') as token:
            pickle.dump(creds, token)

    return creds

def list_photos(creds, page_size=5):
    url = f"https://photoslibrary.googleapis.com/v1/mediaItems?pageSize={page_size}"
    headers = {"Authorization": f"Bearer {creds.token}"}
    res = requests.get(url, headers=headers)
    res.raise_for_status()
    items = res.json().get('mediaItems', [])
    return items

def download_photo(photo_url, filename):
    res = requests.get(photo_url)
    with open(filename, 'wb') as f:
        f.write(res.content)
    print(f"Photo saved: {filename}")

if __name__ == "__main__":
    creds = authenticate()
    photos = list_photos(creds, page_size=5)

    for i, photo in enumerate(photos):
        base_url = photo['baseUrl']
        filename = f"photo_{i+1}.jpg"
        download_photo(base_url + "=d", filename)  # '=d' downloads original