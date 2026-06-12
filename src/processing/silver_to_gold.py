from pyspark.sql import SparkSession
from pyspark.sql.functions import col, sum as _sum, avg as _avg, count as _count, to_date
import os

def process_silver_to_gold():
    spark = SparkSession.builder \
        .appName("SilverToGold-NYCTaxi") \
        .getOrCreate()
    
    print("Spark Session Initialized.")
    
    # 1. Read Clean Data from Silver Layer
    input_path = os.path.join(os.path.dirname(__file__), "../../data/silver/yellow_tripdata_2023-01")
    df = spark.read.parquet(input_path)
    
    # 2. Extract the date from pickup datetime
    df = df.withColumn("trip_date", to_date(col("tpep_pickup_datetime")))
    
    # 3. Aggregate Data for the Dashboard (Gold Layer)
    # Group by Date and Pickup Location
    gold_df = df.groupBy("trip_date", "PULocationID").agg(
        _count("*").alias("total_trips"),
        _sum("total_amount").alias("total_revenue"),
        _avg("trip_distance").alias("avg_trip_distance")
    )
    
    print(f"Total Aggregated Rows (Gold): {gold_df.count()}")
    
    # 4. Write Aggregated Data to Gold Layer
    # In AWS: "s3://nyc-taxi-gold-raj/taxi-summary/..."
    output_path = os.path.join(os.path.dirname(__file__), "../../data/gold/daily_summary_2023-01")
    gold_df.write.mode("overwrite").parquet(output_path)
    print(f"Aggregated Gold data successfully written to {output_path}")
    
    spark.stop()

if __name__ == "__main__":
    process_silver_to_gold()
