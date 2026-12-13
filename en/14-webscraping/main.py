# Lesson 14: web scraping with requests and BeautifulSoup
# We practice with a local page so the example always works and does not bother any site.
from pathlib import Path
from bs4 import BeautifulSoup

html = (Path(__file__).parent / "sample.html").read_text(encoding="utf-8")
soup = BeautifulSoup(html, "html.parser")

print(soup.title.string)

# Find elements with CSS selectors
products = []
for li in soup.select("li.item"):
    products.append({
        "id": int(li["data-id"]),
        "name": li.select_one(".name").get_text(strip=True),
        "price": int(li.select_one(".price").get_text(strip=True)),
        "sold_out": "sold-out" in li["class"],
    })

for p in products:
    print(p)

print("Available:", [p["name"] for p in products if not p["sold_out"]])
print("Links:", [a["href"] for a in soup.find_all("a")])

# With a real site the code is the same; only how you get the HTML changes:
#
#   import requests
#   response = requests.get("https://example.com", headers={"User-Agent": "my-practice-bot"}, timeout=10)
#   response.raise_for_status()
#   soup = BeautifulSoup(response.text, "html.parser")
#
# Before scraping a real site: read its terms of use and its /robots.txt file, do not send many requests in a row and do not collect personal data.
