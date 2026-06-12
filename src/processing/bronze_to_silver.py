from pyspark.sql import SparkSession
from pyspark.sql.functions import col
import os

def process_bronze_to_silver():
    # Initialize Spark Session (In AWS, Glue provides this automatically)
    spark = SparkSession.builder \
        .appName("BronzeToSilver-NYCTaxi") \
        .getOrCreate()
    
    print("Spark Session Initialized.")
    
    # 1. Read Raw Data from Bronze Layer (simulated via local download path for testing)
    input_path = os.path.join(os.path.dirname(__file__), "../../data/raw/yellow_tripdata_2023-01.parquet")
    df = spark.read.parquet(input_path)
    
    print(f"Total Rows in Bronze: {df.count()}")
    
    # 2. Clean and Transform Data
    # Filter out impossible trip values (Cleaning)
    silver_df = df.filter(
        (col("passenger_count") > 0) & 
        (col("trip_distance") > 0.0) & 
        (col("total_amount") > 0.0)
    )
    
    # Select only the columns needed for Analytics (Optimization)
    silver_df = silver_df.select(
        "tpep_pickup_datetime",
        "tpep_dropoff_datetime",
        "passenger_count",
        "trip_distance",
        "PULocationID",
        "DOLocationID",
        "payment_type",
        "total_amount"
    )
    
    print(f"Total Rows after cleaning (Silver): {silver_df.count()}")
    
    # 3. Write Data to Silver Layer
    # In a real environment we would write directly to S3: "s3://nyc-taxi-silver-raj/taxi-data/..."
    output_path = os.path.join(os.path.dirname(__file__), "../../data/silver/yellow_tripdata_2023-01")
    silver_df.write.mode("overwrite").parquet(output_path)
    print(f"Clean data successfully written to {output_path}")
    
    spark.stop()

if __name__ == "__main__":
    process_bronze_to_silver()
