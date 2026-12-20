"""Validate and summarize World Bank country-year indicators."""
from pathlib import Path
import pandas as pd
ROOT=Path(__file__).resolve().parents[1]
REQUIRED={"country_code","country","year","gdp_per_capita_usd","population","internet_users_pct","unemployment_pct"}

def validate(data):
    missing=REQUIRED-set(data.columns)
    if missing: raise ValueError(f"Missing required columns: {sorted(missing)}")
    if data.duplicated(["country_code","year"]).any(): raise ValueError("Duplicate country-year rows")
    if not data.year.between(1900,2100).all(): raise ValueError("Invalid year value")
    for col in ["internet_users_pct","unemployment_pct"]:
        valid=data[col].dropna()
        if not valid.between(0,100).all(): raise ValueError(f"{col} must be between 0 and 100")
    return data.copy()

def latest_country_snapshot(data):
    x=validate(data).sort_values("year")
    return x.dropna(subset=["gdp_per_capita_usd","internet_users_pct"]).groupby("country_code",as_index=False).tail(1).sort_values("gdp_per_capita_usd",ascending=False)

def yearly_global_summary(data):
    x=validate(data)
    return x.groupby("year",as_index=False).agg(
        countries_reporting=("country_code","nunique"),
        mean_gdp_per_capita_usd=("gdp_per_capita_usd","mean"),
        mean_internet_users_pct=("internet_users_pct","mean"),
        mean_unemployment_pct=("unemployment_pct","mean"))

def correlation_summary(data):
    x=validate(data)
    return x[["gdp_per_capita_usd","internet_users_pct","population","unemployment_pct"]].corr()

def run():
    data=pd.read_csv(ROOT/"data/world_bank_indicators.csv")
    snapshot=latest_country_snapshot(data); yearly=yearly_global_summary(data)
    out=ROOT/"outputs"; out.mkdir(exist_ok=True)
    snapshot.to_csv(out/"latest_country_snapshot.csv",index=False)
    yearly.to_csv(out/"yearly_summary.csv",index=False)
    correlation_summary(data).to_csv(out/"correlation_matrix.csv")
    print(snapshot.to_string(index=False))
    print(f"Rows: {len(data)}; missing values by indicator:\n{data.isna().sum().to_string()}")

if __name__=="__main__": run()
