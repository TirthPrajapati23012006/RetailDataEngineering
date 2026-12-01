
import pandas as pd
from unittest.mock import MagicMock

from src.load import load_products


def sample_products():
    return pd.DataFrame({
        "id": [1, 2],
        "title": ["Product A", "Product B"],
        "category": ["Electronics", "Beauty"],
        "price": [100.0, 200.0],
        "stock": [10, 20],
        "brand": ["Brand A", "Brand B"]
    })


def create_mock_engine():
    mock_engine = MagicMock()
    mock_connection = mock_engine.begin.return_value.__enter__.return_value
    return mock_engine, mock_connection


def test_load_products_inserts_records():
    df = sample_products()
    mock_engine, mock_connection = create_mock_engine()

    result = load_products(df, mock_engine)

    assert result == 2
    mock_connection.execute.assert_called_once()


def test_load_products_renames_columns():
    df = sample_products()
    mock_engine, mock_connection = create_mock_engine()

    load_products(df, mock_engine)

    sql, records = mock_connection.execute.call_args.args

    assert "product_id" in str(sql)
    assert records[0]["product_id"] == 1
    assert records[0]["product_name"] == "Product A"


def test_load_products_uses_upsert():
    df = sample_products()
    mock_engine, mock_connection = create_mock_engine()

    load_products(df, mock_engine)

    sql, _ = mock_connection.execute.call_args.args

    assert "ON CONFLICT (product_id)" in str(sql)
    assert "DO UPDATE SET" in str(sql)


def test_load_products_handles_empty_dataframe():
    df = pd.DataFrame(columns=[
        "id", "title", "category", "price", "stock", "brand"
    ])

    mock_engine, mock_connection = create_mock_engine()

    result = load_products(df, mock_engine)

    assert result == 0
    mock_connection.execute.assert_not_called()


def test_load_products_converts_missing_values():
    df = sample_products()
    df.loc[0, "brand"] = None

    mock_engine, mock_connection = create_mock_engine()

    load_products(df, mock_engine)

    _, records = mock_connection.execute.call_args.args

    assert records[0]["brand"] is None
