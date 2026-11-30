
import pandas as pd
import pytest
from src.validate import validate_products


def test_valid_products():
    df = pd.DataFrame({
        "id": [1, 2],
        "title": ["Laptop", "Mobile"],
        "category": ["Electronics", "Electronics"],
        "price": [50000, 20000],
        "stock": [10, 20],
        "brand": ["Dell", "Samsung"]
    })

    assert validate_products(df) is True


def test_duplicate_product_ids():
    df = pd.DataFrame({
        "id": [1, 1],
        "title": ["Laptop", "Mobile"],
        "category": ["Electronics", "Electronics"],
        "price": [50000, 20000],
        "stock": [10, 20],
        "brand": ["Dell", "Samsung"]
    })

    with pytest.raises(ValueError, match="Duplicate product IDs found"):
        validate_products(df)

def test_missing_columns():
    df = pd.DataFrame({
        "id": [1, 2],
        "title": ["Laptop", "Mobile"]
    })

    with pytest.raises(ValueError, match="Missing columns"):
        validate_products(df)


def test_empty_dataframe():
    df = pd.DataFrame(columns=[
        "id", "title", "category", "price", "stock"
    ])

    with pytest.raises(ValueError, match="Product dataset is empty"):
        validate_products(df)
        
def test_null_values():
    df = pd.DataFrame({
        "id": [1, 2],
        "title": ["Laptop", None],
        "category": ["Electronics", "Electronics"],
        "price": [50000, 20000],
        "stock": [10, 20],
        "brand": ["Dell", "Samsung"]
    })

    with pytest.raises(ValueError, match="Missing required values found"):
        validate_products(df)
        
def test_negative_prices():
    df = pd.DataFrame({
        "id": [1, 2],
        "title": ["Laptop", "Mobile"],
        "category": ["Electronics", "Electronics"],
        "price": [-50000, 20000],
        "stock": [10, 20],
        "brand": ["Dell", "Samsung"]
    })

    with pytest.raises(ValueError, match="Negative product prices found"):
        validate_products(df)