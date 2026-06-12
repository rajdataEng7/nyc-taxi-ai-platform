import great_expectations as gx
import pandas as pd
import os

def validate_bronze_data():
    print("Starting Data Quality Check...")
    file_path = os.path.join(os.path.dirname(__file__), "../../data/raw/yellow_tripdata_2023-01.parquet")
    
    # Load the data
    df = pd.read_parquet(file_path)
    
    # Convert to a Great Expectations Dataset
    dataset = gx.from_pandas(df)
    
    # Define our business rules (Expectations)
    dataset.expect_column_values_to_not_be_null("VendorID")
    dataset.expect_column_values_to_be_between("passenger_count", min_value=0, max_value=10)
    dataset.expect_column_values_to_be_between("trip_distance", min_value=0.0, max_value=1000.0)
    
    # Run the validation
    results = dataset.validate()
    
    if results["success"]:
        print("✅ Data Quality Check Passed! Data is safe to process.")
    else:
        print("❌ Data Quality Check Failed. Anomalies detected.")

if __name__ == "__main__":
    validate_bronze_data()
