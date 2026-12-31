import pandas as pd

df = pd.read_csv("books.csv")

print("DATA VALIDATION")
print("----------------------")

checks = {
    "Expected book count": len(df) == 1000,

    "Unique product URLs":
        df["product_url"].nunique() == len(df),

    "No missing values":
        df.isnull().sum().sum() == 0,

    "Valid prices":
        df["price_gbp"].gt(0).all(),

    "Valid ratings":
        df["rating"].between(1, 5).all(),

    "Valid product links":
        df["product_url"].str.startswith(
            "https://books.toscrape.com/"
        ).all()
}

for name, result in checks.items():
    print(f"{name}: {'PASS' if result else 'FAIL'}")

if not all(checks.values()):
    raise ValueError("Dataset validation failed.")

print("\nAll validation checks passed.")