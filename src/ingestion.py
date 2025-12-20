
# Load .env
from dotenv import load_dotenv
import os
import logging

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


from datetime import datetime
from src.scraper import ingest_api
from src.parser import parse_api
from src.converter import list_to_df
from src.spreadsheets import write_df_to_spreadsheets

def run_ingestion():
    retrieved_date = datetime.today().date()
    list_item = list()
    page = int(INPUT_API_START_PAGE)

    while True:        
        logging.info(f"Fetching data from API in page: {page}")

        response_json = ingest_api(
            page=page
        )

        for i, d in enumerate(response_json['items']):
            try:
                data_dict = parse_api(
                    retrieved_date=retrieved_date,
                    d=d
                )

                list_item.append(data_dict)

                logging.info(f"Success fetching data from API in page: {page}")

            except Exception as e:
                logging.warning(f"Some issue on the data page: {page}, index: {i}, error: {e}")

        if not response_json['hasNextPage']:
            if page != response_json['totalPages']:
                logging.warning(f"Missing page, please check your pagination, total_page: {response_json['totalPages']}, current_page: {page}")
            else:
                logging.info(f"Success fetching ALL data from API TOTAL_PAGES: {page}")
                break
        else:
            page += 1

    try:
        logging.info(f"Convert list item to dataframe")
        df_item = list_to_df(
            list_item=list_item
        )
    except Exception as e:
        logging.error(f"Failed to convert list item to dataframe, error: {e}", exc_info=True)

    if bool(SPREADSHEETS_WRITE):
        try:
            logging.info(f"Write item to spreadsheets")
            # Remove irrelevant columns for spreadsheets
            exclude_cols = ['TEMP06-groupNameSkill1', 'TEMP07-groupNameSkill2']
            write_df_to_spreadsheets(
                df_item=df_item[[col for col in df_item.columns if col not in exclude_cols]]
            )
        except Exception as e:
            logging.error(f"Failed to write to spreadsheet, error: {e}", exc_info=True)

    return df_item

if __name__ == "__main__":
    run_ingestion()