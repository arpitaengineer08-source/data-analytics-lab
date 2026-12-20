import pandas as pd
import pytest

from src.churn_validation import build_snapshot


def test_build_snapshot_labels_future_inactivity():
    rows = []
    history = {
        11: ["2024-01-05", "2024-02-05", "2024-06-05"],
        22: ["2024-01-08", "2024-02-08"],
    }
    for customer, dates in history.items():
        for index, date in enumerate(dates):
            rows.append({
                "CustomerID": customer,
                "InvoiceNo": f"{customer}-{index}",
                "InvoiceDate": date,
                "Quantity": 1,
                "Revenue": 25.0,
                "StockCode": "SKU-1",
            })
    frame = pd.DataFrame(rows)
    snapshot = build_snapshot(frame, "2024-03-01", observation_days=60, prediction_days=90)
    labels = snapshot.set_index("CustomerID")["churned"]
    assert labels.loc[11] == 0
    assert labels.loc[22] == 1
    assert snapshot["snapshot_date"].nunique() == 1


def test_build_snapshot_rejects_incomplete_future_window():
    frame = pd.DataFrame([{
        "CustomerID": 1, "InvoiceNo": "A", "InvoiceDate": "2024-01-01",
        "Quantity": 1, "Revenue": 10.0, "StockCode": "SKU",
    }])
    with pytest.raises(ValueError, match="complete future"):
        build_snapshot(frame, "2023-12-01", observation_days=30, prediction_days=90)
