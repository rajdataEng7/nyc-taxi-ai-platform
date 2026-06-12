from airflow import DAG
from airflow.operators.bash import BashOperator
from datetime import datetime, timedelta

default_args = {
    'owner': 'data_engineering_team',
    'depends_on_past': False,
    'email_on_failure': False,
    'email_on_retry': False,
    'retries': 1,
    'retry_delay': timedelta(minutes=5),
}

# Define the DAG
with DAG(
    'nyc_taxi_medallion_pipeline',
    default_args=default_args,
    description='End-to-end ELT pipeline for NYC Taxi Data',
    schedule_interval='@monthly', # Runs once a month when new TLC data drops
    start_date=datetime(2023, 1, 1),
    catchup=False,
    tags=['nyc_taxi', 'medallion', 'elt'],
) as dag:

    # 1. Ingestion: Download Data
    ingest_data = BashOperator(
        task_id='fetch_taxi_data',
        bash_command='python /Users/rajaedhunuri/.gemini/antigravity/scratch/nyc-taxi-ai-platform/src/ingestion/fetch_data.py ',
    )

    # 2. Upload: Bronze Layer
    upload_bronze = BashOperator(
        task_id='upload_to_bronze_s3',
        bash_command='python /Users/rajaedhunuri/.gemini/antigravity/scratch/nyc-taxi-ai-platform/src/ingestion/upload_to_s3.py ',
    )

    # 3. Quality: Validation
    quality_check = BashOperator(
        task_id='data_quality_validation',
        bash_command='python /Users/rajaedhunuri/.gemini/antigravity/scratch/nyc-taxi-ai-platform/src/quality/data_quality_check.py ',
    )

    # 4. Processing: Bronze to Silver
    bronze_to_silver = BashOperator(
        task_id='pyspark_bronze_to_silver',
        bash_command='export JAVA_HOME="/opt/homebrew/opt/openjdk@17" && python /Users/rajaedhunuri/.gemini/antigravity/scratch/nyc-taxi-ai-platform/src/processing/bronze_to_silver.py ',
    )

    # 5. Processing: Silver to Gold
    silver_to_gold = BashOperator(
        task_id='pyspark_silver_to_gold',
        bash_command='export JAVA_HOME="/opt/homebrew/opt/openjdk@17" && python /Users/rajaedhunuri/.gemini/antigravity/scratch/nyc-taxi-ai-platform/src/processing/silver_to_gold.py ',
    )

    # Define the execution order (Dependencies)
    ingest_data >> upload_bronze >> quality_check >> bronze_to_silver >> silver_to_gold
