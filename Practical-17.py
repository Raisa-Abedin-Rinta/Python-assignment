import requests
from bs4 import BeautifulSoup

html = requests.get("https://quotes.toscrape.com").text
for q in BeautifulSoup(html, "html.parser").select("span.text")[:3]:
    print(q.text)
