"""Chronological backtesting and probability calibration for customer churn."""
from __future__ import annotations

import argparse
from pathlib import Path

import numpy as np
import pandas as pd
from sklearn.calibration import CalibratedClassifierCV, calibration_curve
from sklearn.impute import SimpleImputer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import (
    accuracy_score, average_precision_score, brier_score_loss, f1_score,
    precision_score, recall_score, roc_auc_score,
)
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler

from src.churn_model import FEATURES, build_churn_dataset


def build_snapshot(
    transactions: pd.DataFrame,
    snapshot_date: str | pd.Timestamp,
    observation_days: int = 180,
    prediction_days: int = 90,
) -> pd.DataFrame:
    """Build one labelled snapshot; require a complete future label window."""
    cutoff = pd.Timestamp(snapshot_date).normalize()
    latest = pd.to_datetime(transactions["InvoiceDate"], errors="coerce").max().normalize()
    if cutoff + pd.Timedelta(days=prediction_days) > latest:
        raise ValueError("Snapshot has no complete future prediction window.")
    data = transactions.copy()
    data["InvoiceDate"] = pd.to_datetime(data["InvoiceDate"], errors="coerce")
    data = data.dropna(subset=["CustomerID", "InvoiceNo", "InvoiceDate"])
    start = cutoff - pd.Timedelta(days=observation_days)
    observed = data[(data["InvoiceDate"] > start) & (data["InvoiceDate"] <= cutoff)]
    future = data[(data["InvoiceDate"] > cutoff) & (data["InvoiceDate"] <= cutoff + pd.Timedelta(days=prediction_days))]
    if observed.empty:
        raise ValueError(f"No observations before snapshot {cutoff.date()}.")
    features = observed.groupby("CustomerID").agg(
        last_purchase=("InvoiceDate", "max"),
        first_purchase=("InvoiceDate", "min"),
        orders=("InvoiceNo", "nunique"),
        revenue=("Revenue", "sum"),
        units=("Quantity", "sum"),
        unique_products=("StockCode", "nunique"),
    )
    features["recency_days"] = (cutoff - features["last_purchase"]).dt.days
    features["customer_age_days"] = (features["last_purchase"] - features["first_purchase"]).dt.days.clip(lower=0)
    features["avg_order_value"] = features["revenue"] / features["orders"].clip(lower=1)
    features["purchase_frequency_per_year"] = features["orders"] / (features["customer_age_days"].clip(lower=1) / 365.25)
    future_orders = future.groupby("CustomerID")["InvoiceNo"].nunique()
    features["churned"] = (future_orders.reindex(features.index, fill_value=0) == 0).astype(int)
    features["snapshot_date"] = cutoff
    return features.reset_index()


def run_temporal_validation(
    transactions_path: str | Path,
    output_dir: str | Path,
    observation_days: int = 180,
    prediction_days: int = 90,
) -> dict:
    """Train on earlier rolling snapshots and test only on the latest snapshot."""
    tx = pd.read_csv(transactions_path)
    dates = pd.to_datetime(tx["InvoiceDate"], errors="coerce").dropna()
    first, last = dates.min().normalize(), dates.max().normalize()
    snapshots = []
    date = first + pd.Timedelta(days=observation_days)
    while date + pd.Timedelta(days=prediction_days) <= last:
        snapshots.append(date)
        date += pd.Timedelta(days=prediction_days)
    if len(snapshots) < 2:
        raise ValueError("Insufficient history: need at least two complete chronological snapshots.")

    frames = [build_snapshot(tx, d, observation_days, prediction_days) for d in snapshots]
    train = pd.concat(frames[:-1], ignore_index=True)
    test = frames[-1]
    if train["churned"].nunique() != 2 or train["churned"].value_counts().min() < 3:
        raise ValueError("Earlier snapshots need at least three examples of each churn class.")
    if test["churned"].nunique() != 2:
        raise ValueError("Latest snapshot must contain both churn classes.")

    base = Pipeline([
        ("imputer", SimpleImputer(strategy="median")),
        ("scale", StandardScaler()),
        ("classifier", LogisticRegression(class_weight="balanced", max_iter=1000, random_state=42)),
    ])
    calibrated = CalibratedClassifierCV(estimator=base, method="sigmoid", cv=3)
    calibrated.fit(train[FEATURES].replace([np.inf, -np.inf], np.nan), train["churned"])
    probabilities = calibrated.predict_proba(test[FEATURES].replace([np.inf, -np.inf], np.nan))[:, 1]
    actual = test["churned"].to_numpy()
    predicted = (probabilities >= 0.5).astype(int)
    metrics = {
        "train_snapshots": len(frames) - 1,
        "test_snapshot": snapshots[-1].date().isoformat(),
        "train_rows": len(train),
        "test_customers": len(test),
        "accuracy": accuracy_score(actual, predicted),
        "precision": precision_score(actual, predicted, zero_division=0),
        "recall": recall_score(actual, predicted, zero_division=0),
        "f1": f1_score(actual, predicted, zero_division=0),
        "roc_auc": roc_auc_score(actual, probabilities),
        "average_precision": average_precision_score(actual, probabilities),
        "brier_score": brier_score_loss(actual, probabilities),
    }
    observed, predicted_mean = calibration_curve(actual, probabilities, n_bins=5, strategy="quantile")
    out = Path(output_dir)
    out.mkdir(parents=True, exist_ok=True)
    pd.DataFrame([metrics]).to_csv(out / "churn_temporal_metrics.csv", index=False)
    pd.DataFrame({
        "mean_predicted_probability": predicted_mean,
        "observed_churn_rate": observed,
    }).to_csv(out / "churn_calibration_curve.csv", index=False)
    return metrics


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--transactions", default="projects/customer-360-lifetime-value/outputs/clean_transactions.csv")
    parser.add_argument("--output-dir", default="projects/customer-360-lifetime-value/outputs/churn")
    args = parser.parse_args()
    print(run_temporal_validation(args.transactions, args.output_dir))


if __name__ == "__main__":
    main()
