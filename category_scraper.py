import requests
import pandas as pd
import re
import time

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

session = requests.Session()

session.headers.update({
    "User-Agent": "Mozilla/5.0"
})


def get_soup(url):
    """Download a webpage and parse its HTML."""

    response = session.get(url, timeout=20)
    response.raise_for_status()

    return BeautifulSoup(
        response.content,
        "html.parser"
    )


def get_categories():
    """Extract all category names and their URLs."""

    soup = get_soup(BASE_URL)

    category_links = soup.select(
        "div.side_categories ul.nav-list ul li a"
    )

    categories = []

    for link in category_links:

        name = link.get_text(strip=True)
        href = link.get("href")

        if href:
            categories.append({
                "name": name,
                "url": urljoin(BASE_URL, href)
            })

    if not categories:
        raise ValueError(
            "No categories found. Check the website HTML."
        )

    return categories


def scrape_category(category):
    """Collect all books belonging to one category."""

    books = []

    current_url = category["url"]
    visited_pages = set()

    while current_url:

        if current_url in visited_pages:
            break

        visited_pages.add(current_url)

        soup = get_soup(current_url)

        book_cards = soup.select(
            "article.product_pod"
        )

        for book in book_cards:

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

            price = float(price_match.group())

            rating_classes = book.select_one(
                ".star-rating"
            ).get("class", [])

            rating_word = next(
                (
                    item for item in rating_classes
                    if item in rating_map
                ),
                None
            )

            rating = rating_map.get(rating_word)

            availability = book.select_one(
                ".availability"
            ).get_text(" ", strip=True)

            product_url = urljoin(
                current_url,
                link.get("href", "")
            )

            books.append({

                "title": title,
                "category": category["name"],
                "price_gbp": price,
                "rating": rating,
                "availability": availability,
                "product_url": product_url

            })

        print(
            f"{category['name']}: "
            f"{len(books)} books collected"
        )

        # Discover the next page dynamically

        next_link = soup.select_one(
            "li.next a"
        )

        if next_link:

            current_url = urljoin(
                current_url,
                next_link.get("href")
            )

        else:
            current_url = None

        time.sleep(0.15)

    return books


def main():

    print("Starting BookShelf Category Scraper\n")

    categories = get_categories()

    print("Categories discovered:", len(categories))

    all_books = []

    for category in categories:

        print(
            f"\nScraping category: {category['name']}"
        )

        category_books = scrape_category(category)

        all_books.extend(category_books)

    df = pd.DataFrame(all_books)

    if df.empty:
        raise ValueError("No books were collected.")

    duplicate_count = df.duplicated(
        subset="product_url"
    ).sum()

    df = df.drop_duplicates(
        subset="product_url"
    )

    df.to_csv(
        "books_by_category.csv",
        index=False
    )

    print("\n========== FINAL SUMMARY ==========")

    print("Categories discovered:", len(categories))
    print("Books collected:", len(all_books))
    print("Unique books:", len(df))
    print("Duplicates removed:", duplicate_count)

    print("\nBooks by category:")

    print(
        df["category"].value_counts()
    )

    print("\nMissing values:")

    print(df.isnull().sum())

    print("\nSaved: books_by_category.csv")


if __name__ == "__main__":
    main()
