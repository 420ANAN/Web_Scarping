
import requests
import pandas as pd

API_KEY = "64132fb396654925a12254ae9a54d11a"
BASE_URL = "https://api.twitterapi.io/2"
HEADERS = {"Authorization": f"Bearer {API_KEY}"}



query = "climate change"
url = f"{BASE_URL}/tweets/search/recent?query={query}&max_results=10"

response = requests.get(url, headers=HEADERS)

if response.status_code == 200:
    data = response.json()
    tweets = data.get("data", [])
    df = pd.DataFrame(tweets)
    print(df.head())
else:
    print("Error:", response.status_code, response.text)



