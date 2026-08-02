import requests

response = requests.get("https://www.cricbuzz.com/")
#print(response.content) to work in bit data, images , audio 
print(response.text) #to work on texual data
#print(response.status_code)
"""200 request sucesss
201 request is in process
204 no content to return mostly when we get empty response
404 not found #mostly happen when we give wrong url ,website doesnt exist

"""
