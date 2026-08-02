import requests
import bs4

file_path = "D:/Pranav/Web scrappping/index.html"
#file_path = "D:\\Pranav\\Web scrappping\\index.html"
#file_path = r"D:\Pranav\Web scrappping\index.html"
with open(file_path,'r') as f:
    html_response = f.read()

soup =bs4.BeautifulSoup(html_response,'html.parser')    

next_content = soup.body.h1.next_sibling.next_sibling # to get next tag
print(next_content)

previous_content = soup.body.p.previous_sibling.previous_sibling # to get previous tag
print(previous_content)

next_contents = soup.body.h1.next_siblings # to get all next tag 

for items in next_contents:
    print(items.text)

previous_contents = soup.body.h1.previous_siblings # to get all previous tag 

for items in previous_contents:
    print(items.text)    