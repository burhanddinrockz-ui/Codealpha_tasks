
from pathlib import Path
import re

import pandas as pd


# ==================================================
# 1. PROJECT PATHS AND SETTINGS
# ==================================================

BASE_DIR = Path(__file__).resolve().parent

RAW_FILE = BASE_DIR / "data" / "raw" / "indian_tech_jobs_2026.csv"

PROCESSED_DIR = BASE_DIR / "data" / "processed"
TABLES_DIR = BASE_DIR / "outputs" / "tables"

TITLE_PATTERN = r"\bdata\s+analyst\b"

MISSING_VALUES = {
    "",
    "n/a",
    "na",
    "not available",
    "none",
    "null"
}


# ==================================================
# 2. HELPER FUNCTIONS
# ==================================================

def get_unique_values(series):
    """Return unique, non-missing values in original order."""

    result = []

    for value in series:
        value = str(value).strip()

        if value.lower() not in MISSING_VALUES:
            if value not in result:
                result.append(value)

    return result


def count_skills(value):
    """Count available comma-separated skills."""

    value = str(value).strip()

    if value.lower() in MISSING_VALUES:
        return pd.NA

    skills = [
        skill.strip()
        for skill in value.split(",")
        if skill.strip()
    ]

    return len(skills)


def parse_salary(raw):
    """Convert advertised salary values into annual LPA."""

    text = str(raw).strip().lower()

    if text == "unpaid":
        return "UNPAID", pd.NA, pd.NA

    if text in MISSING_VALUES or "not disclosed" in text:
        return "UNDISCLOSED", pd.NA, pd.NA

    numbers = re.findall(
        r"\d[\d,]*(?:\.\d+)?",
        text
    )

    if not numbers or len(numbers) > 2:
        return "UNPARSEABLE", pd.NA, pd.NA

    values = [
        float(number.replace(",", ""))
        for number in numbers
    ]

    if "month" in text:
        values = [
            value * 12 / 100000
            for value in values
        ]
        status = "PAID_MONTHLY_ANNUALIZED"

    elif "lac" in text or "lakh" in text:
        values = [
            value / 100000
            if "," in original or value >= 1000
            else value
            for original, value in zip(numbers, values)
        ]
        status = "PAID_ANNUAL_LPA"

    elif "pa" in text or "per annum" in text:
        values = [
            value / 100000
            for value in values
        ]
        status = "PAID_ANNUAL_RUPEES"

    else:
        return "UNPARSEABLE", pd.NA, pd.NA

    if len(values) == 1:
        minimum = maximum = values[0]
    else:
        minimum, maximum = values

    if minimum < 0 or maximum < minimum:
        return "INVALID_RANGE", pd.NA, pd.NA

    return status, minimum, maximum


def consolidate_posting(group):
    """
    Consolidate records with the same valid job URL.

    Preserve differences in source locations and posting dates.
    """

    record = group.iloc[0].to_dict()

    record["source_job_ids"] = " | ".join(
        get_unique_values(group["job_id"])
    )

    record["location_source_variants"] = " | ".join(
        get_unique_values(group["location"])
    )

    record["scraped_city_first_observation"] = record.pop(
        "scraped_city"
    )

    record["scraped_cities_observed"] = " | ".join(
        get_unique_values(group["scraped_city"])
    )

    record["duplicate_record_count"] = len(group)

    record["duplicate_url_group"] = len(group) > 1

    posting_dates = get_unique_values(
        group["posted_date_raw"]
    )

    record["posted_date_source_values"] = " | ".join(
        posting_dates
    )

    record["posted_date_conflict"] = len(posting_dates) > 1

    # Do not guess when duplicate records disagree.
    if record["posted_date_conflict"]:
        record["posted_date_raw"] = pd.NA

    return record


# ==================================================
# 3. LOAD ORIGINAL DATA
# ==================================================

def main():

    if not RAW_FILE.exists():
        raise FileNotFoundError(
            f"Dataset not found: {RAW_FILE}"
        )

    PROCESSED_DIR.mkdir(parents=True, exist_ok=True)
    TABLES_DIR.mkdir(parents=True, exist_ok=True)

    df = pd.read_csv(
        RAW_FILE,
        encoding="utf-8-sig",
        keep_default_na=False
    )

    print("\n========== ORIGINAL DATASET ==========")
    print("Rows:", len(df))
    print("Columns:", len(df.columns))

    # ==================================================
    # 4. SELECT DATA ANALYST-TITLE LISTINGS
    # ==================================================

    title_mask = df["job_title"].astype("string").str.contains(
        TITLE_PATTERN,
        case=False,
        regex=True,
        na=False
    )

    analyst_df = df.loc[title_mask].copy()

    print("\n========== TITLE FILTER ==========")
    print("Matching records:", len(analyst_df))

    # ==================================================
    # 5. IDENTIFY VALID AND MISSING URLS
    # ==================================================

    analyst_df["job_url"] = (
        analyst_df["job_url"].astype("string").str.strip()
    )

    missing_url_mask = analyst_df["job_url"].str.lower().isin(
        MISSING_VALUES
    )

    valid_url_df = analyst_df.loc[
        ~missing_url_mask
    ].copy()

    missing_url_df = analyst_df.loc[
        missing_url_mask
    ].copy()

    print("\n========== URL CHECK ==========")
    print("Records with valid URLs:", len(valid_url_df))
    print("Records with missing URLs:", len(missing_url_df))

    # ==================================================
    # 6. CONSOLIDATE REPEATED POSTINGS
    # ==================================================

    cleaned_records = []
    duplicate_audit = []

    for url, group in valid_url_df.groupby(
        "job_url",
        sort=False
    ):

        cleaned_records.append(
            consolidate_posting(group)
        )

        if len(group) > 1:

            duplicate_audit.append({
                "job_url": url,
                "records_in_group": len(group),

                "source_job_ids": " | ".join(
                    get_unique_values(group["job_id"])
                ),

                "job_title": group.iloc[0]["job_title"],
                "company_name": group.iloc[0]["company_name"],

                "location_variants": " | ".join(
                    get_unique_values(group["location"])
                ),

                "scraped_cities": " | ".join(
                    get_unique_values(group["scraped_city"])
                ),

                "posted_date_values": " | ".join(
                    get_unique_values(group["posted_date_raw"])
                )
            })

    # Retain records without valid URLs separately.
    for _, row in missing_url_df.iterrows():

        cleaned_records.append(
            consolidate_posting(pd.DataFrame([row]))
        )

    clean_df = pd.DataFrame(cleaned_records)

    duplicate_audit_df = pd.DataFrame(duplicate_audit)

    # ==================================================
    # 7. VALIDATE EXPERIENCE
    # ==================================================

    experience_min = pd.to_numeric(
        clean_df["experience_min_yrs"],
        errors="coerce"
    )

    experience_max = pd.to_numeric(
        clean_df["experience_max_yrs"],
        errors="coerce"
    )

    experience_valid = (
        experience_min.notna()
        & experience_max.notna()
        & (experience_min >= 0)
        & (experience_max >= 0)
        & (experience_min <= experience_max)
    )

    clean_df["experience_valid"] = experience_valid

    clean_df["experience_min_yrs_clean"] = (
        experience_min.where(experience_valid)
    )

    clean_df["experience_max_yrs_clean"] = (
        experience_max.where(experience_valid)
    )

    # ==================================================
    # ==================================================
    # 8. VALIDATE SALARY
    # ==================================================

    salary_disclosed = (
        clean_df["salary_disclosed"]
        .astype("string")
        .str.strip()
        .str.lower()
        .isin(["true", "1", "yes"])
    )

    salary_parsed = clean_df["salary_raw"].apply(parse_salary)

    clean_df["salary_parse_status"] = salary_parsed.apply(
        lambda result: result[0]
    )

    clean_df["salary_min_lpa_clean"] = pd.to_numeric(
        salary_parsed.apply(lambda result: result[1]),
        errors="coerce"
    )

    clean_df["salary_max_lpa_clean"] = pd.to_numeric(
        salary_parsed.apply(lambda result: result[2]),
        errors="coerce"
    )

    paid_statuses = [
        "PAID_ANNUAL_LPA",
        "PAID_ANNUAL_RUPEES",
        "PAID_MONTHLY_ANNUALIZED"
    ]

    clean_df["salary_valid"] = (
        clean_df["salary_parse_status"].isin(paid_statuses)
        & clean_df["salary_min_lpa_clean"].notna()
        & clean_df["salary_max_lpa_clean"].notna()
        & (clean_df["salary_min_lpa_clean"] >= 0)
        & (
            clean_df["salary_max_lpa_clean"]
            >= clean_df["salary_min_lpa_clean"]
        )
    )

    clean_df["salary_disclosed_clean"] = salary_disclosed

    clean_df["salary_midpoint_lpa_clean"] = (
        (
            clean_df["salary_min_lpa_clean"]
            + clean_df["salary_max_lpa_clean"]
        ) / 2
    ).where(clean_df["salary_valid"])

    clean_df["salary_zero_lower_bound"] = (
        clean_df["salary_valid"]
        & (clean_df["salary_min_lpa_clean"] == 0)
    )

    # ==================================================
    # 9. VALIDATE SKILLS
    # ==================================================

    skills_raw = (
        clean_df["skills_required"]
        .astype("string")
        .str.strip()
    )

    skills_available = ~skills_raw.str.lower().isin(
        MISSING_VALUES
    )

    clean_df["skills_available"] = skills_available

    clean_df["skills_required_clean"] = (
        skills_raw.where(skills_available)
    )

    clean_df["skills_count_recalculated"] = (
        clean_df["skills_required"].apply(count_skills)
    )

    # ==================================================
    # 10. CHECK ORIGINAL ROLE CLASSIFICATION
    # ==================================================

    clean_df["source_category_matches_title_rule"] = (
        clean_df["role_category"]
        .astype("string")
        .str.strip()
        .str.lower()
        .eq("data analyst")
    )

    # ==================================================
    # 11. SAVE CLEANED DATASET
    # ==================================================

    cleaned_file = (
        PROCESSED_DIR / "data_analyst_jobs_cleaned.csv"
    )

    clean_df.to_csv(cleaned_file, index=False)

    # ==================================================
    # 12. SAVE DUPLICATE AUDIT
    # ==================================================

    duplicate_file = (
        TABLES_DIR / "duplicate_url_audit.csv"
    )

    duplicate_audit_df.to_csv(
        duplicate_file,
        index=False
    )

    # ==================================================
    # 13. CREATE CLEANING SUMMARY
    # ==================================================

    unique_valid_urls = valid_url_df["job_url"].nunique()

    duplicate_groups = len(duplicate_audit_df)

    excess_records = (
        len(valid_url_df) - unique_valid_urls
    )

    expected_records = (
        unique_valid_urls + len(missing_url_df)
    )

    if len(clean_df) != expected_records:
        raise ValueError(
            "Cleaned record count does not match "
            "the expected unique URL count."
        )

    summary = {
        "Original records": len(df),
        "Data Analyst-title matches": len(analyst_df),
        "Missing URL records": len(missing_url_df),
        "Unique valid URLs": unique_valid_urls,
        "Repeated URL groups": duplicate_groups,
        "Excess repeated records": excess_records,
        "Final cleaned records": len(clean_df),
        "Posting date conflicts": int(
            clean_df["posted_date_conflict"].sum()
        ),
        "Valid experience records": int(
            clean_df["experience_valid"].sum()
        ),
        "Invalid experience records": int(
            (~clean_df["experience_valid"]).sum()
        ),
        "Salary disclosure flags": int(
            clean_df["salary_disclosed_clean"].sum()
        ),
        "Valid salary records": int(
            clean_df["salary_valid"].sum()
        ),
        "Available skill records": int(
            clean_df["skills_available"].sum()
        ),
        "Source category matches": int(
            clean_df[
                "source_category_matches_title_rule"
            ].sum()
        )
    }

    summary_df = pd.DataFrame(
        list(summary.items()),
        columns=["Metric", "Value"]
    )

    summary_file = (
        TABLES_DIR / "cleaning_summary.csv"
    )

    summary_df.to_csv(summary_file, index=False)

    # ==================================================
    # 14. DISPLAY RESULTS
    # ==================================================

    print("\n========== CLEANING SUMMARY ==========")

    for metric, value in summary.items():
        print(f"{metric}: {value}")

    print("\n========== FILES CREATED ==========")
    print(cleaned_file)
    print(duplicate_file)
    print(summary_file)

    print("\n========== CLEANING COMPLETE ==========")


if __name__ == "__main__":
    main()
