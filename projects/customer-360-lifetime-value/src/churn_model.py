"""Train and evaluate a leakage-aware customer churn-risk classifier."""
from __future__ import annotations

import argparse
from pathlib import Path

import joblib
import numpy as np
import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.impute import SimpleImputer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import (
    accuracy_score, average_precision_score, classification_report,
    confusion_matrix, f1_score, precision_score, recall_score, roc_auc_score,
)
from sklearn.model_selection import train_test_split
from sklearn.inspection import permutation_importance
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler


FEATURES = [
    "recency_days", "orders", "revenue", "units", "avg_order_value",
    "unique_products", "purchase_frequency_per_year", "customer_age_days",
]


def build_churn_dataset(
    transactions: pd.DataFrame,
    observation_days: int = 180,
    prediction_days: int = 90,
) -> tuple[pd.DataFrame, pd.Timestamp]:
    """Use a fixed historical observation window and label inactivity in the next horizon."""
    required = {"CustomerID", "InvoiceNo", "InvoiceDate", "Quantity", "Revenue", "StockCode"}
    missing = required.difference(transactions.columns)
    if missing:
        raise ValueError(f"Transactions missing columns: {sorted(missing)}")
    if observation_days < 1 or prediction_days < 1:
        raise ValueError("Observation and prediction windows must be positive.")

    data = transactions.copy()
    data["InvoiceDate"] = pd.to_datetime(data["InvoiceDate"], errors="coerce")
    data = data.dropna(subset=["CustomerID", "InvoiceNo", "InvoiceDate"])
    if data.empty:
        raise ValueError("No valid dated transactions available.")

    # Last date with transactions defines a complete label horizon.
    end_date = data["InvoiceDate"].max().normalize()
    cutoff = end_date - pd.Timedelta(days=prediction_days)
    observation_start = cutoff - pd.Timedelta(days=observation_days)
    observed = data[(data["InvoiceDate"] > observation_start) & (data["InvoiceDate"] <= cutoff)].copy()
    future = data[(data["InvoiceDate"] > cutoff) & (data["InvoiceDate"] <= end_date)].copy()
    if observed.empty:
        raise ValueError("Observation window contains no transactions.")

    features = observed.groupby("CustomerID").agg(
        last_purchase=("InvoiceDate", "max"),
        first_purchase=("InvoiceDate", "min"),
        orders=("InvoiceNo", "nunique"),
        revenue=("Revenue", "sum"),
        units=("Quantity", "sum"),
        unique_products=("StockCode", "nunique"),
    )
    features["recency_days"] = (cutoff - features["last_purchase"]).dt.days
    features["customer_age_days"] = (
        features["last_purchase"] - features["first_purchase"]
    ).dt.days.clip(lower=0)
    features["avg_order_value"] = features["revenue"] / features["orders"].clip(lower=1)
    features["purchase_frequency_per_year"] = (
        features["orders"] / (features["customer_age_days"].clip(lower=1) / 365.25)
    )
    future_orders = future.groupby("CustomerID")["InvoiceNo"].nunique()
    features["future_orders"] = future_orders.reindex(features.index, fill_value=0)
    features["churned"] = (features["future_orders"] == 0).astype(int)
    features = features.reset_index()
    features["snapshot_date"] = cutoff
    return features, cutoff


def train_churn_model(dataset: pd.DataFrame, random_state: int = 42):
    missing = set(FEATURES + ["churned"]).difference(dataset.columns)
    if missing:
        raise ValueError(f"Churn dataset missing columns: {sorted(missing)}")
    if dataset["churned"].nunique() != 2:
        raise ValueError("Churn modelling requires both churned and active customers.")
    counts = dataset["churned"].value_counts()
    if counts.min() < 2:
        raise ValueError("At least two customers in each class are required.")

    X = dataset[FEATURES].replace([np.inf, -np.inf], np.nan)
    y = dataset["churned"].astype(int)
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.25, random_state=random_state, stratify=y
    )
    model = Pipeline([
        ("imputer", SimpleImputer(strategy="median")),
        ("scale", StandardScaler()),
        ("classifier", LogisticRegression(class_weight="balanced", max_iter=1000, random_state=random_state)),
    ])
    model.fit(X_train, y_train)
    probabilities = model.predict_proba(X_test)[:, 1]
    predictions = (probabilities >= 0.5).astype(int)
    permutation = permutation_importance(
        model, X_test, y_test, n_repeats=10, random_state=random_state,
        scoring="average_precision",
    )
    importance = pd.DataFrame({
        "feature": FEATURES,
        "importance_mean": permutation.importances_mean,
        "importance_std": permutation.importances_std,
    }).sort_values("importance_mean", ascending=False).reset_index(drop=True)
    metrics = {
        "feature_importance": importance.to_dict(orient="records"),
        "test_customers": int(len(y_test)),
        "churn_prevalence_pct": round(float(y_test.mean() * 100), 2),
        "accuracy": round(float(accuracy_score(y_test, predictions)), 4),
        "precision": round(float(precision_score(y_test, predictions, zero_division=0)), 4),
        "recall": round(float(recall_score(y_test, predictions, zero_division=0)), 4),
        "f1": round(float(f1_score(y_test, predictions, zero_division=0)), 4),
        "roc_auc": round(float(roc_auc_score(y_test, probabilities)), 4),
        "average_precision": round(float(average_precision_score(y_test, probabilities)), 4),
        "confusion_matrix": confusion_matrix(y_test, predictions, labels=[0, 1]).tolist(),
        "classification_report": classification_report(y_test, predictions, zero_division=0, output_dict=True),
    }
    return model, metrics


def run(transactions_path: str | Path, output_dir: str | Path) -> dict:
    transactions = pd.read_csv(transactions_path)
    dataset, cutoff = build_churn_dataset(transactions)
    model, metrics = train_churn_model(dataset)
    output = Path(output_dir)
    output.mkdir(parents=True, exist_ok=True)

    scoring = dataset.copy()
    scoring["churn_risk_probability"] = model.predict_proba(
        scoring[FEATURES].replace([np.inf, -np.inf], np.nan)
    )[:, 1]
    scoring["risk_band"] = pd.cut(
        scoring["churn_risk_probability"],
        bins=[-0.001, 0.33, 0.66, 1.001],
        labels=["Low", "Medium", "High"],
    ).astype(str)
    scoring.sort_values("churn_risk_probability", ascending=False).to_csv(
        output / "customer_churn_risk.csv", index=False
    )
    dataset.to_csv(output / "churn_training_dataset.csv", index=False)
    pd.DataFrame([{
        "snapshot_date": cutoff.date().isoformat(),
        **{k: v for k, v in metrics.items() if k not in {"classification_report", "confusion_matrix", "feature_importance"}},
        "confusion_matrix": str(metrics["confusion_matrix"]),
    }]).to_csv(output / "churn_model_metrics.csv", index=False)
    pd.DataFrame(metrics["feature_importance"]).to_csv(
        output / "churn_feature_importance.csv", index=False
    )

    # Logistic-regression contributions are in log-odds, not causal effects.
    clean_features = scoring[FEATURES].replace([np.inf, -np.inf], np.nan)
    transformed = model.named_steps["scale"].transform(
        model.named_steps["imputer"].transform(clean_features)
    )
    contributions = transformed * model.named_steps["classifier"].coef_[0]
    explanation = pd.DataFrame(
        contributions,
        columns=[f"{name}_log_odds_contribution" for name in FEATURES],
    )
    explanation.insert(0, "CustomerID", scoring["CustomerID"].values)
    explanation.insert(1, "churn_risk_probability", scoring["churn_risk_probability"].values)
    explanation.to_csv(output / "customer_churn_explanations.csv", index=False)
    joblib.dump(model, output / "churn_model.joblib")
    return metrics


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--transactions", default="projects/customer-360-lifetime-value/outputs/clean_transactions.csv")
    parser.add_argument("--output-dir", default="projects/customer-360-lifetime-value/outputs/churn")
    args = parser.parse_args()
    metrics = run(args.transactions, args.output_dir)
    print("Churn model holdout metrics:")
    for key, value in metrics.items():
        if key not in {"classification_report", "confusion_matrix"}:
            print(f"{key}: {value}")


if __name__ == "__main__":
    main()
