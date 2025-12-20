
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

from datetime import datetime

def parse_api(
        retrieved_date: datetime,
        d: dict
    ):

    data_dict = dict()
    data_dict['TEMP08-ciphertext'] = d['ciphertext']
    data_dict['Do Not Delete'] = d['ciphertext'].replace('~', '')
    data_dict['TEMP09-shortName'] = d['shortName']
    data_dict['TEMP12-companyFullName'] = d['agencies'][0]['name']
    data_dict['TEMP15-upworkUrl'] = d['portrait']
    data_dict['Status'] = None # most likely out of this data
    data_dict['Date'] = datetime.fromisoformat(d['lastActivity'].replace("Z", "+00:00")).strftime("%Y-%m-%d")
    data_dict['First name'] = d['shortName'].split()[0]
    data_dict['Last name'] = d['shortName'].split()[-1] if ' ' in d['shortName'] else None
    data_dict['Freelancer'] = None # boolean most likely out of this data
    data_dict['Email'] = None # most likely out of this data
    data_dict['Phone'] = None # most likely out of this data
    data_dict['Company Phone'] = None # most likely out of this data
    data_dict['Job Title'] = d['title']
    data_dict['PD11-Department'] = None # most likely out of this data
    data_dict['PD12-Seniority-Level'] = None # most likely out of this data
    data_dict['PD13-Persona'] = None # most likely out of this data
    data_dict['PC01-Company-Short'] = None # most likely out of this data
    data_dict['PC02-CompanyS'] = None # most likely out of this data
    data_dict['PC06-2nd-person-full'] = None # most likely out of this data
    data_dict['PC07-2nd-person-first'] = None # most likely out of this data
    data_dict['PC08-Website'] = None # most likely out of this data
    data_dict['PD06-Company-Country'] = d['location']['country']
    data_dict['PC10-Company-Linkedin'] =  None # most likely out of this data
    data_dict['PD01-Prospect-Linkedin'] = None # most likely out of this data
    data_dict['Source URL'] = None # most likely out of this data
    data_dict['PD07-Industry'] = None # most likely out of this data
    data_dict['PD09-Company-Size'] = None # most likely out of this data
    data_dict['UN01-Solutions'] = None # most likely out of this data
    data_dict['PD16-SignOff'] = None # most likely out of this data
    data_dict['PD17-SignOffForward'] = None # most likely out of this data
    data_dict['PD10-Daytime'] = None # most likely out of this data
    data_dict['PC03-Client1'] = None # most likely out of this data
    data_dict['PC04-Client2'] = None # most likely out of this data
    data_dict['PC05-Client3'] = None # most likely out of this data
    data_dict['PD02-combinedTotalRevenue'] = d['combinedTotalRevenue']
    data_dict['PD03-totalHourlyJobs'] = d['totalHourlyJobs']
    data_dict['PD14-combinedRecentEarnings'] = d['combinedRecentEarnings']
    data_dict['TEMP01-workingYears'] = d['workingYears']
    data_dict['TEMP02-avgDeadlinesScore'] = d['avgDeadlinesScore']
    data_dict['TEMP03-serviceProfileNames'] = d['serviceProfileNames'][0]
    data_dict['TEMP04-agencyTopRatedStatus'] = d['topRatedStatus']
    data_dict['TEMP05-summarySanitized'] = d['extendedAgencies'][0]['summarySanitized']
    data_dict['TEMP06-skill1'] = d['attrSkills'][0]['skills'][0]['skill']['name'] if len(d.get('attrSkills', '')) > 0 else None # need to parse it
    data_dict['TEMP07-skill2'] = d['attrSkills'][1]['skills'][0]['skill']['name'] if len(d.get('attrSkills', '')) > 1 else None # need to parse it
    data_dict['TEMP10-memberSince'] = datetime.strptime(d['memberSince'], "%B %d, %Y").strftime("%d/%m/%Y")
    data_dict['PD20-memberSince'] = d['memberSince'] # convert to text
    data_dict['TEMP11-combinedRecentEarnings'] = d['combinedRecentEarnings']
    data_dict['TEMP13-combinedTotalRevenue'] = d['combinedTotalRevenue']
    data_dict['TEMP14-description'] = d['description']
    data_dict['TEMP15-avgFeedbackscore'] = d['avgFeedbackScore']
    data_dict['PD18-companyLogo'] = d['extendedAgencies'][0]['logo']
    data_dict['PC09-Owner'] = None # most likely out of this data
    data_dict['PD08-Research-Campaign'] = None # most likely out of this data
    data_dict['TEMP16-Created'] = retrieved_date.strftime("%d/%m/%Y")
    data_dict['Last Modified Date & TIme'] = None # most likely out of this data

    if PARSE_DUMP_LOCAL:
        data_dict['TEMP06-groupNameSkill1'] = d['attrSkills'][0]['groupName'] if len(d.get('attrSkills', '')) > 0 else None # need to parse it
        data_dict['TEMP07-groupNameSkill2'] = d['attrSkills'][1]['groupName'] if len(d.get('attrSkills', '')) > 1 else None # need to parse it

    return data_dict