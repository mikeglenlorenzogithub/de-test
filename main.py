from src.ingestion import run_ingestion
from src.analysis import run_analysis

def run():
    run_ingestion()
    run_analysis()

if __name__ == "__main__":
    run()