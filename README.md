# Gigradar Assigment Test

# Flow Of the Scripts
1. Run mock up API locally using docker (provided by Gigradar)
2. Ingest data from mock up API with pagination and optionally dump local for debugging
3. Write the ingested data to Spreadsheets via API (following the schema from Gigradar)
4. Use Zapier to detect records which the Status changes to READY
5. Trigger message to Telegram via Zapier if referring to number 4 is detected (use token access given by Gigradar)
6. Do not forget to include Agency Name, Freelancer Name, Freelancer Upwork Account Link, and Status
7. Data Analysis:
    a. Find the top 3 variables that have the most impact on freelancer earnings.
    b. Find the top 5 freelancers, including:
        1. freelancer name
        2. company name
        3. one of their services
        4. and two of their skills (formatted as “group name – skill name”).

# Analysis Results
1. Top 3 Variables
![alt text](https://github.com/mikeglenlorenzogithub/de-test/blob/main/data/img/top-3-variables.png)
2. Top 5 Freelancers
![alt text](https://github.com/mikeglenlorenzogithub/de-test/blob/main/data/img/top-5-freelancer.png)

# Zapier Zap Automate Trigger
![alt text](https://github.com/mikeglenlorenzogithub/de-test/blob/main/data/img/zapier-zap.png)

# Details
## 1 Run API locally
1. Open terminal under de-gig-test
2. Start API
    - Execute docker-compose up
    - Background docker-compose up -d -> logs with docker-compose logs -f
3. Stop API - Execute docker-compose down

## 2 Set up environment (linux)
1. Create venv -> python3 -m venv venv
2. Activate your venv -> source venv/bin/activate
3. Install requirements -> pip install -r requirements.txt
4. Set up your .env -> rename .env.template to .env
5. Create GCP account and Project -> Activate spreadsheets API -> Generate key from service account -> insert to .env SPREADSHEETS_KEY_PATH
6. Use spreadsheet key url (taken from URL directly) -> insert to .env SPREADSHEETS_KEY_URL
7. DO NOT set SPREADSHEETS_WRITE true (unless you want to duplicate the current data or already delete the current data in spreadsheets)

## 2 Ingest data
1. Retrieve items all pages with limit 10 items of each page (unfortunately limit only 10)
2. Parse items directly and convert it to pandas dataframe
3. Handle multiple inconsistent data safely
4. Additionally could get first and last name by splitting the shortname

## 3 Write to Spreadsheets
1. Create copy of the mock up Data (provided by Gigradar)
2. Use spreadsheet key url, key service account, and worksheet name to access spreadsheets
3. Handle inconsistent data type and fill empty value with empty string before write the data
4. Minor data type handler on spreadsheets directly referring to the first 3 existing data

## 4 Integrate Zapier with Spreadsheets
1. Create new zap
2. Add Spreadsheets App
3. Choose your account which contains the necessary spreadsheets (copy mock up Data)
4. Choose condition to trigger the zap and Status column
5. Add Filter App
6. Select Status column exact match with READY

## 5 Integrate Zapier with Telegram
1. Join telegram invitation by Gigradar
2. Add Spreadsheets Telegram
3. Choose action that needs to be completed
4. Insert token chat to access telegram bot
5. Insert chat id - you can find it in telegram group chat
6. Select all necessary option
7. Inside the message insert Agency Name, Freelancer Name, Freelancer Upwork Account Link, and Status

## 6 Analysis Top 3 Variables based on Earnings
1. Drop irrelevant columns
2. Separate between string, numeric, and date column
3. Set target which is earnings
4. Fill empty numeric values by 0
5. Convert date to ordinal
6. Convert string to onehot (binary)
7. Use Random Forest model (data is small, the parameters are a lot, using another model would overkill)
8. Sort variables based on feature importance descending -> filter top 3
9. Visualize using barh horizontally and dump to excel file

## 7 Analysis Top 5 Freelancers based on Earnings
1. Select necessary columns
    a. freelancer name
    b. company name
    c. one of their services
    d. and two of their skills (formatted as “group name – skill name”).
    e. earnings
2. Sort rows based on earnings descending -> filter top 5
3. Set desired options
4. Visualize using barh vertically with earnings on top of each bar