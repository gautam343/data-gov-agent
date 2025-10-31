from google import genai

# initialize with your API key
client = genai.Client(api_key="YOUR_GOOGLE_API_KEY")

# list available models
for m in client.models.list():
    print(m.name)
