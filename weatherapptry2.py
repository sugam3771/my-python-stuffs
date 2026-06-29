import requests
# taking input and assigining url and api key
url="http://api.weatherapi.com/v1/current.json"
api_key="5fd513d5b6c44741afd165328262806"
user_input=input("Enter a City: ")



specifics_nigga={
    "key":api_key,
    "q":user_input
}

response=requests.get(url,params=specifics_nigga)
if response.status_code==200:
    data=response.json()
    print(f"Current temp in {data['location']['name']}: {data['current']['temp_c']}")
else:
    print(f"Error {response.status_code} City not found or API error ...")