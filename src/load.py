
import os
import logging

import pandas as pd

from sqlalchemy import text
from database import engine


BASE_DIR = os.path.dirname(
    os.path.dirname(os.path.abspath(__file__))
)

PROCESSED_DIR = os.path.join(
    BASE_DIR, "data", "processed"
)

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)


def load_products():

    csv_path = os.path.join(
        PROCESSED_DIR, "products_cleaned.csv"
    )

    # Read cleaned CSV
    df = pd.read_csv(csv_path)

    # Rename columns to match PostgreSQL table
    df = df.rename(
        columns={
            "id": "product_id",
            "title": "product_name"
        }
    )

    # Convert NaN values to None
    df = df.where(pd.notna(df), None)

    records = df[
        [
            "product_id",
            "product_name",
            "category",
            "price",
            "stock",
            "brand"
        ]
    ].to_dict(orient="records")

    if not records:
        logging.info("No records to load")
        return

    # Insert or update records
    sql = text("""
        INSERT INTO products
        (
            product_id,
            product_name,
            category,
            price,
            stock,
            brand
        )
        VALUES
        (
            :product_id,
            :product_name,
            :category,
            :price,
            :stock,
            :brand
        )
        ON CONFLICT (product_id)
        DO UPDATE SET
            product_name = EXCLUDED.product_name,
            category = EXCLUDED.category,
            price = EXCLUDED.price,
            stock = EXCLUDED.stock,
            brand = EXCLUDED.brand,
            updated_at = CURRENT_TIMESTAMP
    """)

    # Execute inside a transaction
    with engine.begin() as connection:
        connection.execute(sql, records)

    logging.info(f"Loaded {len(records)} products")

    print(f"Successfully loaded {len(records)} products")


if __name__ == "__main__":
    load_products()
