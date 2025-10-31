import os
import requests
from dotenv import load_dotenv


load_dotenv()

DATA_GOV_API_KEY = os.getenv("DATA_GOV_API_KEY")
RESOURCE_ID = "8b75d7c2-814b-4eb2-9698-c96d69e5f128"  # Petroleum dataset

BASE_URL = "https://api.data.gov.in/resource"

def fetch_data(limit=10, offset=0, filters=None):
    """
    Fetch data from data.gov.in API for the given resource ID.
    
    Args:
        limit (int): Number of records to fetch.
        offset (int): Starting record index.
        filters (dict): Optional filter parameters.
        
    Returns:
        list: List of records fetched from the API.
    """
    if not DATA_GOV_API_KEY:
        raise ValueError("DATA_GOV_API_KEY not found in .env file")

    params = {
        "api-key": DATA_GOV_API_KEY,
        "format": "json",
        "limit": limit,
        "offset": offset
    }

    # Add filters if provided
    if filters:
        params.update(filters)

    url = f"{BASE_URL}/{RESOURCE_ID}"

    try:
        response = requests.get(url, params=params)
        response.raise_for_status()
        data = response.json()
        records = data.get("records", [])
        return records

    except requests.exceptions.RequestException as e:
        print(f"Error fetching data: {e}")
        return []

def fetch_field_names():
    """
    Fetch field metadata (column names) for the dataset.
    
    Returns:
        list: List of field names if available.
    """
    url = f"{BASE_URL}/{RESOURCE_ID}?api-key={DATA_GOV_API_KEY}&format=json&limit=1"
    try:
        response = requests.get(url)
        response.raise_for_status()
        data = response.json()
        fields = list(data.get("fields", {}).keys()) if "fields" in data else []
        return fields
    except requests.exceptions.RequestException as e:
        print(f"Error fetching field names: {e}")
        return []

if __name__ == "__main__":
    print("🔍 Fetching sample data from data.gov.in...")
    sample = fetch_data(limit=5)
    for i, rec in enumerate(sample, start=1):
        print(f"\nRecord {i}:")
        for k, v in rec.items():
            print(f"  {k}: {v}")
