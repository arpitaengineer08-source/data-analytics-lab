"""Calculate month-end SaaS revenue, churn and cohort metrics."""
from pathlib import Path
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data" / "subscriptions.csv"
OUT = ROOT / "outputs"


def month_end_metrics(subs: pd.DataFrame) -> pd.DataFrame:
    x = subs.copy()
    x["start_date"] = pd.to_datetime(x["start_date"])
    x["end_date"] = pd.to_datetime(x["end_date"])
    months = pd.date_range(x["start_date"].min().to_period("M").to_timestamp(),
                           "2025-12-31", freq="ME")
    rows = []
    previous_ids, previous_mrr = set(), 0.0
    for month in months:
        active = x[(x.start_date <= month) & (x.end_date.isna() | (x.end_date > month))]
        ids = set(active.customer_id)
        mrr = float(active.monthly_price.sum())
        churned = previous_ids - ids
        lost_mrr = float(x[x.customer_id.isin(churned)].monthly_price.sum())
        rows.append({
            "month_end": month, "active_customers": len(ids), "mrr": mrr,
            "arr_run_rate": mrr * 12,
            "logo_churn_rate": len(churned) / len(previous_ids) if previous_ids else 0.0,
            "gross_revenue_churn_rate": lost_mrr / previous_mrr if previous_mrr else 0.0,
            "churned_customers": len(churned),
        })
        previous_ids, previous_mrr = ids, mrr
    return pd.DataFrame(rows)


def cohort_retention(subs: pd.DataFrame) -> pd.DataFrame:
    x = subs.copy()
    x["start_date"] = pd.to_datetime(x.start_date)
    x["end_date"] = pd.to_datetime(x.end_date)
    x["cohort_month"] = x.start_date.dt.to_period("M").dt.to_timestamp()
    months = pd.date_range(x.cohort_month.min(), "2025-12-31", freq="ME")
    rows = []
    for cohort, group in x.groupby("cohort_month"):
        size = group.customer_id.nunique()
        for month in months[months >= cohort + pd.offsets.MonthEnd(0)]:
            active = group[(group.start_date <= month) & (group.end_date.isna() | (group.end_date > month))]
            rows.append({"cohort_month": cohort, "month_end": month,
                         "cohort_age_month": (month.year-cohort.year)*12 + month.month-cohort.month,
                         "cohort_size": size, "active_customers": active.customer_id.nunique(),
                         "retention_rate": active.customer_id.nunique()/size if size else 0.0})
    return pd.DataFrame(rows)


def run(data_path=DATA, output_dir=OUT):
    subs = pd.read_csv(data_path, parse_dates=["start_date", "end_date"])
    output_dir = Path(output_dir)
    output_dir.mkdir(parents=True, exist_ok=True)
    monthly = month_end_metrics(subs)
    cohorts = cohort_retention(subs)
    monthly.to_csv(output_dir / "monthly_revenue_metrics.csv", index=False)
    cohorts.to_csv(output_dir / "cohort_retention.csv", index=False)
    return monthly, cohorts


if __name__ == "__main__":
    monthly, cohorts = run()
    print(monthly.tail())
    print(f"Wrote {len(cohorts)} cohort observations")
