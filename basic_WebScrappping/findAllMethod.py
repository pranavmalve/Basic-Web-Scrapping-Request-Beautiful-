import requests
import bs4

#find(name,attrs,id,recursive,string,limit)

file_path = r'D:\Pranav\Web scrappping\index.html'
with open(file_path ,'r') as f:
    html_response = f.read()

html_file = bs4.BeautifulSoup(html_response,'html.parser')

tags = html_file.find_all()
print(tags)
for tag in tags:
    print(tag)
    print("-"*60)
    print(tag.attrs)


tags = html_file.find_all('a',limit =2)#limit means mujhe kitne chahiye
print(tags)
for tag in tags:
    print("-"*60)
    print(tag.attrs['href'])    

info_class = html_file.find_all('p',class_='info')  
for i in  info_class:
    print(info_class)

info_attrs= html_file.find('a',attrs={"href":"https://chatgpt.com/"})
print(info_attrs.text)