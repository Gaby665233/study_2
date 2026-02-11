import requests
import json
URL = "https://country.io/names.json"

respons = requests.get(URL)
name = respons.json()
with open("country_list.2.json","w") as file_writer:
    json.dump(respons.text,file_writer)