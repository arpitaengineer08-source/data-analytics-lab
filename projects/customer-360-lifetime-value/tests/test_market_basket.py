import pandas as pd
import pytest

from src.market_basket import mine_association_rules


def test_mines_directed_rules_with_support_confidence_and_lift():
    transactions = pd.DataFrame([
        {"InvoiceNo": "1", "StockCode": "A", "Description": "Alpha"},
        {"InvoiceNo": "1", "StockCode": "B", "Description": "Beta"},
        {"InvoiceNo": "2", "StockCode": "A", "Description": "Alpha"},
        {"InvoiceNo": "2", "StockCode": "B", "Description": "Beta"},
        {"InvoiceNo": "3", "StockCode": "A", "Description": "Alpha"},
        {"InvoiceNo": "4", "StockCode": "C", "Description": "Gamma"},
    ])
    rules = mine_association_rules(transactions, min_support_count=2, min_confidence=0.1)
    a_to_b = rules.query("antecedent == 'A' and consequent == 'B'").iloc[0]
    b_to_a = rules.query("antecedent == 'B' and consequent == 'A'").iloc[0]

    assert a_to_b["pair_invoice_count"] == 2
    assert a_to_b["support_pct"] == 50.0
    assert a_to_b["confidence_pct"] == pytest.approx(66.67, abs=0.01)
    assert a_to_b["lift"] == pytest.approx(1.3333, abs=0.0001)
    assert b_to_a["confidence_pct"] == 100.0
    assert a_to_b["antecedent_description"] == "Alpha"


def test_deduplicates_product_lines_within_invoice():
    transactions = pd.DataFrame([
        {"InvoiceNo": "1", "StockCode": "A"},
        {"InvoiceNo": "1", "StockCode": "A"},
        {"InvoiceNo": "1", "StockCode": "B"},
        {"InvoiceNo": "2", "StockCode": "A"},
        {"InvoiceNo": "2", "StockCode": "B"},
    ])
    rules = mine_association_rules(transactions, min_support_count=2)
    assert len(rules) == 2
    assert set(rules["pair_invoice_count"]) == {2}


def test_rejects_invalid_thresholds_and_missing_columns():
    with pytest.raises(ValueError):
        mine_association_rules(pd.DataFrame({"InvoiceNo": ["1"]}))
    sample = pd.DataFrame({"InvoiceNo": ["1"], "StockCode": ["A"]})
    with pytest.raises(ValueError):
        mine_association_rules(sample, min_support_count=0)
    with pytest.raises(ValueError):
        mine_association_rules(sample, min_confidence=1.1)


def test_returns_empty_schema_when_no_frequent_pairs():
    sample = pd.DataFrame([
        {"InvoiceNo": "1", "StockCode": "A"},
        {"InvoiceNo": "2", "StockCode": "B"},
    ])
    rules = mine_association_rules(sample, min_support_count=2)
    assert rules.empty
    assert "lift" in rules.columns
