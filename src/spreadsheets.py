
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

import gspread
from google.oauth2.service_account import Credentials
import pandas as pd

def write_df_to_spreadsheets(
        df_item: pd.DataFrame
    ):

    SCOPES = [
        "https://www.googleapis.com/auth/spreadsheets",
        "https://www.googleapis.com/auth/drive"
    ]

    creds = Credentials.from_service_account_file(
        SPREADSHEETS_KEY_PATH,
        scopes=SCOPES
    )

    client = gspread.authorize(creds)

    sheet = client.open_by_key(SPREADSHEETS_KEY_URL)
    worksheet = sheet.worksheet(SPREADSHEETS_WORKSHEET)

    worksheet.append_rows(
        df_item.values.tolist(),
        value_input_option="USER_ENTERED"
    )

    return

def read_spreadsheets_to_df():

    SCOPES = [
        "https://www.googleapis.com/auth/spreadsheets",
        "https://www.googleapis.com/auth/drive"
    ]

    creds = Credentials.from_service_account_file(
        SPREADSHEETS_KEY_PATH,
        scopes=SCOPES
    )

    client = gspread.authorize(creds)

    sheet = client.open_by_key(SPREADSHEETS_KEY_URL)
    worksheet = sheet.worksheet(SPREADSHEETS_WORKSHEET)

    df_item = pd.DataFrame(worksheet.get_all_records())

    return df_item