import requests
import pyttsx3

# specifying the url and the api for requests library
url="http://api.weatherapi.com/v1/current.json"
api="5fd513d5b6c44741afd165328262806"


def take_requests():
    while True:
        user_city=input("Enter a city Name: ")
        specifing_stuffs={

            'key':api,
            'q':user_city
        }
        
        try: # error handling part for network error 
            response=requests.get(url,params=specifing_stuffs)
        except requests.exceptions.RequestException:
            print("Internet connection problem ...")
            continue


        if response.status_code==200:
            data=response.json()
            return f"{data['location']['name']}{data['current']['temp_c']}"
        else:
            print("Invalid city. Try again ...")




def speech_part():
    # loading the voice and stuffs 
    engine=pyttsx3.init()
    engine.setProperty('rate',150)
    engine.say(take_requests())
    engine.runAndWait()

# def getting_data():    # gets the data from the api 
#     specifing_stuffs={

#         'key':api,
#         'q':"Damak"

#     }
#     response=requests.get(url,params=specifing_stuffs)
#     if response.status_code==200:
#         data=response.json()
#         return f"{data['location']['name']} {data['current']['temp_c']}"
#     else:
#         print(f"smth fck up: {response.status_code}")

    

speech_part()