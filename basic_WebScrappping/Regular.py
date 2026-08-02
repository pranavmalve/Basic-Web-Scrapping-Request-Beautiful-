import requests
import bs4
import re


file_path = r'D:\Pranav\Web scrappping\index.html'
with open(file_path ,'r') as f:
    html_response = f.read()

html_file = bs4.BeautifulSoup(html_response,'html.parser')

allTag= html_file.find_all(['h1','p','ul'])
for every in allTag:
    print(every)
    print("-"*60)

info = html_file.find(string="Smartphone")    
for i in info:
   print(i)

infosis = html_file.find_all(string=re.compile("OTP")) #re.compile("\b\d{4}"\b) #\b koii bhi character aa sakta hai
for number in infosis:
    print(number)


info_phone = html_file.find_all(string=re.compile("phone$"))
for phone in info_phone:
    print(phone)   