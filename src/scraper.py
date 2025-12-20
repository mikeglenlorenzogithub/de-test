
# Load .env
from dotenv import load_dotenv
import os

load_dotenv()

INPUT_API_BASE_URL = os.getenv("INPUT_API_BASE_URL")
INPUT_API_DATA_LIMIT = os.getenv("INPUT_API_DATA_LIMIT")
INPUT_API_START_PAGE = os.getenv("INPUT_API_START_PAGE")

INPUT_DUMP_LOCAL = os.getenv("INPUT_DUMP_LOCAL")
INPUT_DUMP_PATH = os.getenv("INPUT_DUMP_PATH")

PARSE_DUMP_LOCAL = os.getenv("PARSE_DUMP_LOCAL")
PARSE_DUMP_PATH = os.getenv("PARSE_DUMP_PATH")

SPREADSHEETS_WRITE = os.getenv("SPREADSHEETS_WRITE")
SPREADSHEETS_KEY_PATH = os.getenv("SPREADSHEETS_KEY_PATH")
SPREADSHEETS_KEY_URL = os.getenv("SPREADSHEETS_KEY_URL")
SPREADSHEETS_WORKSHEET = os.getenv("SPREADSHEETS_WORKSHEET")

ANALYSIS_INPUT_LOCAL = os.getenv("ANALYSIS_INPUT_LOCAL")

import requests
import pandas as pd

from src.utils import data_export_json

## Ingest API
def ingest_api(
        page: int
    ):

    response = requests.get(
        url=INPUT_API_BASE_URL,
        params={
            'limit': INPUT_API_DATA_LIMIT,
            'page': page,
        }
    )

    print(response.status_code)

    response_json = response.json()

    if bool(INPUT_DUMP_LOCAL):
        data_export_json(
            data=response_json,
            url=INPUT_API_BASE_URL,
            metadata={
                'limit': INPUT_API_DATA_LIMIT,
                'page': page,
            },
            file_path=INPUT_DUMP_PATH.format(page=page)
        )

    return response_json

