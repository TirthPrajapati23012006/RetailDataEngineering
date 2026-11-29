import pandas as pd
import json
import os
import glob
import logging

# Project directory
BASE_DIR = os.path.dirname(
    os.path.dirname(os.path.abspath(__file__))
)

RAW_DIR = os.path.join(BASE_DIR, "data", "raw")
PROCESSED_DIR = os.path.join(
    BASE_DIR, "data", "processed"
)

os.makedirs(PROCESSED_DIR, exist_ok=True)

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)


def convert_json_to_csv():

    # Find JSON files
    json_files = glob.glob(
        os.path.join(RAW_DIR, "products_*.json")
    )

    if not json_files:
        raise FileNotFoundError(
            "No product JSON files found in data/raw"
        )

    # Select the latest JSON file
    latest_file = max(
        json_files,
        key=os.path.getmtime
    )

    logging.info(f"Reading file: {latest_file}")

    # Read JSON data
    with open(latest_file, "r", encoding="utf-8") as file:
        data = json.load(file)

    products = data["products"]

    # Convert list of dictionaries to DataFrame
    df = pd.DataFrame(products)

    logging.info(f"Loaded {len(df)} records")

    # Select required columns
    df = df[
        [
            "id",
            "title",
            "category",
            "price",
            "stock",
            "brand"
        ]
    ]

    # Save CSV
    csv_path = os.path.join(
        PROCESSED_DIR,
        "products.csv"
    )

    df.to_csv(csv_path, index=False)

    logging.info(f"CSV created: {csv_path}")

    print(df.head())


if __name__ == "__main__":
    convert_json_to_csv()
