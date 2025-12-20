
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

ANALYSIS_VARIABLES_DUMP_LOCAL = os.getenv("ANALYSIS_VARIABLES_DUMP_LOCAL")
ANALYSIS_VARIABLES_DUMP_PATH = os.getenv("ANALYSIS_VARIABLES_DUMP_PATH")
ANALYSIS_FREELANCERS_DUMP_LOCAL = os.getenv("ANALYSIS_FREELANCERS_DUMP_LOCAL")
ANALYSIS_FREELANCERS_DUMP_PATH = os.getenv("ANALYSIS_FREELANCERS_DUMP_PATH")

import pandas as pd
import matplotlib.pyplot as plt

from src.spreadsheets import read_spreadsheets_to_df

def load_input():

    if ANALYSIS_INPUT_LOCAL:
        df_item = pd.read_excel(PARSE_DUMP_PATH)

    else:
        read_spreadsheets_to_df()

    return df_item

def preprocess_columns(
        df_item: pd.DataFrame
    ):

    # Create copy
    df_free_top = df_item.copy(deep=True)

    # Preprocess necessary information
    df_free_top['combinedRecentEarnings'] = df_free_top['TEMP11-combinedRecentEarnings'].fillna(0)
    df_free_top['freelancerName'] = df_free_top['TEMP09-shortName']
    df_free_top['companyName'] = df_free_top['TEMP12-companyFullName']
    df_free_top['Service'] = df_free_top['TEMP03-serviceProfileNames']
    df_free_top['Skill1'] = df_free_top[['TEMP06-groupNameSkill1', 'TEMP06-skill1']].apply(tuple, axis=1).str.join(' - ')
    df_free_top['Skill2'] = df_free_top[['TEMP07-groupNameSkill2', 'TEMP07-skill2']].apply(tuple, axis=1).str.join(' - ')

    # Get top 5 freelancers based on earnings
    top5_display = df_free_top.sort_values(by='combinedRecentEarnings', ascending=False).reset_index(drop=True).head(5)
    top5_display['Rank'] = top5_display.index
    top5_display['Rank'] = top5_display['Rank'] + 1
    top5_display = top5_display[['Rank', 'combinedRecentEarnings', 'freelancerName', 'companyName', 'Service', 'Skill1', 'Skill2']]

    return top5_display

def visuzalize_top_freelancers(
        top5_display: pd.DataFrame
    ):

    # Convert earnings to million USD
    top5_display['Earnings_M'] = top5_display['combinedRecentEarnings'] / 1_000_000

    bar_width = 0.6
    plt.figure(figsize=(18, 6))
    bars = plt.bar(top5_display['freelancerName'], top5_display['Earnings_M'], width=bar_width, color='skyblue')

    # Add earnings labels on top of bars
    for bar, earning in zip(bars, top5_display['Earnings_M']):
        height = bar.get_height()
        plt.text(
            bar.get_x() + bar.get_width()/2, 
            height + 0.05, 
            f"${earning:.2f}M",  # Earnings label
            ha='center', 
            va='bottom', 
            fontsize=9, 
            fontweight='bold'
        )

    # Add additional info (company, service, skills) below x-axis
    for i, (name, company, service, skill1, skill2) in enumerate(zip(
            top5_display['freelancerName'],
            top5_display['companyName'],
            top5_display['Service'],
            top5_display['Skill1'],
            top5_display['Skill2'])):

        # Clean 'nan' values
        info_lines = [str(company), str(service), str(skill1), str(skill2)]
        info_lines = [line for line in info_lines if line.lower() != 'nan']
        label = "\n".join(info_lines)

        # Position slightly below x-axis
        plt.text(i, -0.05, label, ha='center', va='top', fontsize=8)

    plt.ylabel('Earnings (Million USD)')
    plt.title('Top 5 Freelancers by Earnings')
    plt.xticks(rotation=45, ha='right')
    plt.ylim(bottom=-0.7, top=top5_display['Earnings_M'].max() + 0.3)  # extend y-axis to fit info below bars
    plt.tight_layout()
    plt.show()

    return

def run_top_freelancers():

    df_item = load_input()
    top5_display = preprocess_columns(
        df_item
    )

    visuzalize_top_freelancers(
        top5_display=top5_display
    )

    if bool(ANALYSIS_FREELANCERS_DUMP_LOCAL):
        top5_display.to_excel(ANALYSIS_FREELANCERS_DUMP_PATH, index=False)

    return