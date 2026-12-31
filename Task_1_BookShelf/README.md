
# BookShelf – Category-Aware Web Scraping System

A Python-based web scraping project that collects book information from a multi-page online catalogue, organizes the extracted records into structured datasets, and supports category-based filtering.

Developed as part of the CodeAlpha Data Analytics Internship.

---

## 1. Overview

BookShelf is a web scraping and data extraction project built using Python.

The project uses [Books to Scrape](https://books.toscrape.com/), a fictional bookstore website designed for practicing web scraping.

The scraper retrieves book listings from the website, extracts relevant product information, and stores the results in CSV format.

The category-aware version extends this functionality by discovering category links from the website, collecting books under their respective categories, and allowing users to filter the resulting dataset.
The project focuses on three main operations:

- Collecting structured information from HTML pages.
- Organizing and validating the extracted data.
- Retrieving records based on user-selected categories.

## 2. Project Objectives

The objectives of BookShelf are to:

- Retrieve webpage content using HTTP requests.
- Parse HTML and identify relevant elements using CSS selectors.
- Extract structured book information.
- Navigate multiple catalogue pages using dynamic pagination.
- Discover category links automatically.
- Associate extracted books with their respective categories.
- Generate category-level summary statistics.
- Filter collected records based on user input.
- Export datasets into reusable CSV files.
- Validate the consistency and quality of generated datasets.

## 3. Data Source

**Website:** https://books.toscrape.com/

Books to Scrape is a fictional online bookstore specifically created for web scraping practice.

The website contains approximately 1,000 book listings organized across multiple catalogue pages and categories.

**Data interpretation note:**

The prices and star ratings displayed on this website are sample values. They should not be interpreted as actual commercial prices, genuine customer reviews, or real bookstore performance data.

The collected information is used to demonstrate web scraping, data extraction, data organization, and filtering techniques.

## 4. Technologies Used

| Technology | Purpose |
|---|---|
| Python | Main programming language |
| Requests | Sending HTTP requests and retrieving webpage content |
| BeautifulSoup | Parsing HTML and extracting information |
| Pandas | Organizing, manipulating, and exporting data |
| Regular Expressions | Extracting numerical price values |
| NumPy | Supporting numerical validation |
| CSV | Storing structured datasets |

## 5. System Functionality

### 5.1 Catalogue Scraping

The original scraper retrieves book listings from the website's catalogue pages.

It extracts the following fields:

- Book title
- Price in GBP
- Star rating
- Availability status
- Product URL

The extracted records are organized into a Pandas DataFrame and exported as a CSV file.

### 5.2 Dynamic Pagination

The scraper identifies the next-page link from the webpage rather than relying on a predefined number of pages.

It continues requesting subsequent pages until no next-page link is available.

This makes the pagination logic less dependent on a fixed catalogue size.

### 5.3 Automatic Category Discovery

The category scraper examines the website's category navigation and extracts the available category names and their corresponding URLs.

It then visits the category pages and collects the book information available under each category.

The category name is stored alongside every collected book record.

Category labels are retained as provided by the website rather than manually reclassified.

### 5.4 Category-Based Filtering

The filtering program reads the generated category dataset and displays the available category names.

The user enters a category name, such as:

- Fiction
- Mystery
- Nonfiction
- Travel
- Fantasy

The program matches the input against the available categories, selects the corresponding records, and exports them into a separate CSV file.

For example, selecting `Fiction` generates:

`fiction_books.csv`

This filtering operation uses the locally collected dataset; it does not perform a new live search on the website.

### 5.5 Category-Level Summary

The category summary program groups book records by category and calculates:

- Number of unique books
- Average book price
- Median book price
- Average displayed star rating

The results are sorted by book count and exported into:

`category_summary.csv`

These calculations describe the practice catalogue and are not indicators of actual market demand or customer preferences.

## 6. Data Collection and Processing Workflow

The project follows this workflow:

1. Send an HTTP request to retrieve a webpage.
2. Parse the returned HTML using BeautifulSoup.
3. Identify book listings using CSS selectors.
4. Extract product attributes from each listing.
5. Follow the website's next-page navigation.
6. Discover available categories from the navigation menu.
7. Collect book records from category pages.
8. Organize the records using Pandas DataFrames.
9. Remove duplicate product URLs.
10. Export the collected data into CSV files.
11. Generate category-level statistics.
12. Validate the generated datasets.

## 7. Dataset Structure

### Original Catalogue Dataset

File: `books.csv`

| Column | Description |
|---|---|
| title | Name of the book |
| price_gbp | Displayed book price in GBP |
| rating | Displayed star rating, represented numerically from 1 to 5 |
| availability | Displayed stock availability |
| product_url | URL of the individual book page |

### Category Dataset

File: `books_by_category.csv`

Contains all the fields from the original catalogue dataset, along with:

| Column | Description |
|---|---|
| category | Category associated with the book listing |

### Filtered Dataset

Example file: `fiction_books.csv`

Contains the book records matching the category selected by the user.

### Category Summary

File: `category_summary.csv`

Contains the following aggregated information:

| Column | Description |
|---|---|
| category | Category name |
| book_count | Number of unique book URLs |
| average_price_gbp | Average displayed price |
| median_price_gbp | Median displayed price |
| average_rating | Average displayed star rating |

## 8. Data Validation

The project uses separate validation scripts to check the generated datasets.

The independent category-data validation script performs 13 checks covering:

- Original dataset record count.
- Category dataset record count.
- Uniqueness of product URLs.
- Consistency between the original and category datasets.
- Missing required values.
- Positive price values.
- Valid ratings between 1 and 5.
- Category-level book counts.
- Total records represented in the summary.
- Accuracy of calculated category averages.
- Correct category assignment in filtered output.
- Completeness of the Fiction dataset.

**Recorded validation result during development: 13/13 checks passed.**

The checks verify the stated data-quality conditions. They do not independently establish that every value extracted from the website is semantically correct.

## 9. Project Structure

```text
Task_1_BookShelf/
│
├── scraper.py
├── validate.py
│
├── category_scraper.py
├── filter_books.py
├── category_summary.py
├── validate_category_data.py
│
├── books.csv
├── books_by_category.csv
├── fiction_books.csv
├── category_summary.csv
│
├── requirements.txt
├── README.md
└── .gitignore
```

The `.venv` virtual environment is created locally and excluded from version control.

## 10. Installation and Setup

Clone the repository:

```bash
git clone https://github.com/burhanddinrockz-ui/Codealpha_tasks.git
cd Codealpha_tasks/Task_1_BookShelf
```

Create a Python virtual environment:

```bash
python3 -m venv .venv
```

Activate the environment on macOS:

```bash
source .venv/bin/activate
```

Install the required libraries:

```bash
python -m pip install -r requirements.txt
```

## 11. Running the Programs

### Run the Original Catalogue Scraper

```bash
python scraper.py
```

Output:

`books.csv`

### Validate the Original Dataset

```bash
python validate.py
```

### Run the Category-Aware Scraper

```bash
python category_scraper.py
```

Output:

`books_by_category.csv`

### Filter Books by Category

```bash
python filter_books.py
```

Enter the desired category when prompted.

Example:

```text
Enter the category you want: Fiction
```

Output:

`fiction_books.csv`

The generated filename is based on the selected category.

### Generate Category Summary

```bash
python category_summary.py
```

Output:

`category_summary.csv`

### Run Independent Dataset Validation

```bash
python validate_category_data.py
```

This checks the consistency of the original dataset, category dataset, category summary, and filtered output.

## 12. Limitations

- The scraper depends on the website's existing HTML structure and CSS selectors.
- Changes to the website may require corresponding code updates.
- The project uses a fictional practice catalogue rather than a commercial bookstore.
- Displayed prices and ratings are sample information.
- The scraper does not provide live inventory monitoring or commercial price tracking.
- The category filter operates on the locally collected CSV dataset.
- The project includes basic HTTP timeout and status-code handling but does not implement a full retry and recovery mechanism for transient network failures.
- Category labels are preserved from the source website and are not manually standardized.

## 13. Learning Outcomes

This project provided practical experience in:

- Python-based web scraping.
- HTTP requests and webpage retrieval.
- HTML parsing and CSS selectors.
- Dynamic pagination.
- Category discovery and data extraction.
- Data organization using Pandas.
- Data filtering and aggregation.
- CSV generation.
- Duplicate detection and data validation.
- Structuring and documenting a Python project.

## 14. Acknowledgement

Data source: [Books to Scrape](https://books.toscrape.com/)

Developed as an educational project for the CodeAlpha Data Analytics Internship.

---

**Project:** BookShelf – Category-Aware Web Scraping System<br>
**Domain:** Data Analytics<br>
**Internship Task:** Web Scraping
