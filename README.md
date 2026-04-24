Task 8: Web Scraper

Objective

Extract data from websites and store it in a structured format.



Description

This project uses Python to collect data from web pages using libraries like requests and BeautifulSoup.




Features

Scrape website data (titles, prices, product names, etc.)

Extract structured information from HTML

Store data in CSV or JSON file





Requirements

Install required libraries:

pip install requests
pip install beautifulsoup4



How to Run

python web_scraper.py




Working Process

1. Send request to website using requests


2. Get HTML content


3. Parse HTML using BeautifulSoup


4. Extract required data


5. Store data in CSV or JSON file






Sample Output

Product Name     Price
Laptop           50000
Mobile Phone     20000
Headphones       1500

Data saved to:

output.csv OR

data.json





Example Code Flow

import requests
from bs4 import BeautifulSoup

url = "https://example.com"
response = requests.get(url)
soup = BeautifulSoup(response.text, "html.parser")

print(soup.title.text)



Error Handling

Handles invalid URLs

Handles missing data on webpage





Skills Learned

Web scraping basics

HTML parsing

Data extraction

File handling (CSV/JSON)



---

Output

Structured data is displayed in terminal and saved in a file.