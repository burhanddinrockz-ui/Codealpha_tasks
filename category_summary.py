import pandas as pd
from pathlib import Path

# Define input and output files
input_file = Path("books_by_category.csv")
output_file = Path("category_summary.csv")

# Check whether the source dataset exists
if not input_file.exists():
    raise FileNotFoundError(
        "books_by_category.csv was not found."
    )

# Load the scraped dataset
df = pd.read_csv(input_file)

# Verify required columns
required_columns = [
    "category",
    "price_gbp",
    "rating",
    "product_url"
]

missing_columns = [
    col for col in required_columns
    if col not in df.columns
]

if missing_columns:
    raise ValueError(
        f"Missing columns: {missing_columns}"
    )

# Ensure numerical columns have numeric values
df["price_gbp"] = pd.to_numeric(
    df["price_gbp"], errors="coerce"
)

df["rating"] = pd.to_numeric(
    df["rating"], errors="coerce"
)

# Aggregate information category-wise
summary = (
    df.groupby("category")
    .agg(
        book_count=("product_url", "nunique"),
        average_price_gbp=("price_gbp", "mean"),
        median_price_gbp=("price_gbp", "median"),
        average_rating=("rating", "mean")
    )
    .reset_index()
)

# Round numerical results
summary["average_price_gbp"] = (
    summary["average_price_gbp"].round(2)
)

summary["median_price_gbp"] = (
    summary["median_price_gbp"].round(2)
)

summary["average_rating"] = (
    summary["average_rating"].round(2)
)

# Sort categories by number of books
summary = summary.sort_values(
    by="book_count",
    ascending=False
)

# Export summary
summary.to_csv(output_file, index=False)

print("\n========== CATEGORY SUMMARY ==========")

print(summary.to_string(index=False))

print("\nTotal categories:", len(summary))
print("Total books:", summary["book_count"].sum())

print("\nSaved successfully:", output_file)
