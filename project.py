
import requests
from bs4 import BeautifulSoup
import pandas as pd
from urllib.parse import urljoin

# : Website URL
url = "https://webscraper.io/test-sites/e-commerce/static/computers/laptops"

# : Store laptop data
laptops = []

# : Headers
headers = {
    "User-Agent": "Mozilla/5.0"
}

# : Scrape pages
while url and len(laptops) < 100:

    print("Scraping:", url)

    response = requests.get(url, headers=headers, timeout=15)
    response.raise_for_status()

    soup = BeautifulSoup(response.text, "html.parser")

    # : Find laptop cards
    products = soup.select(".thumbnail")

    for product in products:

        # Laptop name
        name_tag = product.select_one(".title")
        name = name_tag.get_text(strip=True) if name_tag else "N/A"

        # Laptop price
        price_tag = product.select_one(".price")
        price = price_tag.get_text(strip=True) if price_tag else "N/A"

        # Laptop description
        desc_tag = product.select_one(".description")
        description = desc_tag.get_text(strip=True) if desc_tag else "N/A"

      
        rating_tag = product.select_one(".ratings")
        rating = rating_tag.get_text(strip=True) if rating_tag else "N/A"

      
        link_tag = product.select_one("a.title")

        link = (
            urljoin(url, link_tag["href"])
            if link_tag and link_tag.get("href")
            else "N/A"
        )

      
        laptops.append({
            "Laptop Name": name,
            "Price": price,
            "Description": description,
            "Rating": rating,
            "Link": link
        })

        if len(laptops) >= 100:
            break

    # : Find next page
    next_button = soup.select_one("ul.pagination li.page-item.active + li a")

    if next_button and next_button.get("href"):
        url = urljoin(url, next_button["href"])
    else:
        url = None

# : Convert into DataFrame
df = pd.DataFrame(laptops)

# : Remove duplicate products
df.drop_duplicates(subset=["Link"], inplace=True)

# : Export CSV
df.to_csv("laptop_data.csv", index=False, encoding="utf-8-sig")

# : Display result
print("\nScraping completed!")
print("Total laptops:", len(df))
print(df.head())

print("\nCSV file saved: laptop_data.csv")

