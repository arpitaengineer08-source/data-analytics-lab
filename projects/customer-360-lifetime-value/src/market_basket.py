"""Mine explainable pairwise market-basket association rules."""
from __future__ import annotations

import argparse
from pathlib import Path

import pandas as pd


def mine_association_rules(
    transactions: pd.DataFrame,
    min_support_count: int = 2,
    min_confidence: float = 0.10,
) -> pd.DataFrame:
    """Return directed A→B rules from frequent two-item baskets.

    Each invoice contributes at most once per product. Metrics are:
    support = pair invoices / all invoices;
    confidence(A→B) = pair invoices / invoices containing A;
    lift(A→B) = confidence(A→B) / support(B).
    """
    required = {"InvoiceNo", "StockCode"}
    missing = required.difference(transactions.columns)
    if missing:
        raise ValueError(f"Transactions missing columns: {sorted(missing)}")
    if min_support_count < 1:
        raise ValueError("min_support_count must be at least 1.")
    if not 0 <= min_confidence <= 1:
        raise ValueError("min_confidence must be between 0 and 1.")

    data = transactions.dropna(subset=["InvoiceNo", "StockCode"]).copy()
    data["InvoiceNo"] = data["InvoiceNo"].astype(str)
    data["StockCode"] = data["StockCode"].astype(str)
    data = data.drop_duplicates(["InvoiceNo", "StockCode"])
    total_invoices = data["InvoiceNo"].nunique()
    columns = [
        "antecedent", "antecedent_description", "consequent",
        "consequent_description", "pair_invoice_count", "total_invoices",
        "support_pct", "confidence_pct", "lift",
    ]
    if total_invoices == 0:
        return pd.DataFrame(columns=columns)

    descriptions = {}
    if "Description" in data.columns:
        descriptions = (
            data.dropna(subset=["Description"])
            .groupby("StockCode")["Description"].agg(lambda x: x.mode().iloc[0] if not x.mode().empty else "")
            .to_dict()
        )

    invoice_products = data.groupby("InvoiceNo")["StockCode"].agg(lambda x: sorted(set(x)))
    product_invoice_count = data.groupby("StockCode")["InvoiceNo"].nunique().to_dict()
    pair_counts: dict[tuple[str, str], int] = {}
    for products in invoice_products:
        for i, product_a in enumerate(products):
            for product_b in products[i + 1:]:
                pair = (product_a, product_b)
                pair_counts[pair] = pair_counts.get(pair, 0) + 1

    rules = []
    for (product_a, product_b), pair_count in pair_counts.items():
        if pair_count < min_support_count:
            continue
        for antecedent, consequent in ((product_a, product_b), (product_b, product_a)):
            confidence = pair_count / product_invoice_count[antecedent]
            if confidence < min_confidence:
                continue
            consequent_support = product_invoice_count[consequent] / total_invoices
            support = pair_count / total_invoices
            rules.append({
                "antecedent": antecedent,
                "antecedent_description": descriptions.get(antecedent, ""),
                "consequent": consequent,
                "consequent_description": descriptions.get(consequent, ""),
                "pair_invoice_count": pair_count,
                "total_invoices": total_invoices,
                "support_pct": round(support * 100, 3),
                "confidence_pct": round(confidence * 100, 2),
                "lift": round(confidence / consequent_support, 4),
            })

    if not rules:
        return pd.DataFrame(columns=columns)
    return pd.DataFrame(rules, columns=columns).sort_values(
        ["lift", "confidence_pct", "pair_invoice_count"],
        ascending=[False, False, False],
    ).reset_index(drop=True)


def run(
    transactions_path: str | Path,
    output_path: str | Path,
    min_support_count: int = 2,
    min_confidence: float = 0.10,
) -> pd.DataFrame:
    transactions = pd.read_csv(transactions_path)
    rules = mine_association_rules(
        transactions,
        min_support_count=min_support_count,
        min_confidence=min_confidence,
    )
    output = Path(output_path)
    output.parent.mkdir(parents=True, exist_ok=True)
    rules.to_csv(output, index=False)
    return rules


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--transactions", default="projects/customer-360-lifetime-value/outputs/clean_transactions.csv")
    parser.add_argument("--output", default="projects/customer-360-lifetime-value/outputs/market_basket/association_rules.csv")
    parser.add_argument("--min-support-count", type=int, default=2)
    parser.add_argument("--min-confidence", type=float, default=0.10)
    args = parser.parse_args()
    rules = run(args.transactions, args.output, args.min_support_count, args.min_confidence)
    print(f"Association rules generated: {len(rules):,}")
    if not rules.empty:
        print(rules.head(20).to_string(index=False))


if __name__ == "__main__":
    main()
