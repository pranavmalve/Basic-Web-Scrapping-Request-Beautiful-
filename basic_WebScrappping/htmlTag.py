import requests
import bs4

file_path ="D:\Pranav\Web scrappping\index.html"
with open(file_path,'r') as f:
    html_response = f.read()

soup = bs4.BeautifulSoup(html_response,'html.parser')    
print(f"This is html code {soup.html}")
print(f"This is body code {soup.body}")
print(f"This is head code {soup.head}")
print(f"This is ul code {soup.body.ul}")
print(f"This is ul code {soup.body.ul.text.strip()}")#ignore tag  using .text #this string so we can use str methods
print(f"This is ul code {soup.body.h1.text}")#ignore tag  using .text


anchor_tag = soup.a

print(anchor_tag.attrs)
print(anchor_tag["href"])