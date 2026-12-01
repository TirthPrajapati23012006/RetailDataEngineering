
from datetime import datetime
import pandas as pd
import os
import logging

try:
    from .validate import validate_products
except ImportError:
    from validate import validate_products


# Project directories
BASE_DIR = os.path.dirname(
    os.path.dirname(os.path.abspath(__file__))
)

PROCESSED_DIR = os.path.join(BASE_DIR, "data", "processed")
REJECTED_DIR = os.path.join(BASE_DIR, "data", "rejected")

os.makedirs(PROCESSED_DIR, exist_ok=True)
os.makedirs(REJECTED_DIR, exist_ok=True)

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)


def transform_products(df=None, save_outputs=True):

    input_path = os.path.join(PROCESSED_DIR, "products.csv")

    # Read CSV or use the supplied DataFrame
    if df is None:
        df = pd.read_csv(input_path)
    else:
        df = df.copy()

    # Data quality counters
    input_records = len(df)
    missing_values = int(df.isna().sum().sum())
    exact_duplicates = int(df.duplicated().sum())

    logging.info(f"Input records: {input_records}")
    logging.info(f"Exact duplicate rows: {exact_duplicates}")

    # 1. Remove exact duplicate rows
    df = df.drop_duplicates()

    # 2. Remove duplicate product IDs, keeping the latest
    duplicate_ids = int(
        df.duplicated(subset=["id"], keep="last").sum()
    )

    df = df.drop_duplicates(
        subset=["id"],
        keep="last"
    )

    logging.info(f"Duplicate product IDs removed: {duplicate_ids}")

    # 3. Clean text columns
    df["title"] = df["title"].astype("string").str.strip()
    df["category"] = df["category"].astype("string").str.strip()

    # 4. Convert numeric columns
    df["price"] = pd.to_numeric(df["price"], errors="coerce")
    df["stock"] = pd.to_numeric(df["stock"], errors="coerce")

    # 5. Replace empty strings with missing values
    df = df.replace(r"^\s*$", pd.NA, regex=True)

    # 6. Identify invalid records
    invalid_mask = (
        df["id"].isna()
        | df["title"].isna()
        | df["category"].isna()
        | df["price"].isna()
        | df["stock"].isna()
        | (df["price"] < 0)
        | (df["stock"] < 0)
    )

    rejected_df = df[invalid_mask].copy()
    clean_df = df[~invalid_mask].copy()

    clean_records = len(clean_df)
    rejected_records = len(rejected_df)

    logging.info(f"Clean records: {clean_records}")
    logging.info(f"Rejected records: {rejected_records}")

    # 7. Fill missing optional brands
    clean_df["brand"] = (
        clean_df["brand"]
        .fillna("Unknown")
        .astype("string")
        .str.strip()
    )

    clean_df["brand"] = clean_df["brand"].replace(
        "", "Unknown"
    )

    # 8. Set correct data types
    clean_df["id"] = clean_df["id"].astype("int64")
    clean_df["price"] = clean_df["price"].round(2)
    clean_df["stock"] = clean_df["stock"].astype("int64")

    # 9. Validate clean records
    validate_products(clean_df)

    # 10. Generate quality report
    quality_report = pd.DataFrame([{
        "input_records": input_records,
        "exact_duplicates": exact_duplicates,
        "duplicate_ids_removed": duplicate_ids,
        "clean_records": clean_records,
        "rejected_records": rejected_records,
        "missing_values": missing_values,
        "processing_timestamp": datetime.now().isoformat(
            timespec="seconds"
        )
    }])

    # 11. Save outputs only when requested
    if save_outputs:

        clean_path = os.path.join(
            PROCESSED_DIR,
            "products_cleaned.csv"
        )

        rejected_path = os.path.join(
            REJECTED_DIR,
            "products_rejected.csv"
        )

        report_path = os.path.join(
            PROCESSED_DIR,
            "data_quality_report.csv"
        )

        clean_df.to_csv(clean_path, index=False)
        rejected_df.to_csv(rejected_path, index=False)
        quality_report.to_csv(report_path, index=False)

        logging.info(f"Data quality report saved: {report_path}")

        print("\nCleaned data:")
        print(clean_df.head())

        print("\nRejected records:")
        print(rejected_df)

    return clean_df, rejected_df, quality_report


if __name__ == "__main__":
    transform_products()
