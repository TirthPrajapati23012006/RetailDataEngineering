
import pandas as pd
try:
    from .logger import get_logger
except ImportError:
    from logger import get_logger

logger = get_logger(__name__)


def validate_products(df):

    required_columns = [
        "id",
        "title",
        "category",
        "price",
        "stock"
    ]

    # Check required columns
    missing_columns = [
        col for col in required_columns
        if col not in df.columns
    ]

    if missing_columns:
        raise ValueError(
            f"Missing columns: {missing_columns}"
        )

    # Check empty DataFrame
    if df.empty:
        raise ValueError("Product dataset is empty")

    # Check duplicate IDs
    if df["id"].duplicated().any():
        raise ValueError("Duplicate product IDs found")

    # Check missing required values
    if df[required_columns].isnull().any().any():
        raise ValueError("Missing required values found")

    # Check invalid prices
    if (df["price"] < 0).any():
        raise ValueError("Negative product prices found")

    # Check invalid stock
    if (df["stock"] < 0).any():
        raise ValueError("Negative stock values found")

    logger.info(
        "Data quality validation passed. Records: %s",
        len(df)
    )

    return True
