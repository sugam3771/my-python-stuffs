import requests

# 1. Use the proper endpoint for current weather
url = "http://api.weatherapi.com/v1/current.json"

api_key = "5fd513d5b6c44741afd165328262806"

# 2. WeatherAPI needs the key and location passed via 'params'
query_params = {
    "key": api_key,
    "q": "damak"  # 'q' is required by WeatherAPI for the city, zip, or coordinates
}

# 3. Use requests.get() instead of response.get()
response = requests.get(url, params=query_params)

# 4. Check if it worked and print the decoded data
if response.status_code == 200:
    data = response.json()
    print(f"Current temp in {data['location']['name']}: {data['current']['temp_c']}°C")
else:
    print(f"Error {response.status_code}: {response.text}")