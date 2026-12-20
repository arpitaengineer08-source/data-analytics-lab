import pandas as pd
import pytest

from src.churn_model import build_churn_dataset, train_churn_model


def test_churn_label_uses_future_activity_not_observation_features():
    rows = []
    for customer, dates in {
        1: ["2024-01-10", "2024-02-10", "2024-03-10", "2024-06-10"],
        2: ["2024-01-12", "2024-02-12", "2024-03-12"],
        3: ["2024-01-14", "2024-02-14", "2024-03-14", "2024-06-12"],
        4: ["2024-01-16", "2024-02-16", "2024-03-16"],
    }.items():
        for i, date in enumerate(dates):
            rows.append({
                "CustomerID": customer, "InvoiceNo": f"{customer}-{i}",
                "InvoiceDate": date, "Quantity": 1, "Revenue": 10.0 + customer,
                "StockCode": f"P{i % 2}",
            })
    dataset, cutoff = build_churn_dataset(pd.DataFrame(rows), observation_days=120, prediction_days=90)
    labels = dataset.set_index("CustomerID")["churned"]
    assert labels.loc[1] == 0
    assert labels.loc[2] == 1
    assert labels.loc[3] == 0
    assert labels.loc[4] == 1
    assert (dataset["last_purchase"] <= cutoff).all()


def test_churn_dataset_rejects_invalid_windows():
    frame = pd.DataFrame([{
        "CustomerID": 1, "InvoiceNo": "1", "InvoiceDate": "2024-01-01",
        "Quantity": 1, "Revenue": 5, "StockCode": "A",
    }])
    with pytest.raises(ValueError):
        build_churn_dataset(frame, observation_days=0)


def test_model_requires_both_target_classes():
    frame = pd.DataFrame({
        "recency_days": [1, 2, 3], "orders": [1, 2, 3],
        "revenue": [10, 20, 30], "units": [1, 2, 3],
        "avg_order_value": [10, 10, 10], "unique_products": [1, 1, 2],
        "purchase_frequency_per_year": [2, 3, 4],
        "customer_age_days": [10, 20, 30], "churned": [1, 1, 1],
    })
    with pytest.raises(ValueError):
        train_churn_model(frame)


def test_model_returns_permutation_importance_for_features():
    from src.churn_model import FEATURES
    rows = []
    for i in range(40):
        churned = i % 2
        rows.append({
            "recency_days": 100 if churned else 5,
            "orders": 1 if churned else 5,
            "revenue": 20 + i,
            "units": 2 + i % 4,
            "avg_order_value": 10 + i % 3,
            "unique_products": 1 + i % 5,
            "purchase_frequency_per_year": 1 if churned else 8,
            "customer_age_days": 20 + i,
            "churned": churned,
        })
    model, metrics = train_churn_model(pd.DataFrame(rows))
    assert len(metrics["feature_importance"]) == len(FEATURES)
    assert set(metrics["feature_importance"][0]) == {
        "feature", "importance_mean", "importance_std"
    }
    assert hasattr(model, "predict_proba")


def test_model_comparison_contains_three_classifiers():
    from src.churn_model import FEATURES
    rows = []
    for i in range(48):
        churned = i % 2
        rows.append({
            "recency_days": 90 if churned else 8,
            "orders": 1 if churned else 4,
            "revenue": 15 + i * 2,
            "units": 1 + i % 5,
            "avg_order_value": 12 + i % 4,
            "unique_products": 1 + i % 3,
            "purchase_frequency_per_year": 1.2 if churned else 7.5,
            "customer_age_days": 30 + i,
            "churned": churned,
        })
    _, metrics = train_churn_model(pd.DataFrame(rows))
    names = {row["model"] for row in metrics["model_comparison"]}
    assert names == {"Logistic Regression", "Random Forest", "HistGradientBoosting"}
    assert metrics["selected_model"] in names
    assert len(metrics["feature_importance"]) == len(FEATURES)
