import pandas as pd
from sqlalchemy import create_engine
import gspread
import os

def load_data(df, csv_path='products.csv'):
    

    try:
        df.to_csv(csv_path, index=False)
        print(f"Data successfully saved to {csv_path}")
    except Exception as e:
        print(f"Error saving to CSV: {e}")


    try:
        if os.path.exists('google-sheets-api.json'):
            gc = gspread.service_account(filename='google-sheets-api.json')
            sheet_title = "Fashion_Studio_Data"
            try:
                sh = gc.open(sheet_title)
            except gspread.SpreadsheetNotFound:
                sh = gc.create(sheet_title)

                sh.share('', role='writer', type='anyone')
            
            worksheet = sh.sheet1
            worksheet.clear()
            

            data_to_write = [df.columns.values.tolist()] + df.astype(str).values.tolist()
            worksheet.update(data_to_write)
            print(f"Data successfully saved to Google Sheets: {sh.url}")
        else:
            print("google-sheets-api.json not found. Skipping Google Sheets load.")
    except Exception as e:
        print(f"Error saving to Google Sheets: {e}")


    try:
        pg_url = os.getenv('POSTGRES_URL')
        if pg_url:
            engine = create_engine(pg_url)
            df.to_sql('products', engine, if_exists='replace', index=False)
            print("Data successfully saved to PostgreSQL database.")
        else:
            print("POSTGRES_URL environment variable not found. Skipping PostgreSQL load.")
    except Exception as e:
        print(f"Error saving to PostgreSQL: {e}")
