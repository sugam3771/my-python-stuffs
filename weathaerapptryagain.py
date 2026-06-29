import requests
url= "http://api.weatherapi.com/v1/current.json"
api_key= "5fd513d5b6c44741afd165328262806"
user_city=input("enter a city name: ")
permission_entry={

    "key":api_key,  #to get entry pass to the info
    "q": user_city # to specify which place data we want
}

response=requests.get(url,params=permission_entry)
if response.status_code==200:
    data=response.json()
    print(f"Current temp in {data['location']['name']}: {data['current']['temp_c']}")
else:
    print(f"Error {response.status_code}City not found or API error")