import os
import pickle
from app.utils.config import Config

SCOPES = ["https://www.googleapis.com/auth/youtube.upload"]
CLIENT_SECRET_FILE = Config.YOUTUBE_CLIENT_SECRET_FILE or "client_secret.json"
TOKEN_FILE = "token.pickle"


def authenticate_youtube():
    creds = None

    try:
        from google_auth_oauthlib.flow import InstalledAppFlow
        from google.auth.transport.requests import Request
    except Exception as e:
        raise ImportError(
            "Missing Google auth libraries. Please install requirements: pip install -r requirements.txt"
        ) from e

    # Load existing token if available
    if os.path.exists(TOKEN_FILE):
        with open(TOKEN_FILE, "rb") as token:
            creds = pickle.load(token)

    # Refresh token if expired
    if creds and creds.expired and creds.refresh_token:
        try:
            creds.refresh(Request())
        except Exception as e:
            print("[ERROR] Failed to refresh credentials:", e)
            creds = None
    # If no valid credentials, generate new one
    if not creds:
        if not os.path.isfile(CLIENT_SECRET_FILE):
            raise FileNotFoundError(
                f"YouTube client_secret.json not found at: {CLIENT_SECRET_FILE}. Set YOUTUBE_CLIENT_SECRET_FILE in your .env to the absolute path."
            )
        flow = InstalledAppFlow.from_client_secrets_file(CLIENT_SECRET_FILE, SCOPES)
        creds = flow.run_local_server(port=0)  # free port
        with open(TOKEN_FILE, "wb") as token:
            pickle.dump(creds, token)

    try:
        from googleapiclient.discovery import build
    except Exception as e:
        raise ImportError(
            "Missing google-api-python-client. Install with: pip install google-api-python-client"
        ) from e

    return build("youtube", "v3", credentials=creds)


def upload_to_youtube(video_file: str, title: str, description: str):
    youtube = authenticate_youtube()
    try:
        from googleapiclient.http import MediaFileUpload
    except Exception as e:
        raise ImportError(
            "Missing google-api-python-client. Install with: pip install google-api-python-client"
        ) from e

    request = youtube.videos().insert(
        part="snippet,status",
        body={
            "snippet": {
                "title": title,
                "description": description,
                "tags": ["Podcast", "AI", "Automation"],
                "categoryId": "22",  # People & Blogs
            },
            "status": {"privacyStatus": "public"},
        },
        media_body=MediaFileUpload(video_file, chunksize=-1, resumable=True),
    )

    print("[INFO] Starting upload...")
    response = None
    try:
        while response is None:
            status, response = request.next_chunk()
            if status:
                print(f"[INFO] Upload progress: {int(status.progress() * 100)}%")
    except Exception as e:
        print("[ERROR] Upload failed:", e)
        return None

    if response and "id" in response:
        video_url = f"https://www.youtube.com/watch?v={response['id']}"
        print("✅ Video uploaded:", video_url)
        return video_url
    else:
        print("[ERROR] No video ID in response:", response)
        return None
