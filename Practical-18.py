import requests

print(requests.get("https://wttr.in/Chattogram?format=3").text)
