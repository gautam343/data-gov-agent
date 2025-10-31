import requests

url = "https://api.data.gov.in/resource/8b75d7c2-814b-4eb2-9698-c96d69e5f128"
params = {
    "api-key": "",  
    "format": "json",
    "limit": 10
}

response = requests.get(url, params=params)
data = response.json()

for record in data.get('records', []):
    print(record)
