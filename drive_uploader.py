import os
import pickle
from google.oauth2.credentials import Credentials
from google_auth_oauthlib.flow import InstalledAppFlow
from google.auth.transport.requests import Request
from googleapiclient.discovery import build
from googleapiclient.http import MediaFileUpload

# What permissions we need from Google Drive
SCOPES = ['https://www.googleapis.com/auth/drive']

# Get the directory where this file is located
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
CREDENTIALS_FILE = os.path.join(BASE_DIR, "credentials.json")
TOKEN_FILE = os.path.join(BASE_DIR, "token.pickle")

def authenticate_google_drive():
    """
    Authenticate with Google Drive using OAuth2
    First time: opens browser for login
    After that: uses saved token automatically
    """
    creds = None
    
    # Check if we already have a saved token
    if os.path.exists(TOKEN_FILE):
        with open(TOKEN_FILE, "rb") as token:
            creds = pickle.load(token)
    
    # If no token or token expired, login again
    if not creds or not creds.valid:
        if creds and creds.expired and creds.refresh_token:
            creds.refresh(Request())
        else:
            # Open browser for Google login
            flow = InstalledAppFlow.from_client_secrets_file(
                CREDENTIALS_FILE, SCOPES
            )
            creds = flow.run_local_server(port=0)
        
        # Save token for next time
        with open(TOKEN_FILE, "wb") as token:
            pickle.dump(creds, token)
    
    return build("drive", "v3", credentials=creds)


def upload_to_drive(file_path, folder_name="AutoVault Backups"):
    """
    Upload a file to Google Drive
    Creates AutoVault folder if it doesn't exist
    Returns the file link after upload
    """
    try:
        # Authenticate
        service = authenticate_google_drive()
        
        # Create AutoVault folder if doesn't exist
        folder_id = get_or_create_folder(service, folder_name)
        
        # Get file name
        filename = os.path.basename(file_path)
        
        # Upload file
        file_metadata = {
            "name": filename,
            "parents": [folder_id]
        }
        
        media = MediaFileUpload(
            file_path,
            resumable=True
        )
        
        file = service.files().create(
            body=file_metadata,
            media_body=media,
            fields="id, webViewLink"
        ).execute()
        
        print(f"✅ Uploaded to Drive: {filename}")
        return {
            "success": True,
            "file_id": file.get("id"),
            "link": file.get("webViewLink")
        }
        
    except Exception as e:
        print(f"❌ Drive upload failed: {e}")
        return {
            "success": False,
            "error": str(e)
        }


def get_or_create_folder(service, folder_name):
    """
    Find AutoVault folder in Drive
    If not found, create it
    Returns folder ID
    """
    # Search for existing folder
    results = service.files().list(
        q=f"name='{folder_name}' and mimeType='application/vnd.google-apps.folder'",
        fields="files(id, name)"
    ).execute()
    
    folders = results.get("files", [])
    
    if folders:
        return folders[0]["id"]
    else:
        folder_metadata = {
            "name": folder_name,
            "mimeType": "application/vnd.google-apps.folder"
        }
        folder = service.files().create(
            body=folder_metadata,
            fields="id"
        ).execute()
        return folder.get("id")


def get_drive_storage():
    """
    Check how much storage is available on Google Drive
    """
    try:
        service = authenticate_google_drive()
        about = service.about().get(fields="storageQuota").execute()
        quota = about.get("storageQuota", {})
        
        total = int(quota.get("limit", 0))
        used = int(quota.get("usage", 0))
        free = total - used
        
        return {
            "total_gb": round(total / (1024**3), 2),
            "used_gb": round(used / (1024**3), 2),
            "free_gb": round(free / (1024**3), 2)
        }
    except Exception as e:
        return {"error": str(e)}