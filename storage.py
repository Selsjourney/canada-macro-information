import os

from azure.storage.blob import BlobServiceClient

CONTAINER = "macro-data"
BLOB_NAME = "macro.db"


def _blob():
    conn = os.environ["AzureWebJobsStorage"]
    service = BlobServiceClient.from_connection_string(conn)
    return service.get_blob_client(CONTAINER, BLOB_NAME)


def download_db(local_path):
    blob = _blob()
    if not blob.exists():
        return
    with open(local_path, "wb") as f:
        f.write(blob.download_blob().readall())


def upload_db(local_path):
    with open(local_path, "rb") as f:
        _blob().upload_blob(f, overwrite=True)
