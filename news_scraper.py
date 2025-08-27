import requests
from bs4 import BeautifulSoup

url = "https://www.bbc.com/news"
response = requests.get(url)

soup = BeautifulSoup(response.text, "html.parser")

titles = soup.find_all("h2")

for i, title in enumerate(titles[:10], start=1):
    print(f"{i}.{title.get_text(strip=True)}")