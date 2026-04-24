import requests
from bs4 import BeautifulSoup
import pandas as pd

url = "http://books.toscrape.com/"
response = requests.get(url)

soup = BeautifulSoup(response.text, "html.parser")

titles = []
prices = []

books = soup.find_all("article", class_="product_pod")

for book in books:
    titles.append(book.h3.a["title"])
    prices.append(book.find("p", class_="price_color").text)

data = pd.DataFrame({
    "Title": titles,
    "Price": prices
})

data.to_csv("books.csv", index=False)
data.to_json("books.json", orient="records", indent=4)

print("Done!")