from etl.extract import extract_data
from etl.transform import transform_data
from etl.load import load_data

def run_etl():
    # Step 1: Extract data
    raw_data = extract_data()

    # Step 2: Transform data
    processed = transform_data(raw_data)

    # Step 3: Load data
    load_data(processed)

if __name__ == "__main__":
    run_etl()
# This is a simple ETL pipeline that extracts data, transforms it, and then loads it into a destination. The `run_etl` function orchestrates the entire process by calling the extract, transform, and load functions in sequence. 
# This is the main entry point of the ETL pipeline, and it can be executed directly to perform the ETL operations.
