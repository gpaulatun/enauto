import requests
from rich import print

url = "https://api.restful-api.dev/objects"
headers = {"accept":"application/json"}

response = requests.get(url, headers=headers)
result=response.json()

print("This are the list of Apple Devices")
for item in result:
    if "Apple" in item["name"]:
        
        print(item["name"])

print("This are the list of Samsung Devices")
for item2 in result:
    if "Samsung" in item2["name"]:
        print(item2["name"])

