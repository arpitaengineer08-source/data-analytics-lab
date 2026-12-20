import pandas as pd
import pytest

from src.data_pipeline import clean_transactions, build_customer_360


@pytest.fixture
def sample_transactions():
    return pd.DataFrame([
        {"InvoiceNo": "1001", "StockCode": "A", "Description": "Item A", "Quantity": 2,
         "InvoiceDate": "2011-01-01", "UnitPrice": 10.0, "CustomerID": 1, "Country": "UK"},
        {"InvoiceNo": "1001", "StockCode": "B", "Description": "Item B", "Quantity": 1,
         "InvoiceDate": "2011-01-01", "UnitPrice": 5.0, "CustomerID": 1, "Country": "UK"},
        {"InvoiceNo": "1002", "StockCode": "A", "Description": "Item A", "Quantity": 1,
         "InvoiceDate": "2011-02-01", "UnitPrice": 10.0, "CustomerID": 1, "Country": "UK"},
        {"InvoiceNo": "1003", "StockCode": "C", "Description": "Item C", "Quantity": 3,
         "InvoiceDate": "2011-02-10", "UnitPrice": 4.0, "CustomerID": 2, "Country": "France"},
        {"InvoiceNo": "C1004", "StockCode": "A", "Description": "Cancelled", "Quantity": 1,
         "InvoiceDate": "2011-02-11", "UnitPrice": 10.0, "CustomerID": 1, "Country": "UK"},
        {"InvoiceNo": "1005", "StockCode": "D", "Description": "Invalid", "Quantity": -1,
         "InvoiceDate": "2011-02-12", "UnitPrice": 8.0, "CustomerID": 2, "Country": "France"},
    ])


def test_cleaning_excludes_cancelled_and_nonpositive(sample_transactions):
    clean = clean_transactions(sample_transactions)
    assert len(clean) == 4
    assert clean["InvoiceNo"].str.startswith("C").sum() == 0
    assert (clean["Quantity"] > 0).all()


def test_customer_360_has_one_row_per_customer(sample_transactions):
    customers = build_customer_360(clean_transactions(sample_transactions))
    assert customers["CustomerID"].is_unique
    assert set(customers["CustomerID"]) == {1, 2}
    assert customers.loc[customers.CustomerID == 1, "orders"].iloc[0] == 2
    assert customers.loc[customers.CustomerID == 1, "revenue"].iloc[0] == 35.0
    assert customers["estimated_12m_clv"].ge(0).all()


def test_empty_transactions_rejected():
    with pytest.raises(ValueError):
        build_customer_360(pd.DataFrame())
