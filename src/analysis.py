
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

from src.top_variables import run_top_variables
from src.top_freelancers import run_top_freelancers

def run_analysis():
    try:
        logging.info(f"Run Top 3 Variables Analysis")
        run_top_variables()
        logging.info(f"Success Top 3 Variables Analysis")
    except Exception as e:
        logging.warning(f"Failed Top 3 Variables Analysis, error: {e}")

    try:
        logging.info(f"Run Top 5 Freelancers Analysis")
        run_top_freelancers()
        logging.info(f"Success Top 5 Freelancers Analysis")
    except Exception as e:
        logging.warning(f"Failed Top 5 Freelancers Analysis, error: {e}")

if __name__ == "__main__":
    run_analysis()