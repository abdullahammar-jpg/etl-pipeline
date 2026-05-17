from utils.extract import scrape_main
from utils.transform import transform_data
from utils.load import load_data

def run_etl():
    print("Starting ETL pipeline...")
    
    print("\n--- EXTRACT ---")
    df_raw = scrape_main()
    print(f"Extracted {len(df_raw)} raw rows.")
    
    print("\n--- TRANSFORM ---")
    df_clean = transform_data(df_raw)
    print(f"Data transformed. {len(df_clean)} clean rows remaining.")
    
    print("\n--- LOAD ---")
    load_data(df_clean)
    
    print("\nETL pipeline completed.")

if __name__ == '__main__':
    run_etl()
