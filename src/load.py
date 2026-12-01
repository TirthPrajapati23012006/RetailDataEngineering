
from sqlalchemy import text
import os
import logging
import pandas as pd

try:
    from .database import engine
except ImportError:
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


def load_products(df=None, db_engine=None):

    # Use the supplied engine or the project's database engine
    if db_engine is None:
        db_engine = engine

    # Read CSV when no DataFrame is supplied
    if df is None:
        csv_path = os.path.join(
            PROCESSED_DIR,
            "products_cleaned.csv"
        )
        df = pd.read_csv(csv_path)
    else:
        df = df.copy()

    # Return when there is no data
    if df.empty:
        logging.info("No records to load")
        return 0

    # Rename columns to match PostgreSQL
    df = df.rename(
        columns={
            "id": "product_id",
            "title": "product_name"
        }
    )

    # Select required columns
    df = df[
        [
            "product_id",
            "product_name",
            "category",
            "price",
            "stock",
            "brand"
        ]
    ]

    # Convert missing values to None
    df = df.astype(object).where(pd.notna(df), None)

    records = df.to_dict(orient="records")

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
    with db_engine.begin() as connection:
        connection.execute(sql, records)

    logging.info(f"Loaded {len(records)} products")
    print(f"Successfully loaded {len(records)} products")

    return len(records)


if __name__ == "__main__":
    load_products()
