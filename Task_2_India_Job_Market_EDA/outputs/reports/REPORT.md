# India Data Analyst Job Market
## Exploratory Data Analysis Report

**Project:** CodeAlpha Data Analytics Internship
**Task:** Exploratory Data Analysis
**Data Source:** Naukri.com
**Recorded Scrape Date:** 10 June 2025
**Final Analysis Population:** 1,009 Unique Job Postings

---

## 1. Executive Summary

This project presents an exploratory data analysis of Data Analyst job postings in India using Python, Pandas and Matplotlib.

The original dataset contained 23,201 records. A title-based filter identified 1,112 records containing the phrase "Data Analyst". After investigating and consolidating repeated valid job URLs, the final dataset contained 1,009 unique job postings.

The analysis explores job-title patterns, geographic distribution, work arrangements, experience requirements, advertised salary ranges and technical skills.

The major findings include:

- Bangalore had the highest number of recognised city mentions, with 327 postings.
- On-site opportunities accounted for approximately 81.27% of the selected postings.
- SQL, Power BI and Python were the three most frequently recognised technical skills.
- The largest experience group was more than 5 to 8 years.
- The median advertised salary midpoint was ₹8 LPA among 126 postings with valid paid salary information.

**Data-date clarification:** Although the original CSV filename contains `2026`, its recorded scrape date is June 10, 2025. This report analyses that historical snapshot and does not represent live 2026 job-market conditions.

---

## 2. Dataset Overview

| Dataset Attribute | Value |
|---|---:|
| Original records | 23,201 |
| Original columns | 32 |
| Records matching title filter | 1,112 |
| Unique postings after consolidation | 1,009 |
| Repeated URL groups | 55 |
| Excess repeated records consolidated | 103 |
| Posting-date conflict groups | 1 |
| Valid experience records | 1,007 |
| Available skill records | 981 |
| Valid paid salary records | 126 |

### 2.1 Analysis Scope

The analysis uses a case-insensitive regular expression to select job titles containing the phrase `Data Analyst`:

`r"\bdata\s+analyst\b"`

This is a title-based selection, not a filter requiring the original `role_category` to equal `Data Analyst`.

Consequently, some selected postings belong to other source role categories. The findings should be interpreted according to this defined selection method.

### 2.2 Data Source and Date

The dataset records Naukri.com as its source and June 10, 2025 as its scrape date.

It represents a single historical snapshot, not a continuously updated representation of India's technology job market.

---

## 3. Data Cleaning and Preparation

Data cleaning was implemented in `clean_data.py`.

The major operations included:

1. Loading and inspecting the original dataset.
2. Selecting job titles containing the Data Analyst phrase.
3. Checking missing and repeated job URLs.
4. Consolidating repeated valid URLs.
5. Preserving source-record identifiers and location variants.
6. Recording posting-date conflicts.
7. Validating advertised experience ranges.
8. Reprocessing salary values from their original text.
9. Separating paid, unpaid and undisclosed salary records.
10. Recalculating skill counts from available skill descriptions.
11. Exporting the cleaned dataset and cleaning audit tables.

### 3.1 Duplicate URL Handling

The title-based filter initially produced 1,112 source records.

| Measure | Result |
|---|---:|
| Selected source records | 1,112 |
| Unique valid URLs | 1,009 |
| Repeated URL groups | 55 |
| Excess repeated records | 103 |
| Missing URLs in selected population | 0 |

Repeated records sharing a valid job URL were consolidated into one posting.

Source-record identifiers and location variations were retained to make the consolidation auditable.

One repeated URL group contained conflicting posting-date values. The conflict was recorded instead of arbitrarily selecting one date.

### 3.2 Experience Validation

| Measure | Records |
|---|---:|
| Valid experience records | 1,007 |
| Invalid experience records | 2 |

Invalid experience ranges were excluded from experience analysis.

The midpoint of each valid minimum and maximum experience value was used to assign the posting to an experience band.

This midpoint is an analytical approximation, not an exact experience requirement specified by the employer.

### 3.3 Salary Processing

Salary values were reparsed from their original text and standardised into annual lakhs per annum (LPA).

The parser supports:

- Annual salary values expressed in lakhs.
- Annual salary values expressed in rupees.
- Mixed rupee and lakh ranges.
- Monthly salary values converted into annual LPA.
- Unpaid salary descriptions.
- Undisclosed salary descriptions.

The resulting classifications were:

| Salary Classification | Records |
|---|---:|
| Paid annual LPA | 122 |
| Paid annual rupees | 2 |
| Paid monthly, annualised | 2 |
| Unpaid | 26 |
| Undisclosed | 857 |
| Unparseable or invalid | 0 |

The 126 paid records form the salary-analysis population.

Unpaid postings were not treated as zero-paid salary observations. Undisclosed salaries were excluded from paid-salary statistics.

An advertised range with a zero lower bound was retained when the range was otherwise valid.

---

## 4. Job Title Analysis

The most frequently occurring exact job-title labels included:

| Job Title | Postings |
|---|---:|
| Data Analyst | 364 |
| Senior Data Analyst | 72 |
| Data Analyst Intern | 13 |
| Sr. Data Analyst | 10 |
| Lead Data Analyst | 10 |

The standard Data Analyst title was the most frequently occurring exact label.

Senior, junior, intern and lead variants were also present.

These values represent exact title strings. They are not a fully standardised seniority classification because abbreviations and differently worded titles may describe similar roles.

![Most common Data Analyst job titles](../figures/01_top_job_titles.png)

---

## 5. Geographic Distribution

The most frequently mentioned recognised cities were:

| City | Unique Postings Mentioning City |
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

![Data Analyst job postings by city](../figures/02_top_cities.png)

### 5.1 Geographic Interpretation

Some job postings list more than one city in their original location field.

The analysis counts each unique posting once for every recognised city it mentions.

Therefore:

- City counts can overlap.
- City percentages use all 1,009 unique postings as their denominator.
- City percentages are not mutually exclusive market shares.
- City counts should not be added together to calculate unique postings.

A defined city dictionary was used to recognise city aliases and standardise selected location names.

Unclassified location segments were retained in a separate audit table rather than assigned to a city without a defined mapping.

Consequently, geographic findings depend partly on the coverage of the city dictionary.

---

## 6. Work-Mode Analysis

The distribution of work arrangements was:

| Work Mode | Postings | Percentage |
|---|---:|---:|
| On-site | 820 | 81.27% |
| Hybrid | 105 | 10.41% |
| Remote | 84 | 8.33% |

On-site opportunities represented the largest share of the selected postings.

![Distribution of job postings by work mode](../figures/03_work_mode_distribution.png)

### Interpretation

The dataset indicates that on-site roles were substantially more common than hybrid and remote roles in this particular historical snapshot.

This finding describes the recorded work-mode labels. It should not be generalised to every employer, job platform or current vacancy in India.

---

## 7. Experience Requirements

The midpoint of each valid advertised experience range was used to assign postings to experience bands.

| Experience Band | Postings |
|---|---:|
| 0–1 years | 46 |
| More than 1–3 years | 222 |
| More than 3–5 years | 287 |
| More than 5–8 years | 336 |
| More than 8 years | 116 |
| **Total** | **1,007** |

The largest experience group was more than 5 to 8 years, containing 336 postings.

![Experience requirement distribution](../figures/04_experience_distribution.png)

![Experience midpoint histogram](../figures/05_experience_histogram.png)

Using the midpoint is an analytical simplification. It does not mean that employers specified one exact experience requirement.

For example, a posting advertising a range of 3–7 years is represented by its midpoint rather than being counted across multiple experience groups.

---

## 8. Technical Skill Demand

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

![Most frequently requested technical skills](../figures/06_top_skills.png)

### 8.1 Skill Coverage

| Measure | Postings |
|---|---:|
| Postings with available skill descriptions | 981 |
| Postings with at least one recognised taxonomy category | 818 |
| Postings without a recognised taxonomy match | 163 |
| Defined taxonomy categories | 22 |

### Interpretation

SQL and Power BI were the most frequently recognised technical skills, followed by Python.

Business Intelligence, Excel and Tableau also appeared regularly.

These results indicate the relevance of database querying, reporting, business intelligence and programming skills within the selected posting sample.

The taxonomy groups defined aliases and excludes generic description terms such as `data` and `analytical`.

It is not an exhaustive classification of every possible skill, synonym or spelling variation. Some technologies may not be recognised by the current taxonomy.

Therefore, the results should be interpreted as frequencies under the defined taxonomy, not as a complete inventory of employer requirements.

---

## 9. Advertised Salary Analysis

Only 126 of the 1,009 unique postings had valid paid salary information.

The salary statistics were:

| Salary Measure | Result |
|---|---:|
| Valid paid postings | 126 |
| Median advertised minimum | ₹5.75 LPA |
| Median advertised maximum | ₹10.00 LPA |
| Median advertised range midpoint | ₹8.00 LPA |
| Mean advertised range midpoint | ₹10.30 LPA |
| Minimum advertised lower bound | ₹0 LPA |
| Maximum advertised upper bound | ₹45 LPA |

The midpoint is calculated from the advertised minimum and maximum values for each posting.

![Distribution of advertised salary midpoints](../figures/07_salary_distribution.png)

### 9.1 Salary Interpretation

The median advertised range midpoint was ₹8 LPA, while the mean was approximately ₹10.30 LPA.

The difference between the median and mean indicates that higher advertised values influence the average.

The median is therefore a more robust central summary for this incomplete salary sample.

The advertised salary ranges should not be interpreted as confirmed employee compensation.

Most importantly, these statistics apply to only 126 valid paid-salary postings, not all 1,009 selected postings.

### 9.2 Salary by Work Mode

| Work Mode | Paid Postings | Median Salary Midpoint |
|---|---:|---:|
| Hybrid | 34 | ₹13.50 LPA |
| On-site | 85 | ₹6.50 LPA |
| Remote | 7 | ₹8.00 LPA |

![Salary midpoint by work mode](../figures/08_salary_by_work_mode.png)

### Interpretation and Caution

Hybrid postings had the highest median advertised salary midpoint in this sample.

However, this is a descriptive comparison, not evidence that hybrid work causes higher salaries.

The remote category contains only seven paid observations. Differences in company, location, job seniority, experience requirements and salary disclosure have not been controlled for.

Consequently, these figures should not be used to rank work arrangements by expected compensation.

---

## 10. Key Findings

The exploratory analysis produced the following findings:

1. **Geographic concentration:** Bangalore had the highest number of recognised city mentions, followed by Pune and Mumbai.

2. **Work arrangement:** On-site postings accounted for approximately 81.27% of the selected dataset.

3. **Experience requirements:** More than 5 to 8 years was the largest experience band, with 336 postings.

4. **Technical skills:** SQL, Power BI and Python were the three most frequently recognised technical skill categories.

5. **Salary:** The median advertised salary midpoint was ₹8 LPA among 126 postings with valid paid salary information.

6. **Salary disclosure:** 857 postings had undisclosed salary information, limiting the representativeness of salary analysis.

7. **Data quality:** URL consolidation, original salary-text parsing and experience validation were important for producing more reliable descriptive results.

---

## 11. Limitations

The findings must be interpreted in light of the following limitations:

- The dataset is a single-source historical snapshot recorded on June 10, 2025.
- It does not represent every job platform, employer or geographic market in India.
- The title-based filter may omit related roles using different job-title wording.
- Only 126 postings had valid paid salary values.
- Advertised salary midpoints are estimates, not verified employee compensation.
- Salary comparisons across work arrangements have small and unequal sample sizes.
- City counts overlap when postings list multiple locations.
- Location extraction depends on a defined city dictionary, and some segments remain unclassified.
- Skill frequencies depend on a curated taxonomy and the quality of the original descriptions.
- Experience bands are calculated from range midpoints and do not preserve the full advertised interval.
- The analysis is descriptive and does not establish causal relationships.

---

## 12. Conclusion

This project provides a structured exploratory analysis of Data Analyst-title job postings in the available historical Naukri.com snapshot.

Bangalore, Pune and Mumbai led recognised city mentions. On-site postings represented the largest work-mode category. SQL, Power BI and Python were the most frequently recognised technical skills.

The median advertised salary midpoint was ₹8 LPA among the 126 postings with valid paid salary information. This finding should not be generalised to all job postings in the dataset or to the wider Indian job market.

The project demonstrates a data analytics workflow involving:

- Data inspection and validation.
- Duplicate URL investigation and consolidation.
- Salary and experience parsing.
- Geographic classification.
- Technical skill classification.
- Exploratory data analysis.
- Data visualisation.
- Analytical interpretation and reporting.

---

## 13. Generated Outputs

### Cleaning Outputs

The cleaning pipeline generates:

- `data/processed/data_analyst_jobs_cleaned.csv`
- `outputs/tables/cleaning_summary.csv`
- `outputs/tables/duplicate_url_audit.csv`

### EDA Tables

The EDA pipeline generates tables including:

- `analysis_summary.csv`
- `top_job_titles.csv`
- `top_cities.csv`
- `work_mode_distribution.csv`
- `experience_distribution.csv`
- `top_skills.csv`
- `salary_summary.csv`
- `salary_by_work_mode.csv`
- `salary_status_distribution.csv`
- `location_scope_distribution.csv`
- `unclassified_location_segments.csv`
- `raw_skill_terms.csv`
- `skill_taxonomy_coverage.csv`

### Visualisations

Eight charts are generated in `outputs/figures/`:

1. `01_top_job_titles.png`
2. `02_top_cities.png`
3. `03_work_mode_distribution.png`
4. `04_experience_distribution.png`
5. `05_experience_histogram.png`
6. `06_top_skills.png`
7. `07_salary_distribution.png`
8. `08_salary_by_work_mode.png`

---

## 14. Reproducibility

The project uses two Python scripts.

Install dependencies:

```bash
pip install -r requirements.txt
```

Place the permitted original CSV file at:

`data/raw/indian_tech_jobs_2026.csv`

Run the cleaning script:

```bash
python clean_data.py
```

Then run the exploratory analysis:

```bash
python eda.py
```

The cleaning script must run first because the EDA script uses the processed dataset produced by the cleaning pipeline.

Generated tables and visualisations can be recreated by rerunning these scripts.

---

## 15. Data Usage and Redistribution

The original dataset should only be redistributed when permitted by its applicable licence and the source platform's terms.

Before publishing this project, verify whether the original and processed datasets can be shared publicly.

If redistribution is not permitted, exclude raw and processed datasets from the public repository and explain how an authorised copy can be obtained.

---

**Project:** CodeAlpha Data Analytics Internship
**Task:** Exploratory Data Analysis
**Focus:** Data Analytics