# CodeAlpha Internship Projects

A portfolio of Python development and data analytics projects completed as part of the **CodeAlpha Internship**.

This repository contains two independent projects covering web scraping, data collection, data cleaning, exploratory data analysis and data visualisation.

Each project has its own source code, dependencies, documentation and outputs.

---

## Projects

### 01. BookShelf — Web Scraping and Data Collection

**Python · Web Scraping · Data Processing · CSV**

A Python-based web scraping project focused on collecting, organising and processing book-related data.

**Key components:**
- Automated book data extraction.
- Category-based scraping.
- Book filtering and data processing.
- Category-level summaries.
- Data validation and quality checks.

**Technologies:** Python, web scraping, CSV processing.

**Project:** [Task 1 — BookShelf](Task_1_BookShelf/)

**Documentation:** [BookShelf README](Task_1_BookShelf/README.md)

---

### 02. India Tech Job Market — Exploratory Data Analysis

**Python · Pandas · Matplotlib · Data Analytics**

An exploratory data analysis project investigating Data Analyst job postings in India.

The analysis examines job-title patterns, geographic distribution, work arrangements, experience requirements, advertised salaries and technical skills.

**Dataset snapshot:** 10 June 2025

**Unique postings analysed:** 1,009

**Recorded source:** Naukri.com

**Key findings:**

| Analysis | Finding |
|---|---:|
| Leading city | Bangalore — 327 postings |
| On-site postings | 820 (81.27%) |
| Most requested skill | SQL — 287 postings |
| Second most requested skill | Power BI — 251 postings |
| Third most requested skill | Python — 185 postings |
| Median advertised salary midpoint | ₹8 LPA* |

*Salary midpoint is calculated using 126 postings with valid paid salary information, not the entire dataset.*

**Technologies:** Python, Pandas, Matplotlib, Regular Expressions.

**Project:** [Task 2 — India Job Market EDA](Task_2_India_Job_Market_EDA/)

**Documentation:** [EDA README](Task_2_India_Job_Market_EDA/README.md)

**Detailed analysis:** [Exploratory Data Analysis Report](Task_2_India_Job_Market_EDA/outputs/reports/REPORT.md)

---

## Project Previews

### India Tech Job Market EDA

**Geographic distribution**

![Top cities](Task_2_India_Job_Market_EDA/outputs/figures/02_top_cities.png)

**Technical skill demand**

![Technical skills](Task_2_India_Job_Market_EDA/outputs/figures/06_top_skills.png)

**Work-mode distribution**

![Work mode](Task_2_India_Job_Market_EDA/outputs/figures/03_work_mode_distribution.png)

---

## Repository Structure

```text
Codealpha_tasks/
│
├── README.md
│
├── Task_1_BookShelf/
│   ├── README.md
│   ├── scraper.py
│   ├── category_scraper.py
│   ├── category_summary.py
│   ├── filter_books.py
│   ├── validate.py
│   ├── validate_category_data.py
│   ├── requirements.txt
│   └── CSV output files
│
└── Task_2_India_Job_Market_EDA/
    ├── README.md
    ├── clean_data.py
    ├── eda.py
    ├── requirements.txt
    └── outputs/
        ├── figures/
        ├── tables/
        └── reports/
            └── REPORT.md
```

Each project is independently organised and maintains its own documentation and dependencies.

---

## Technologies and Skills

| Area | Technologies |
|---|---|
| Programming | Python |
| Data manipulation | Pandas |
| Data visualisation | Matplotlib |
| Data collection | Web Scraping |
| Data processing | CSV, Regular Expressions |
| Quality assurance | Data Validation |
| Version control | Git, GitHub |

---

## Running the Projects

Each project has its own setup instructions and dependency requirements.

### BookShelf

Refer to the [Task 1 documentation](Task_1_BookShelf/README.md) for installation and execution instructions.

### India Job Market EDA

Navigate to the project directory:

```bash
cd Task_2_India_Job_Market_EDA
```

Create and activate a virtual environment:

```bash
python -m venv .venv
source .venv/bin/activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Place an authorised copy of the source dataset at:

`data/raw/indian_tech_jobs_2026.csv`

Run the cleaning pipeline:

```bash
python clean_data.py
```

Run the exploratory analysis:

```bash
python eda.py
```

Refer to the [Task 2 README](Task_2_India_Job_Market_EDA/README.md) for complete instructions.

---

## Data and Reproducibility

The original and processed India job-market datasets are not included in this repository. The source dataset must be obtained separately, subject to the applicable licence and redistribution conditions.

The analysis outputs, Python scripts and documentation are maintained in the project directory.

---

## About This Repository

**Organisation:** CodeAlpha Internship

**Focus:** Python Development and Data Analytics

**Projects included:** BookShelf and India Tech Job Market EDA

This repository is organised to keep projects independent, documented, reproducible and easy to review.