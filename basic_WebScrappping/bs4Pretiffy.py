import requests
import bs4

response = requests.get("https://www.cricbuzz.com/")

soup = bs4.BeautifulSoup(response.text, "html5lib.parser")
#BeautifulSoup(Markup,parser)
"""Markup means xml html files parser means kismai parse karna hai  
html ,lxml , html5lib use this code is messed up too accurate but a slow
"""

print(soup.prettify())