import requests
from bs4 import BeautifulSoup

url="https://example.com"

data=requests.get(url)

soup=BeautifulSoup(data.text,"html.parser")

print(soup.title.text)