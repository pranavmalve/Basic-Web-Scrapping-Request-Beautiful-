import requests
import bs4

file_path ="D:\Pranav\Web scrappping\index.html"
with open(file_path,'r') as f:
    html_response = f.read()

soup = bs4.BeautifulSoup(html_response,'html.parser')


ul_content = soup.body.ul.descendants # descendants attribute :- get all children tag

for items in ul_content:
    if items!='\n':
        print(items.text.strip())

# descendants give  tag then inside tag   and then content in  output         
#we will use children tag mostly bcoz of this


parent_tag = soup.body.ul.li.parent # parent attribute :- get parent tag
print(parent_tag.text)

parents_tag = soup.body.ul.li.parents # parent attribute :- get all parent tag
for i in parents_tag:
    print(i)
    print(i.name)