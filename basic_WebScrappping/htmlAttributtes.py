import requests
import bs4

response = requests.get("https://www.cricbuzz.com/")
""" print(response.url)
print(response.status_code)
print(response.cookies) 
print(response.elapsed) # kitna time laga to process the request and getting response """
#print(response.headers.items())

for key,value in response.headers.items():
    print(f"{key} --> {value}")