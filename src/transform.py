
import pandas as pd
import os
import logging
from validate import validate_products

# Project directory
BASE_DIR = os.path.dirname(
    os.path.dirname(os.path.abspath(__file__))
)

PROCESSED_DIR = os.path.join(
    BASE_DIR, "data", "processed"
)

REJECTED_DIR = os.path.join(
    BASE_DIR, "data", "rejected"
)

os.makedirs(PROCESSED_DIR, exist_ok=True)
os.makedirs(REJECTED_DIR, exist_ok=True)

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)


def transform_products():

    input_path = os.path.join(
        PROCESSED_DIR, "products.csv"
    )

    # Read raw CSV
    df = pd.read_csv(input_path)

    logging.info(f"Input records: {len(df)}")

    # 1. Remove exact duplicate rows
    df = df.drop_duplicates()

    # 2. Remove duplicate product IDs
    df = df.drop_duplicates(
        subset=["id"],
        keep="last"
    )

    # 3. Clean text columns
    df["title"] = df["title"].astype("string").str.strip()
    df["category"] = df["category"].astype("string").str.strip()

    # 4. Convert numeric columns
    df["price"] = pd.to_numeric(
        df["price"], errors="coerce"
    )

    df["stock"] = pd.to_numeric(
        df["stock"], errors="coerce"
    )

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

    # 7. Fill optional missing brand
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

    # 9. Save clean records
    clean_path = os.path.join(
        PROCESSED_DIR, "products_cleaned.csv"
    )
    validate_products(clean_df)
    clean_df.to_csv(clean_path, index=False)

    # 10. Save rejected records
    rejected_path = os.path.join(
        REJECTED_DIR, "products_rejected.csv"
    )

    rejected_df.to_csv(rejected_path, index=False)

    logging.info(f"Clean records: {len(clean_df)}")
    logging.info(f"Rejected records: {len(rejected_df)}")

    print("\nCleaned data:")
    print(clean_df.head())

    print("\nRejected records:")
    print(rejected_df)


if __name__ == "__main__":
    transform_products()
