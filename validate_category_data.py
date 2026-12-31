import pandas as pd
import numpy as np
from pathlib import Path

# Load project datasets
files = [
    "books.csv",
    "books_by_category.csv",
    "category_summary.csv",
    "fiction_books.csv"
]

for file in files:
    if not Path(file).exists():
        raise FileNotFoundError(f"{file} not found")

original = pd.read_csv("books.csv")
category_data = pd.read_csv("books_by_category.csv")
summary = pd.read_csv("category_summary.csv")
fiction = pd.read_csv("fiction_books.csv")

checks = {}

# 1. Check record counts
checks["Original dataset has 1000 books"] = (
    len(original) == 1000
)

checks["Category dataset has 1000 books"] = (
    len(category_data) == 1000
)

# 2. Check unique product URLs
checks["Original URLs are unique"] = (
    original["product_url"].nunique() == len(original)
)

checks["Category URLs are unique"] = (
    category_data["product_url"].nunique()
    == len(category_data)
)

# 3. Check both scrapers collected the same books
checks["Both datasets contain the same books"] = (
    set(original["product_url"])
    == set(category_data["product_url"])
)

# 4. Check missing values
required_columns = [
    "title",
    "category",
    "price_gbp",
    "rating",
    "availability",
    "product_url"
]

checks["Category dataset has no missing required values"] = (
    not category_data[required_columns].isnull().any().any()
)

# 5. Check numerical values
checks["All prices are positive"] = (
    category_data["price_gbp"].gt(0).all()
)

checks["All ratings are between 1 and 5"] = (
    category_data["rating"].between(1, 5).all()
)

# 6. Check category summary
actual_counts = (
    category_data.groupby("category")["product_url"]
    .nunique()
    .sort_index()
)

summary_counts = (
    summary.set_index("category")["book_count"]
    .sort_index()
)

checks["Category counts match summary"] = (
    actual_counts.equals(summary_counts)
)

checks["Summary accounts for all 1000 books"] = (
    summary["book_count"].sum() == len(category_data)
)

# 7. Check calculated averages
actual_averages = (
    category_data.groupby("category")
    .agg(
        average_price_gbp=("price_gbp", "mean"),
        median_price_gbp=("price_gbp", "median"),
        average_rating=("rating", "mean")
    )
)

saved_averages = summary.set_index("category")

checks["Category averages match"] = all(
    np.isclose(
        actual_averages.loc[cat, col],
        saved_averages.loc[cat, col],
        atol=0.011
    )
    for cat in actual_averages.index
    for col in actual_averages.columns
)

# 8. Check Fiction filtering
expected_fiction = category_data[
    category_data["category"].str.casefold() == "fiction"
]

checks["Fiction file contains only Fiction books"] = (
    fiction["category"].str.casefold().eq("fiction").all()
)

checks["Fiction file has the correct records"] = (
    set(fiction["product_url"])
    == set(expected_fiction["product_url"])
)

# Print validation report
print("\n========== INDEPENDENT DATA VALIDATION ==========\n")

for name, result in checks.items():
    print(f"{name}: {'PASS' if result else 'FAIL'}")

print("\n==============================================")

passed = sum(checks.values())
total = len(checks)

print(f"Tests passed: {passed}/{total}")

if passed != total:
    raise ValueError("Some validation checks failed.")

print("\nAll independent validation checks passed!")
