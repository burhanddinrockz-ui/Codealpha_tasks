from pathlib import Path
from collections import Counter
import re

import pandas as pd
import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt


# ============================================================
# 1. PATHS AND CONFIGURATION
# ============================================================

BASE_DIR = Path(__file__).resolve().parent

INPUT_FILE = BASE_DIR / "data" / "processed" / "data_analyst_jobs_cleaned.csv"
TABLES_DIR = BASE_DIR / "outputs" / "tables"
FIGURES_DIR = BASE_DIR / "outputs" / "figures"

TABLES_DIR.mkdir(parents=True, exist_ok=True)
FIGURES_DIR.mkdir(parents=True, exist_ok=True)

TOP_N = 15

MISSING_VALUES = {
    "", "na", "n/a", "none", "null",
    "not available", "not disclosed", "nan"
}


# ============================================================
# 2. HELPER FUNCTIONS
# ============================================================

def is_true(series):
    """Convert common CSV boolean representations into True/False."""
    return (
        series.astype("string")
        .str.strip()
        .str.lower()
        .isin(["true", "1", "yes"])
    )


def clean_category(value):
    """Normalize whitespace and missing category labels."""
    if pd.isna(value):
        return pd.NA

    value = re.sub(r"\s+", " ", str(value)).strip()

    if value.lower() in MISSING_VALUES:
        return pd.NA

    return value


def save_horizontal_bar(
    data,
    label_col,
    value_col,
    title,
    xlabel,
    filename
):
    """Save a consistently formatted horizontal bar chart."""
    if data.empty:
        print(f"Skipped empty chart: {filename}")
        return

    plot_data = data.sort_values(value_col, ascending=True)

    fig, ax = plt.subplots(figsize=(10, 6))

    ax.barh(
        plot_data[label_col].astype(str),
        plot_data[value_col]
    )

    ax.set_title(title, fontsize=14, pad=14)
    ax.set_xlabel(xlabel)
    ax.set_ylabel("")
    ax.grid(axis="x", linestyle="--", alpha=0.35)
    ax.set_axisbelow(True)

    fig.tight_layout()
    fig.savefig(FIGURES_DIR / filename, dpi=160, bbox_inches="tight")
    plt.close(fig)


# ============================================================
# 3. LOAD AND VALIDATE DATA
# ============================================================

if not INPUT_FILE.exists():
    raise FileNotFoundError(
        f"Cleaned dataset not found: {INPUT_FILE}\n"
        "Run python clean_data.py first."
    )

df = pd.read_csv(INPUT_FILE)

required_columns = [
    "job_id",
    "job_title",
    "salary_raw",
    "salary_valid",
    "salary_parse_status",
    "salary_min_lpa_clean",
    "salary_max_lpa_clean",
    "salary_midpoint_lpa_clean",
    "experience_valid",
    "experience_min_yrs_clean",
    "experience_max_yrs_clean",
    "skills_required",
    "work_mode",
]

missing_columns = [
    column for column in required_columns
    if column not in df.columns
]

if missing_columns:
    raise ValueError(f"Missing required columns: {missing_columns}")

if df["job_id"].duplicated().any():
    raise ValueError("Duplicate job_id values found in cleaned dataset.")

print("\n========== DATASET LOADED ==========")
print(f"Rows: {len(df):,}")
print(f"Columns: {len(df.columns)}")


# ============================================================
# 4. PREPARE ANALYSIS FIELDS
# ============================================================

df["job_title_eda"] = df["job_title"].apply(clean_category)

if "location" not in df.columns:
    raise ValueError("Original location column is required for city analysis.")

df["location_eda"] = df["location"].apply(clean_category)

df["work_mode_eda"] = df["work_mode"].apply(clean_category)

df["salary_min_lpa_clean"] = pd.to_numeric(
    df["salary_min_lpa_clean"], errors="coerce"
)
df["salary_max_lpa_clean"] = pd.to_numeric(
    df["salary_max_lpa_clean"], errors="coerce"
)
df["salary_midpoint_lpa_clean"] = pd.to_numeric(
    df["salary_midpoint_lpa_clean"], errors="coerce"
)

df["experience_min_yrs_clean"] = pd.to_numeric(
    df["experience_min_yrs_clean"], errors="coerce"
)
df["experience_max_yrs_clean"] = pd.to_numeric(
    df["experience_max_yrs_clean"], errors="coerce"
)

salary_mask = is_true(df["salary_valid"])
experience_mask = is_true(df["experience_valid"])

paid_df = df.loc[salary_mask].copy()
experience_df = df.loc[experience_mask].copy()

experience_df["experience_midpoint"] = (
    experience_df["experience_min_yrs_clean"]
    + experience_df["experience_max_yrs_clean"]
) / 2

experience_df = experience_df[
    experience_df["experience_midpoint"].notna()
    & (experience_df["experience_midpoint"] >= 0)
]

# Experience groups are calculated from the cleaned numeric values,
# not copied from the source dataset's pre-existing experience tiers.
experience_bins = [0, 1, 3, 5, 8, float("inf")]
experience_labels = ["0–1 years", ">1–3 years", ">3–5 years", ">5–8 years", ">8 years"]

experience_df["experience_band"] = pd.cut(
    experience_df["experience_midpoint"],
    bins=experience_bins,
    labels=experience_labels,
    include_lowest=True
)

print(f"Valid paid salary records: {len(paid_df):,}")
print(f"Valid experience records: {len(experience_df):,}")


# ============================================================
# 5. JOB TITLE ANALYSIS
# ============================================================

top_titles = (
    df["job_title_eda"]
    .dropna()
    .value_counts()
    .head(TOP_N)
    .rename_axis("job_title")
    .reset_index(name="job_count")
)

top_titles["percentage"] = (
    top_titles["job_count"] / len(df) * 100
)

top_titles.to_csv(
    TABLES_DIR / "top_job_titles.csv",
    index=False
)

save_horizontal_bar(
    top_titles,
    "job_title",
    "job_count",
    "Most Common Data Analyst Job Titles",
    "Number of unique postings",
    "01_top_job_titles.png"
)


# ============================================================

# 6. CITY ANALYSIS
# ============================================================

LOCATION_ALIASES = {
    "bangalore": "Bangalore",
    "bengaluru": "Bangalore",
    "mumbai": "Mumbai",
    "mumbai suburban": "Mumbai",
    "navi mumbai": "Navi Mumbai",
    "pune": "Pune",
    "gurgaon": "Gurgaon",
    "gurugram": "Gurgaon",
    "delhi": "Delhi",
    "new delhi": "Delhi",
    "noida": "Noida",
    "greater noida": "Greater Noida",
    "hyderabad": "Hyderabad",
    "ahmedabad": "Ahmedabad",
    "kolkata": "Kolkata",
    "chennai": "Chennai",
    "hubli": "Hubli",
    "mangaluru": "Mangaluru",
    "mysuru": "Mysuru",
    "belgaum": "Belgaum",
    "panipat": "Panipat",
    "prayagraj": "Prayagraj",
    "thane": "Thane",
    "coimbatore": "Coimbatore",
    "nagpur": "Nagpur",
    "madurai": "Madurai",
    "tiruppur": "Tiruppur",
    "salem": "Salem",
    "tiruchirapalli": "Tiruchirappalli",
    "tiruchirappalli": "Tiruchirappalli",
    "ghaziabad": "Ghaziabad",
    "vadodara": "Vadodara",
    "nashik": "Nashik",
    "aurangabad": "Aurangabad",
    "pimpri-chinchwad": "Pimpri-Chinchwad",
    "varanasi": "Varanasi",
    "kanpur": "Kanpur",
    "lucknow": "Lucknow",
    "agra": "Agra",
    "manesar": "Manesar",
    "faridabad": "Faridabad",
    "sonipat": "Sonipat",
    "yamunanagar": "Yamunanagar",
    "hisar": "Hisar",
    "panaji": "Panaji",
    "jammu": "Jammu",
    "howrah": "Howrah",
    "bangalore rural": "Bangalore Rural",
    "dwarka sector 07": "Delhi",
    "madhubani": "Madhubani",
}

def extract_cities(location):
    """Extract recognized cities from a possibly multi-city location."""
    if pd.isna(location):
        return [], []

    text = str(location).lower().strip()
    text = re.sub(r"\bhybrid\s*-\s*", "", text)
    text = re.sub(r"\([^)]*\)", "", text)

    chunks = re.split(r"[,;|]", text)

    found = set()
    unknown = []

    for chunk in chunks:
        token = re.sub(r"\s+", " ", chunk).strip(" .")

        if not token or token in {"remote", "pan india", "india"}:
            continue

        if re.fullmatch(r"delhi\s*/\s*ncr", token):
            found.add("Delhi-NCR")
            continue

        sub_tokens = re.split(r"\s*/\s*", token)

        for part in sub_tokens:
            part = re.sub(r"\s+", " ", part).strip(" .")

            if not part or part in {"remote", "pan india", "india"}:
                continue

            if part in LOCATION_ALIASES:
                found.add(LOCATION_ALIASES[part])
            else:
                unknown.append(part)

    return sorted(found), unknown


city_rows = []
unknown_location_counts = Counter()
location_scope_counts = Counter()

for row in df[["job_id", "location_eda"]].itertuples(index=False):
    job_id, location = row
    cities, unknown = extract_cities(location)

    # A posting is counted only once per city.
    for city in cities:
        city_rows.append({
            "job_id": job_id,
            "city": city
        })

    unknown_location_counts.update(unknown)

    if cities:
        location_scope_counts["Specific city/location"] += 1
    elif pd.notna(location) and "remote" in str(location).lower():
        location_scope_counts["Remote"] += 1
    elif pd.notna(location) and "pan india" in str(location).lower():
        location_scope_counts["Pan India"] += 1
    else:
        location_scope_counts["Unclassified"] += 1


city_mentions = pd.DataFrame(
    city_rows,
    columns=["job_id", "city"]
)

postings_with_city = (
    int(city_mentions["job_id"].nunique())
    if not city_mentions.empty else 0
)

if not city_mentions.empty:
    top_cities = (
        city_mentions
        .groupby("city")["job_id"]
        .nunique()
        .sort_values(ascending=False)
        .head(TOP_N)
        .rename("job_count")
        .reset_index()
    )

    top_cities["percentage_of_all_postings"] = (
        top_cities["job_count"] / len(df) * 100
    )
else:
    top_cities = pd.DataFrame(
        columns=["city", "job_count", "percentage_of_all_postings"]
    )

top_cities.to_csv(
    TABLES_DIR / "top_cities.csv",
    index=False
)

save_horizontal_bar(
    top_cities,
    "city",
    "job_count",
    "Cities Mentioned in Data Analyst Job Locations",
    "Unique postings mentioning the city",
    "02_top_cities.png"
)

location_scope = pd.DataFrame(
    location_scope_counts.items(),
    columns=["location_scope", "job_count"]
)

if not location_scope.empty:
    location_scope["percentage"] = (
        location_scope["job_count"] / len(df) * 100
    )

location_scope.to_csv(
    TABLES_DIR / "location_scope_distribution.csv",
    index=False
)

unknown_locations = pd.DataFrame(
    unknown_location_counts.most_common(),
    columns=["unclassified_location_segment", "record_count"]
)

unknown_locations.to_csv(
    TABLES_DIR / "unclassified_location_segments.csv",
    index=False
)

# ============================================================

# 7. WORK MODE ANALYSIS
# ============================================================

work_mode_data = (
    df["work_mode_eda"]
    .dropna()
    .value_counts()
    .rename_axis("work_mode")
    .reset_index(name="job_count")
)

if not work_mode_data.empty:
    work_mode_data["percentage"] = (
        work_mode_data["job_count"] / len(df) * 100
    )

work_mode_data.to_csv(
    TABLES_DIR / "work_mode_distribution.csv",
    index=False
)

save_horizontal_bar(
    work_mode_data,
    "work_mode",
    "job_count",
    "Data Analyst Postings by Work Mode",
    "Number of unique postings",
    "03_work_mode_distribution.png"
)


# ============================================================
# 8. EXPERIENCE ANALYSIS
# ============================================================

experience_distribution = (
    experience_df["experience_band"]
    .value_counts(sort=False)
    .rename_axis("experience_band")
    .reset_index(name="job_count")
)

experience_distribution.to_csv(
    TABLES_DIR / "experience_distribution.csv",
    index=False
)

save_horizontal_bar(
    experience_distribution,
    "experience_band",
    "job_count",
    "Data Analyst Postings by Experience Requirement",
    "Number of unique postings",
    "04_experience_distribution.png"
)

if not experience_df.empty:
    fig, ax = plt.subplots(figsize=(9, 5))

    ax.hist(
        experience_df["experience_midpoint"],
        bins=15,
        edgecolor="black"
    )

    ax.set_title("Distribution of Required Experience")
    ax.set_xlabel("Experience midpoint (years)")
    ax.set_ylabel("Number of unique postings")
    ax.grid(axis="y", linestyle="--", alpha=0.35)
    ax.set_axisbelow(True)

    fig.tight_layout()
    fig.savefig(
        FIGURES_DIR / "05_experience_histogram.png",
        dpi=160,
        bbox_inches="tight"
    )
    plt.close(fig)


# ============================================================

# 9. SKILL DEMAND ANALYSIS
# ============================================================

# Exact skill-name matching avoids counting generic words such as
# "data", "analytics", and "analytical" as technical tools.

SKILL_TAXONOMY = {
    "SQL": {"sql", "sql server", "mysql", "postgresql", "postgres"},
    "Python": {"python"},
    "Power BI": {"power bi"},
    "Tableau": {"tableau"},
    "Excel": {"excel", "advanced excel", "ms excel", "microsoft excel"},
    "Machine Learning": {"machine learning"},
    "Business Intelligence": {"business intelligence", "bi"},
    "Data Visualization": {"data visualization", "data visualisation"},
    "ETL": {"etl"},
    "SAS": {"sas"},
    "SAP": {"sap"},
    "Oracle": {"oracle"},
    "Data Warehousing": {"data warehousing"},
    "Data Modeling": {"data modeling"},
    "Data Quality": {"data quality"},
    "Data Mining": {"data mining"},
    "Data Validation": {"data validation"},
    "Data Management": {"data management"},
    "Data Processing": {"data processing"},
    "Forecasting": {"forecasting"},
    "Automation": {"automation"},
    "Dashboards": {"dashboards"},
}

raw_skill_counter = Counter()
technical_skill_counter = Counter()
skill_postings = 0
recognized_skill_postings = 0

for value in df["skills_required"]:
    if pd.isna(value):
        continue

    raw_value = str(value).strip()

    if raw_value.lower() in MISSING_VALUES:
        continue

    terms = {
        re.sub(r"\s+", " ", term).strip().lower()
        for term in raw_value.split(",")
        if term.strip()
    }

    terms = {
        term for term in terms
        if term not in MISSING_VALUES
    }

    if not terms:
        continue

    skill_postings += 1
    raw_skill_counter.update(terms)

    matched_any_skill = False

    for skill_name, aliases in SKILL_TAXONOMY.items():
        if terms.intersection(aliases):
            technical_skill_counter[skill_name] += 1
            matched_any_skill = True

    if matched_any_skill:
        recognized_skill_postings += 1


top_skills = pd.DataFrame(
    technical_skill_counter.most_common(),
    columns=["skill", "job_count"]
)

if not top_skills.empty:
    top_skills["percentage_of_skill_available_jobs"] = (
        top_skills["job_count"] / skill_postings * 100
    )

top_skills.to_csv(
    TABLES_DIR / "top_skills.csv",
    index=False
)

raw_skill_table = pd.DataFrame(
    raw_skill_counter.most_common(),
    columns=["raw_skill_term", "job_count"]
)

raw_skill_table.to_csv(
    TABLES_DIR / "raw_skill_terms.csv",
    index=False
)

skill_coverage = pd.DataFrame([{
    "postings_with_available_skills": skill_postings,
    "postings_with_at_least_one_recognized_technical_skill":
        recognized_skill_postings,
    "postings_without_a_recognized_taxonomy_match":
        skill_postings - recognized_skill_postings,
    "defined_skill_categories": len(SKILL_TAXONOMY),
}])

skill_coverage.to_csv(
    TABLES_DIR / "skill_taxonomy_coverage.csv",
    index=False
)

save_horizontal_bar(
    top_skills.head(20),
    "skill",
    "job_count",
    "Most Requested Technical Skills",
    "Number of unique postings mentioning the skill",
    "06_top_skills.png"
)

# ============================================================

# 10. SALARY ANALYSIS
# ============================================================

salary_status = (
    df["salary_parse_status"]
    .value_counts(dropna=False)
    .rename_axis("salary_status")
    .reset_index(name="record_count")
)

salary_status.to_csv(
    TABLES_DIR / "salary_status_distribution.csv",
    index=False
)

if not paid_df.empty:
    salary_summary = pd.DataFrame([{
        "paid_job_count": len(paid_df),
        "median_min_lpa": paid_df["salary_min_lpa_clean"].median(),
        "median_max_lpa": paid_df["salary_max_lpa_clean"].median(),
        "median_midpoint_lpa": paid_df["salary_midpoint_lpa_clean"].median(),
        "mean_midpoint_lpa": paid_df["salary_midpoint_lpa_clean"].mean(),
        "minimum_advertised_lpa": paid_df["salary_min_lpa_clean"].min(),
        "maximum_advertised_lpa": paid_df["salary_max_lpa_clean"].max(),
    }])
else:
    salary_summary = pd.DataFrame()

salary_summary.to_csv(
    TABLES_DIR / "salary_summary.csv",
    index=False
)

if not paid_df.empty:
    fig, ax = plt.subplots(figsize=(9, 5))

    ax.hist(
        paid_df["salary_midpoint_lpa_clean"].dropna(),
        bins=12,
        edgecolor="black"
    )

    ax.set_title("Distribution of Advertised Salary Midpoints")
    ax.set_xlabel("Salary midpoint (LPA)")
    ax.set_ylabel("Number of unique postings")
    ax.grid(axis="y", linestyle="--", alpha=0.35)
    ax.set_axisbelow(True)

    fig.tight_layout()
    fig.savefig(
        FIGURES_DIR / "07_salary_distribution.png",
        dpi=160,
        bbox_inches="tight"
    )
    plt.close(fig)


# ============================================================
# 11. SALARY BY WORK MODE
# ============================================================

salary_work = paid_df.dropna(
    subset=["work_mode_eda", "salary_midpoint_lpa_clean"]
)

salary_by_work_mode = (
    salary_work
    .groupby("work_mode_eda", observed=True)
    ["salary_midpoint_lpa_clean"]
    .agg(
        paid_job_count="count",
        median_salary_midpoint_lpa="median",
        mean_salary_midpoint_lpa="mean"
    )
    .reset_index()
    .rename(columns={"work_mode_eda": "work_mode"})
)

salary_by_work_mode.to_csv(
    TABLES_DIR / "salary_by_work_mode.csv",
    index=False
)

save_horizontal_bar(
    salary_by_work_mode,
    "work_mode",
    "median_salary_midpoint_lpa",
    "Median Advertised Salary by Work Mode",
    "Median salary midpoint (LPA)",
    "08_salary_by_work_mode.png"
)


# ============================================================
# 12. ANALYSIS SUMMARY
# ============================================================

scrape_dates = []

if "scraped_at" in df.columns:
    scrape_dates = sorted(
        df["scraped_at"].dropna().astype(str).unique().tolist()
    )

source_names = []

if "data_source" in df.columns:
    source_names = sorted(
        df["data_source"].dropna().astype(str).unique().tolist()
    )

unpaid_count = int(
    (df["salary_parse_status"] == "UNPAID").sum()
)

undisclosed_count = int(
    (df["salary_parse_status"] == "UNDISCLOSED").sum()
)

summary = [
    ("Analysis scope", "Job titles containing the phrase Data Analyst"),
    ("Unique job postings analysed", len(df)),
    ("Source records represented", int(df["duplicate_record_count"].sum())
     if "duplicate_record_count" in df.columns else "Not available"),
    ("Source scrape date(s)", "; ".join(scrape_dates) or "Not available"),
    ("Data source(s)", "; ".join(source_names) or "Not available"),
    ("Records with paid salary information", len(paid_df)),
    ("Records marked unpaid", unpaid_count),
    ("Records with undisclosed salary", undisclosed_count),
    ("Records with valid experience information", len(experience_df)),
    ("Records with available skills",
     skill_postings),
    ("Records with at least one recognized city", postings_with_city),
    ("Records with a work mode value", int(df["work_mode_eda"].notna().sum())),
]

if not salary_summary.empty:
    summary.extend([
        ("Median advertised salary midpoint (LPA)",
         round(float(salary_summary.loc[0, "median_midpoint_lpa"]), 2)),
        ("Mean advertised salary midpoint (LPA)",
         round(float(salary_summary.loc[0, "mean_midpoint_lpa"]), 2)),
    ])

summary_df = pd.DataFrame(summary, columns=["metric", "value"])

summary_df.to_csv(
    TABLES_DIR / "analysis_summary.csv",
    index=False
)


# ============================================================
# 13. FINAL OUTPUT
# ============================================================

print("\n========== EDA SUMMARY ==========")

for metric, value in summary:
    print(f"{metric}: {value}")

print("\n========== OUTPUT FILES ==========")
print(f"Tables:  {TABLES_DIR}")
print(f"Charts:  {FIGURES_DIR}")

print("\n========== EDA COMPLETE ==========")
