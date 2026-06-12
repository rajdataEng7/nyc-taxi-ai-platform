import os
import requests

def download_nyc_taxi_data(year: int, month: int, download_dir: str):
    """
    Downloads the Yellow Taxi Trip Data parquet file for a specific year and month
    from the official NYC TLC website.
    """
    # NYC TLC Parquet URL format
    base_url = "https://d37ci6vzurychx.cloudfront.net/trip-data"
    file_name = f"yellow_tripdata_{year}-{month:02d}.parquet"
    download_url = f"{base_url}/{file_name}"
    
    # Ensure directory exists
    os.makedirs(download_dir, exist_ok=True)
    file_path = os.path.join(download_dir, file_name)

    print(f"Downloading {file_name} from {download_url}...")
    
    # Download file in chunks to avoid running out of memory
    response = requests.get(download_url, stream=True)
    if response.status_code == 200:
        with open(file_path, 'wb') as f:
            for chunk in response.iter_content(chunk_size=8192):
                f.write(chunk)
        print(f"Successfully downloaded to {file_path}")
    else:
        print(f"Failed to download data. HTTP Status Code: {response.status_code}")

if __name__ == "__main__":
    # Download January 2023 data as our sample dataset
    data_directory = os.path.join(os.path.dirname(__file__), "../../data/raw")
    download_nyc_taxi_data(year=2023, month=1, download_dir=data_directory)
