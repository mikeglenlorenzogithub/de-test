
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

drop_cols = [
    'TEMP08-ciphertext',
    'Do Not Delete',
    'TEMP09-shortName',
    'TEMP15-upworkUrl',
    'Date',
    'Status',
    'First name',
    'Last name',
    'Freelancer',
    'Email',
    'Phone',
    'Company Phone',
    'PD11-Department',
    'PD12-Seniority-Level',
    'PD13-Persona',
    'PC01-Company-Short',
    'PC02-CompanyS',
    'PC06-2nd-person-full',
    'PC07-2nd-person-first',
    'PC08-Website',
    'PC10-Company-Linkedin',
    'PD01-Prospect-Linkedin',
    'Source URL',
    'PD07-Industry',
    'PD09-Company-Size',
    'UN01-Solutions',
    'PD16-SignOff',
    'PD17-SignOffForward',
    'PD10-Daytime',
    'PC03-Client1',
    'PC04-Client2',
    'PC05-Client3',
    'PD02-combinedTotalRevenue',
    'PD20-memberSince',
    'PD14-combinedRecentEarnings',
    'TEMP05-summarySanitized',
    'TEMP14-description',
    'PD18-companyLogo',
    'PC09-Owner',
    'PD08-Research-Campaign',
    'TEMP13-combinedTotalRevenue',
    'TEMP16-Created',
    'Last Modified Date & TIme',
    'TEMP06-groupNameSkill1',
    'TEMP07-groupNameSkill2',
]


from sklearn.ensemble import RandomForestRegressor
import pandas as pd
import matplotlib.pyplot as plt

from src.spreadsheets import read_spreadsheets_to_df

def load_input():

    if ANALYSIS_INPUT_LOCAL:
        df_item = pd.read_excel(PARSE_DUMP_PATH)

    else:
        read_spreadsheets_to_df()

    return df_item

def analyze_top_variables(
        df_item: pd.DataFrame
    ):

    # Create copy
    df_explore = df_item.copy(deep=True)

    # Drop unnecessary columns
    df_explore.drop(columns=drop_cols, inplace=True)

    # Target feature
    y = df_explore['TEMP11-combinedRecentEarnings'].fillna(0)

    # Convert date to ordinal
    df_explore['TEMP10-memberSince'] = pd.to_datetime(
        df_explore['TEMP10-memberSince'], 
        format='%d/%m/%Y',
        errors='coerce'
    ).map(pd.Timestamp.toordinal)

    df_date = df_explore[['TEMP10-memberSince']]

    # Handle missing numeric values
    numeric_cols = ['PD03-totalHourlyJobs', 'TEMP01-workingYears', 'TEMP02-avgDeadlinesScore', 'TEMP15-avgFeedbackscore']

    for col in numeric_cols:
        df_explore[col] = df_explore[col].fillna(0)

    df_numeric = df_explore[numeric_cols]

    # Handle missing string values
    string_cols = ['TEMP12-companyFullName', 'Job Title', 'PD06-Company-Country', 'TEMP03-serviceProfileNames', 'TEMP04-agencyTopRatedStatus', 'TEMP06-skill1', 'TEMP07-skill2']

    for col in string_cols:
        df_explore[col] = df_explore[col].replace('', 'Unknown').fillna('Unknown')

    # Onehot Encoding (binary)
    df_encoded = pd.get_dummies(df_explore[string_cols], drop_first=True)

    # Merge all features
    X = pd.concat([df_numeric, df_encoded, df_date], axis=1)

    # # Simple correlations
    # corr = X.corrwith(y)
    # top3 = corr.abs().sort_values(ascending=False).head(3)
    # print(top3)

    model = RandomForestRegressor()
    model.fit(X, y)

    importances = pd.Series(model.feature_importances_, index=X.columns).sort_values(ascending=False)
    top3_display = importances.head(3)

    return top3_display

def visualize_top_variables(
        top3_display: pd.DataFrame
    ):

    # Prepare data for barh
    top3_display.columns = ['Feature', 'Importance']

    # Plot barh
    top3_display.sort_values().plot(kind='barh', figsize=(7, 4), color='skyblue')
    plt.xlabel('Feature Importance')
    plt.title('Top 3 Variables Impacting Freelancer Earnings')
    plt.show()

    return

def run_top_variables():

    df_item = load_input()
    top3_display = analyze_top_variables(
        df_item=df_item
    )

    visualize_top_variables(
        top3_display=top3_display
    )

    if bool(ANALYSIS_VARIABLES_DUMP_LOCAL):
        top3_display.to_excel(ANALYSIS_VARIABLES_DUMP_PATH)

    return