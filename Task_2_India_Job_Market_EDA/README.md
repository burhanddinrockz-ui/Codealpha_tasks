# India Data Analyst Job Market — Exploratory Data Analysis

## 1. Project Overview

An exploratory data analysis project investigating Data Analyst job postings in India using Python, Pandas and Matplotlib.

The project examines job-title patterns, geographic demand, work arrangements, experience requirements, advertised salaries and technical skills requested by employers.

**Dataset source recorded:** Naukri.com
**Recorded scrape date:** 10 June 2025
**Unique job postings analysed:** 1,009

> **Data date clarification:** Although the original dataset filename contains `2026`, its recorded scrape date is June 10, 2025. This project analyses that historical snapshot and does not represent live 2026 job-market conditions.

## 2. Project Objectives

- Identify frequently advertised Data Analyst job titles.
- Analyse cities mentioned in job locations.
- Understand the distribution of on-site, hybrid and remote opportunities.
- Examine advertised experience requirements.
- Identify frequently requested technical skills.
- Analyse advertised salary ranges where salary information is available.
- Document data-quality issues and cleaning decisions.

## 3. Dataset Overview

The original dataset contained 23,201 records and 32 columns.

A title-based filter identified 1,112 source records containing the phrase "Data Analyst". After consolidating repeated valid job URLs, the final analysis contained 1,009 unique postings.

| Metric | Result |
|---|---:|
| Original records | 23,201 |
| Original columns | 32 |
| Matching source records | 1,112 |
| Unique postings after consolidation | 1,009 |
| Repeated URL groups | 55 |
| Excess repeated records consolidated | 103 |
| Valid experience records | 1,007 |
| Available skill records | 981 |
| Valid paid salary records | 126 |

### Analysis Scope

The selection uses a case-insensitive regular expression matching the phrase `Data Analyst` in the `job_title` column:

`r"\bdata\s+analyst\b"`

This is a title-based selection, not a filter requiring the source `role_category` to equal `Data Analyst`. Therefore, postings with related source categories may also be included.

## 4. Technologies and Tools

- **Python** — Data processing and analysis
- **Pandas** — Data cleaning, transformation and aggregation
- **Matplotlib** — Data visualisation
- **Regular Expressions** — Text matching and salary processing
- **CSV** — Data storage and exchange
- **Git and GitHub** — Version control and project management

## 5. Project Structure

```text
CodeAlpha_India_Job_Market_EDA/
│
├── data/
│   ├── raw/
│   │   └── indian_tech_jobs_2026.csv
│   │
│   └── processed/
│       └── data_analyst_jobs_cleaned.csv
│
├── outputs/
│   ├── figures/
│   │   ├── 01_top_job_titles.png
│   │   ├── 02_top_cities.png
│   │   ├── 03_work_mode_distribution.png
│   │   ├── 04_experience_distribution.png
│   │   ├── 05_experience_histogram.png
│   │   ├── 06_top_skills.png
│   │   ├── 07_salary_distribution.png
│   │   └── 08_salary_by_work_mode.png
│   │
│   ├── reports/
│   │
│   └── tables/
│
├── clean_data.py
├── eda.py
├── requirements.txt
└── README.md
```

## 6. Data Cleaning and Preparation

The cleaning pipeline was implemented in `clean_data.py`.

The major steps were:

1. Load and inspect the original dataset.
2. Filter job titles containing the phrase Data Analyst.
3. Check missing and repeated job URLs.
4. Consolidate repeated valid URLs into unique postings.
5. Preserve source-record identifiers and location variants.
6. Record posting-date conflicts instead of silently selecting a conflicting value.
7. Validate advertised experience ranges.
8. Reparse salary values from the original salary text.
9. Separate paid, unpaid and undisclosed salary records.
10. Recalculate skill counts from available skill descriptions.
11. Export the cleaned dataset and cleaning audit tables.

### Experience Validation

| Measure | Records |
|---|---:|
| Valid experience records | 1,007 |
| Invalid experience records | 2 |

Invalid experience ranges were excluded from experience analysis.

### Salary Processing

Salary values were standardised into annual lakhs per annum (LPA).

The parser handles:
- Annual salary ranges expressed in lakhs.
- Annual salary ranges expressed in rupees.
- Mixed rupee and lakh ranges.
- Monthly salary values, annualised into LPA.
- Unpaid salary descriptions.
- Undisclosed salary descriptions.

The resulting salary classifications were:

| Salary classification | Records |
|---|---:|
| Paid annual LPA | 122 |
| Paid annual rupees | 2 |
| Paid monthly, annualised | 2 |
| Unpaid | 26 |
| Undisclosed | 857 |
| Unparseable or invalid | 0 |

A zero advertised lower bound was retained when the salary range was otherwise valid. Unpaid postings were not treated as zero-paid salary observations.

## 7. Exploratory Data Analysis

The exploratory analysis is implemented in `eda.py`.

### 7.1 Job Title Distribution

The most frequent exact job-title labels were:

| Job Title | Postings |
|---|---:|
| Data Analyst | 364 |
| Senior Data Analyst | 72 |
| Data Analyst Intern | 13 |
| Sr. Data Analyst | 10 |
| Lead Data Analyst | 10 |

The standard Data Analyst title was the most frequent exact label.

These counts are based on exact title text, not a fully standardised seniority classification.

### 7.2 Geographic Distribution

The most frequently mentioned recognised cities were:

| City | Unique Postings |
|---|---:|
| Bangalore | 327 |
| Pune | 165 |
| Mumbai | 144 |
| Gurgaon | 112 |
| Chennai | 100 |
| Delhi | 67 |
| Hyderabad | 65 |
| Noida | 54 |
| Kolkata | 39 |
| Ahmedabad | 28 |

Bangalore recorded the highest number of recognised city mentions, followed by Pune and Mumbai.

**Location methodology:** Some postings contain multiple cities in their location descriptions. Each unique posting is counted once for every recognised city it mentions. Consequently, city counts and percentages overlap and must not be interpreted as mutually exclusive market shares.

Unclassified location segments are retained in a separate audit table rather than being assigned to cities without a defined mapping.

### 7.3 Work-Mode Distribution

| Work Mode | Postings | Percentage |
|---|---:|---:|
| On-site | 820 | 81.27% |
| Hybrid | 105 | 10.41% |
| Remote | 84 | 8.33% |

On-site postings represented the largest share of the selected dataset.

These figures describe the work-mode labels in this particular snapshot and should not be generalised to all Indian employers.

### 7.4 Experience Requirements

Experience requirements were grouped using the midpoint of each valid advertised experience range.

| Experience Band | Postings |
|---|---:|
| 0–1 years | 46 |
| More than 1–3 years | 222 |
| More than 3–5 years | 287 |
| More than 5–8 years | 336 |
| More than 8 years | 116 |

The largest experience group was more than 5 to 8 years, with 336 postings.

Using the midpoint is an analytical simplification and does not imply that employers specified one exact experience requirement.

### 7.5 Technical Skill Demand

A curated taxonomy containing 22 technical skill categories was applied to the available skill descriptions.

The most frequently recognised skills were:

| Technical Skill | Postings | Percentage |
|---|---:|---:|
| SQL | 287 | 29.26% |
| Power BI | 251 | 25.59% |
| Python | 185 | 18.86% |
| Business Intelligence | 144 | 14.68% |
| Excel | 113 | 11.52% |
| Tableau | 103 | 10.50% |
| Data Management | 101 | 10.30% |
| Automation | 98 | 9.99% |
| Data Visualization | 87 | 8.87% |
| Machine Learning | 78 | 7.95% |

Percentages use the 981 postings with available skill descriptions as the denominator.

SQL, Power BI and Python were the leading recognised technical skills.

The taxonomy combines defined aliases and excludes generic description terms such as `data` and `analytical`. It does not claim to capture every possible skill, synonym or spelling variation.

Of the 981 postings with available skill descriptions, 818 contained at least one recognised taxonomy category.

### 7.6 Advertised Salary Analysis

Only 126 postings had valid paid salary information.

| Salary Metric | Result |
|---|---:|
| Valid paid postings | 126 |
| Median advertised minimum | ₹5.75 LPA |
| Median advertised maximum | ₹10.00 LPA |
| Median advertised range midpoint | ₹8.00 LPA |
| Mean advertised range midpoint | ₹10.30 LPA |
| Minimum advertised lower bound | ₹0 LPA |
| Maximum advertised upper bound | ₹45 LPA |

The advertised salary midpoint is calculated from the minimum and maximum salary values for each valid paid posting.

**Important:** The ₹8 LPA median applies only to the 126 postings with valid paid salary information, not to all 1,009 postings. Advertised salary midpoints are estimates, not confirmed employee compensation.

#### Salary by Work Mode

| Work Mode | Paid Postings | Median Salary Midpoint |
|---|---:|---:|
| Hybrid | 34 | ₹13.50 LPA |
| On-site | 85 | ₹6.50 LPA |
| Remote | 7 | ₹8.00 LPA |

These results are descriptive comparisons only. The remote category has only seven paid observations. Differences in seniority, location, employer and salary disclosure have not been controlled for.

Therefore, these figures do not establish that one work mode pays more than another.

## 8. Generated Visualisations

The project generates eight Matplotlib visualisations:

| Chart | Filename |
|---|---|
| Most common job titles | `01_top_job_titles.png` |
| City mentions | `02_top_cities.png` |
| Work-mode distribution | `03_work_mode_distribution.png` |
| Experience distribution | `04_experience_distribution.png` |
| Experience histogram | `05_experience_histogram.png` |
| Technical skill demand | `06_top_skills.png` |
| Advertised salary distribution | `07_salary_distribution.png` |
| Salary by work mode | `08_salary_by_work_mode.png` |

All charts are stored in `outputs/figures/`.

### Generated Analysis Tables

The analysis also exports CSV tables covering:
- Analysis summary
- Top job titles
- Top cities
- Work-mode distribution
- Experience distribution
- Technical skill demand
- Salary summary
- Salary by work mode
- Salary status distribution
- Location scope distribution
- Unclassified location segments
- Raw skill terms
- Skill taxonomy coverage

The cleaning pipeline additionally generates `cleaning_summary.csv` and `duplicate_url_audit.csv`.

## 9. How to Run the Project

### Prerequisites

- Python 3.10 or later
- pip

### Step 1: Clone the repository

```bash
git clone <YOUR_GITHUB_REPOSITORY_URL>
cd CodeAlpha_India_Job_Market_EDA
```

### Step 2: Create and activate a virtual environment

**macOS / Linux:**

```bash
python3 -m venv .venv
source .venv/bin/activate
```

**Windows PowerShell:**

```powershell
py -m venv .venv
.venv\Scripts\Activate.ps1
```

### Step 3: Install dependencies

```bash
pip install -r requirements.txt
```

### Step 4: Prepare the source dataset

Place the original CSV at:

```text
data/raw/indian_tech_jobs_2026.csv
```

Check the applicable data licence and redistribution conditions before publishing the source or processed data.

### Step 5: Run data cleaning

```bash
python clean_data.py
```

This generates the cleaned dataset in `data/processed/` and cleaning audit tables in `outputs/tables/`.

### Step 6: Run exploratory data analysis

```bash
python eda.py
```

This generates the analysis tables and eight visualisations.

## 10. Limitations

- The dataset is a single-source historical snapshot recorded on June 10, 2025.
- It does not represent every job platform, employer or city in India.
- The title-based filter may exclude related roles that use different job-title wording.
- Salary information is available for only 126 postings.
- Advertised salary midpoints are estimates, not confirmed compensation.
- Salary comparisons across work modes have small and unequal sample sizes.
- City counts overlap when postings mention multiple locations.
- Location classification depends on a defined city dictionary; some segments remain unclassified.
- Skill frequencies depend on the curated taxonomy and the quality of the source descriptions.
- The analysis is descriptive and does not establish causal relationships.

## 11. Data Usage and Reproducibility

The original and processed datasets should only be redistributed when permitted by the applicable source licence and terms.

If the raw dataset is excluded from the GitHub repository, users must obtain the permitted source file separately and place it in the expected location described above.

The analysis can be regenerated by running:

```bash
python clean_data.py
python eda.py
```

The project uses reproducible Python scripts rather than relying exclusively on manually prepared analysis tables.

## 12. Conclusion

This project provides a structured exploratory analysis of Data Analyst-title job postings in the available historical Naukri.com snapshot.

Bangalore, Pune and Mumbai led recognised city mentions. On-site opportunities represented the largest work-mode category. SQL, Power BI and Python were the most frequently recognised technical skills.

The median advertised salary midpoint was ₹8 LPA among the 126 postings with valid paid salary information. This result should not be generalised to the entire dataset.

The project demonstrates a data analytics workflow covering data inspection, validation, deduplication, parsing, classification, exploratory analysis, visualisation and documentation.

---

**Project:** CodeAlpha Data Analytics Internship
**Task:** Exploratory Data Analysis
**Focus:** Data Analytics
