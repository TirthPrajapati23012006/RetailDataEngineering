
import pandas as pd

from src.transform import transform_products


def sample_products():
    return pd.DataFrame({
        "id": [1, 2, 3, 4],
        "title": [
            " Product A ",
            "Product B",
            "Product C",
            "Product D"
        ],
        "category": [
            " Electronics ",
            "Electronics",
            "Beauty",
            "Beauty"
        ],
        "price": [100, 200, -10, 400],
        "stock": [10, 20, 30, 40],
        "brand": ["Brand A", None, "Brand C", "Brand D"]
    })


def test_transform_removes_invalid_records():
    df = sample_products()

    clean_df, rejected_df, report = transform_products(
        df,
        save_outputs=False
    )

    assert len(clean_df) == 3
    assert len(rejected_df) == 1
    assert rejected_df.iloc[0]["id"] == 3


def test_transform_cleans_text_columns():
    df = sample_products()

    clean_df, _, _ = transform_products(
        df,
        save_outputs=False
    )

    product = clean_df[clean_df["id"] == 1].iloc[0]

    assert product["title"] == "Product A"
    assert product["category"] == "Electronics"


def test_transform_fills_missing_brand():
    df = sample_products()

    clean_df, _, _ = transform_products(
        df,
        save_outputs=False
    )

    product = clean_df[clean_df["id"] == 2].iloc[0]

    assert product["brand"] == "Unknown"


def test_transform_removes_exact_duplicates():
    df = pd.concat(
        [sample_products(), sample_products().iloc[[0]]],
        ignore_index=True
    )

    clean_df, _, report = transform_products(
        df,
        save_outputs=False
    )

    assert report.iloc[0]["exact_duplicates"] == 1
    assert len(clean_df) == 3


def test_transform_removes_duplicate_product_ids():
    df = pd.DataFrame({
        "id": [1, 1],
        "title": ["Old Product", "Updated Product"],
        "category": ["Electronics", "Electronics"],
        "price": [100, 150],
        "stock": [10, 15],
        "brand": ["Brand A", "Brand A"]
    })

    clean_df, _, report = transform_products(
        df,
        save_outputs=False
    )

    assert len(clean_df) == 1
    assert clean_df.iloc[0]["title"] == "Updated Product"
    assert report.iloc[0]["duplicate_ids_removed"] == 1


def test_transform_generates_quality_report():
    df = sample_products()

    _, _, report = transform_products(
        df,
        save_outputs=False
    )

    assert report.iloc[0]["input_records"] == 4
    assert report.iloc[0]["clean_records"] == 3
    assert report.iloc[0]["rejected_records"] == 1
    assert "processing_timestamp" in report.columns
