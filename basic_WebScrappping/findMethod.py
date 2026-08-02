import requests
import bs4

#find(name,attrs,id,recursive)
#recursive means whether to search children recursively default is true

file_path = r'D:\Pranav\Web scrappping\index.html'
with open(file_path ,'r') as f:
    html_response = f.read()

html_file = bs4.BeautifulSoup(html_response,'html.parser')
info = html_file.find('ul',id='social-media')    
print(info.text)


info_class = html_file.find('p',class_='info')    
print(info_class.text)

info_attrs= html_file.find('a',attrs={"href":"https://chatgpt.com/"})
print(info_attrs.text)