import io

from googleapiclient.discovery import build
from google.oauth2 import service_account
from googleapiclient.http import MediaIoBaseUpload

from FileCreatorAPI.settings import BASE_DIR
from .settings import PARENT_FOLDER_ID


def create_file_in_google_drive(name: str, data: str) -> str:
    """
    Создать файл в Google Drive

    :params name имя файла
    :params data содержимое файла

    :return id файла
    """
    credentials_file = f"{BASE_DIR}/GoogleDriveFile/google_drive_api/credentials"
    service = build('drive', 'v3', credentials=service_account.Credentials.from_service_account_file(credentials_file))

    file_metadata = {
        "name": name,
        "mimeType": "text/plain",
        'parents': [PARENT_FOLDER_ID]
    }
    media_body = MediaIoBaseUpload(io.BytesIO(data.encode()), mimetype='text/plain', resumable=True)

    file = service.files().create(body=file_metadata, media_body=media_body, fields="id").execute()

    return file.get("id")
