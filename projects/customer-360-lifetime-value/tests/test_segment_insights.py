import pandas as pd

from src.segment_insights import build_segment_profiles


def test_segment_profiles_sum_to_full_customer_and_revenue_shares():
    customers = pd.DataFrame([
        {"CustomerID": 1, "segment": "Champions", "orders": 5, "revenue": 500.0,
         "recency_days": 2, "avg_order_value": 100.0, "estimated_12m_clv": 250.0},
        {"CustomerID": 2, "segment": "At Risk", "orders": 3, "revenue": 300.0,
         "recency_days": 80, "avg_order_value": 100.0, "estimated_12m_clv": 120.0},
        {"CustomerID": 3, "segment": "Hibernating", "orders": 1, "revenue": 100.0,
         "recency_days": 150, "avg_order_value": 100.0, "estimated_12m_clv": 30.0},
    ])
    profiles, risk = build_segment_profiles(customers)
    assert round(profiles["customer_share_pct"].sum(), 6) == 100.0
    assert round(profiles["revenue_share_pct"].sum(), 6) == 100.0
    assert set(risk["CustomerID"]) == {2, 3}
    assert profiles["recommended_action"].notna().all()
