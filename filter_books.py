import pandas as pd
import re


df = pd.read_csv("books_by_category.csv")


def normalize(value):
    """Normalize category names for easier matching."""

    return re.sub(
        r"[^a-z0-9]",
        "",
        str(value).casefold()
    )


categories = sorted(
    df["category"].dropna().unique()
)

print("\n========== AVAILABLE CATEGORIES ==========")

for category in categories:
    print("-", category)


user_choice = input(
    "\nEnter the category you want: "
).strip()

# Match the user's input with available categories

category_lookup = {
    normalize(category): category
    for category in categories
}

selected_key = normalize(user_choice)

if selected_key not in category_lookup:

    print("\nCategory not found.")
    print("Please enter one of the listed categories.")

else:

    selected_category = category_lookup[selected_key]

    filtered_df = df[
        df["category"] == selected_category
    ].copy()

    # Create a clean filename

    filename = re.sub(
        r"[^a-z0-9]+",
        "_",
        selected_category.lower()
    ).strip("_")

    output_file = f"{filename}_books.csv"

    filtered_df.to_csv(
        output_file,
        index=False
    )

    print("\n========== FILTER RESULTS ==========")

    print("Selected category:", selected_category)

    print("Books found:", len(filtered_df))

    print("\nFirst five books:")

    print(
        filtered_df[
            ["title", "price_gbp", "rating"]
        ].head().to_string(index=False)
    )

    print("\nSaved to:", output_file)
