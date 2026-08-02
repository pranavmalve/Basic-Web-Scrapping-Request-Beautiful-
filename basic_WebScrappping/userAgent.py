import requests
import bs4
from fake_useragent import UserAgent

obj = UserAgent()
obj.chrome
header ={'user-agent':obj.chrome}
response = requests.get("https://www.cricbuzz.com/",header)
#print(response.headers.items())
#some website/web server doesn't allow program to  access data or we scrapping they want the request from web browser so we user useragent then we the website might think we are sending req from web browser
for key,value in response.headers.items():
    print(f"{key} --> {value}")