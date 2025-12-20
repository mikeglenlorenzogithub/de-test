from pathlib import Path

# Function to ensure folder path before import/export file
def ensure_folder(
        path: str
    ):

    folder_path = Path(path)

    if bool(folder_path.suffixes):
        folder_path = folder_path.parent

    if folder_path.exists():
        print(f"Folder path exist: {folder_path}")
    else:
        folder_path.mkdir(parents=True, exist_ok=True)
        print(f"Folder path doesn't exist, created: {folder_path}")

from typing import Any
from datetime import datetime
import json

# Function to dump data to JSON
def data_export_json(
        data: Any,
        url: str,
        retrieved_date: datetime=datetime.today().date(),
        metadata: dict=None,
        file_path: str='../data/freelancer_raw.json'
    ):
    """
    Saves data to JSON with metadata
    """

    folder_path = '/'.join(file_path.split('/')[:-1])

    # Ensure folder path
    ensure_folder(folder_path)

    # Create payload to export
    if metadata:
        payload = metadata
        payload["retrieved_date"] = str(retrieved_date)
        payload["url"] = url
        payload["data"] = data

    else:
        payload = {
            "content_date": str(retrieved_date),
            "website": url,
            "data": data
        }

    # Export json data
    try:
        with open(file_path, "w", encoding="utf-8") as f:
            json.dump(payload, f, indent=2, ensure_ascii=False)
    except TypeError as e:
        print(e, "=====> Converting data")
        payload["data"] = str(data)

        with open(file_path, "w", encoding="utf-8") as f:
            json.dump(payload, f, indent=2, ensure_ascii=False)

    return file_path