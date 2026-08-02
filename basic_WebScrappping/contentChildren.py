import requests
import bs4

file_path ="D:\Pranav\Web scrappping\index.html"
with open(file_path,'r') as f:
    html_response = f.read()

soup = bs4.BeautifulSoup(html_response,'html.parser')   
body_content = soup.body.contents # content  gives output in list which take memory


for ele in body_content:
    if ele != '\n':
        print(ele.text)

ul_content = soup.body.ul.children #returns output in iterator which take no space 

for items in ul_content:
    if items!='\n':

        print(items.text.strip())

     