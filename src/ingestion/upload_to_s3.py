import boto3
import os

def upload_to_s3(file_path: str, bucket_name: str, object_name: str = None):
    """
    Upload a file to an S3 bucket
    """
    if object_name is None:
        object_name = os.path.basename(file_path)

    s3_client = boto3.client('s3')
    
    print(f"Uploading {file_path} to s3://{bucket_name}/{object_name}...")
    try:
        response = s3_client.upload_file(file_path, bucket_name, object_name)
        print("Upload Successful!")
    except Exception as e:
        print(f"Error uploading to S3: {e}")
        return False
    return True

if __name__ == "__main__":
    # Path to the data we downloaded in Task 3.1
    data_file = os.path.join(os.path.dirname(__file__), "../../data/raw/yellow_tripdata_2023-01.parquet")
    
    # The Bronze bucket we created in Task 2.2 using Terraform
    # (Update 'raj' if you used a different name in Terraform)
    target_bucket = "nyc-taxi-bronze-raj"
    
    upload_to_s3(data_file, target_bucket, object_name="taxi-data/year=2023/month=01/yellow_tripdata_2023-01.parquet")
