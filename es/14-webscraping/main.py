# Lección 14: web scraping con requests y BeautifulSoup
# Practicamos con una página local para que el ejemplo siempre funcione y no moleste a ningún sitio.
from pathlib import Path
from bs4 import BeautifulSoup

html = (Path(__file__).parent / "sample.html").read_text(encoding="utf-8")
soup = BeautifulSoup(html, "html.parser")

print(soup.title.string)

# Buscar elementos con selectores CSS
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

print("Disponibles:", [p["name"] for p in products if not p["sold_out"]])
print("Enlaces:", [a["href"] for a in soup.find_all("a")])

# Con un sitio real, el código es el mismo; solo cambia cómo obtienes el HTML:
#
#   import requests
#   response = requests.get("https://example.com", headers={"User-Agent": "my-practice-bot"}, timeout=10)
#   response.raise_for_status()
#   soup = BeautifulSoup(response.text, "html.parser")
#
# Antes de hacer scraping de un sitio real: lee sus términos de uso y su archivo /robots.txt, no hagas muchas peticiones seguidas y no recolectes datos personales.
