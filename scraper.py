import requests
import pandas as pd
import time
import re

from bs4 import BeautifulSoup
from urllib.parse import urljoin

BASE_URL = "https://books.toscrape.com/"

rating_map = {
    "One": 1,
    "Two": 2,
    "Three": 3,
    "Four": 4,
    "Five": 5
}

all_books = []
visited_urls = set()

session = requests.Session()
session.headers.update({
    "User-Agent": "Mozilla/5.0"
})

url = BASE_URL
page_number = 0

while url:

    # Prevent accidentally visiting the same page twice
    if url in visited_urls:
        print("Repeated page detected. Stopping.")
        break

    visited_urls.add(url)
    page_number += 1

    response = session.get(url, timeout=20)
    response.raise_for_status()

    soup = BeautifulSoup(
        response.text,
        "html.parser"
    )

    books = soup.select("article.product_pod")

    for book in books:

        link = book.select_one("h3 a")

        if link is None:
            continue

        title = link.get("title", "").strip()

        price_text = book.select_one(
            ".price_color"
        ).get_text(strip=True)

        price_match = re.search(
            r"\d+(?:\.\d+)?",
            price_text
        )

        if price_match is None:
            print("Invalid price:", price_text)
            continue

        price_gbp = float(price_match.group())

        rating_classes = book.select_one(
            ".star-rating"
        ).get("class", [])

        rating_word = next(
            (
                word for word in rating_classes
                if word in rating_map
            ),
            None
        )

        rating = rating_map.get(rating_word)

        availability = book.select_one(
            ".availability"
        ).get_text(" ", strip=True)

        product_url = urljoin(
            url,
            link.get("href", "")
        )

        all_books.append({
            "title": title,
            "price_gbp": price_gbp,
            "rating": rating,
            "availability": availability,
            "product_url": product_url
        })

    print(
        f"Page {page_number} completed | "
        f"Books collected: {len(all_books)}"
    )

    # Find the next page dynamically
    next_link = soup.select_one("li.next a")

    if next_link:
        next_url = urljoin(
            url,
            next_link.get("href")
        )

        if next_url in visited_urls:
            print("Next page already visited. Stopping.")
            break

        url = next_url

    else:
        url = None

    time.sleep(0.2)


# Convert records into a DataFrame
df = pd.DataFrame(all_books)

# Remove duplicate product URLs
duplicate_count = df.duplicated(
    subset="product_url"
).sum()

df = df.drop_duplicates(
    subset="product_url"
)

# Save the dataset
df.to_csv("books.csv", index=False)

print("\n========== SCRAPING SUMMARY ==========")
print("Pages visited:", page_number)
print("Total books collected:", len(df))
print("Duplicates removed:", duplicate_count)

print("\nMissing values:")
print(df.isnull().sum())

print("\nFirst five records:")
print(df.head())

print("\nDataset saved as books.csv")