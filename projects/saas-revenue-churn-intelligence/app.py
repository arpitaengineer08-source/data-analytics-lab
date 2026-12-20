from pathlib import Path
import sys
import streamlit as st
import pandas as pd
ROOT=Path(__file__).resolve().parent
sys.path.insert(0,str(ROOT/"src"))
from generate_data import generate
from analyze import month_end_metrics, cohort_retention
st.set_page_config(page_title="SaaS Revenue & Churn",layout="wide")
st.title("SaaS Revenue & Churn Intelligence")
st.caption("Synthetic portfolio dataset · Python, Pandas and cohort analytics")
p=ROOT/"data/subscriptions.csv"
subs=pd.read_csv(p,parse_dates=["start_date","end_date"]) if p.exists() else generate()
monthly=month_end_metrics(subs)
cohorts=cohort_retention(subs)
latest=monthly.iloc[-1]
previous=monthly.iloc[-2] if len(monthly)>1 else latest
a,b,c,d=st.columns(4)
a.metric("Month-end MRR","$ "+format(latest.mrr,",.0f"),format(latest.mrr-previous.mrr,",+.0f"))
b.metric("Active customers",str(int(latest.active_customers)),str(int(latest.active_customers-previous.active_customers)))
c.metric("ARR run-rate","$ "+format(latest.arr_run_rate,",.0f"))
d.metric("Logo churn",format(latest.logo_churn_rate,".1%"))
st.subheader("Monthly recurring revenue")
st.line_chart(monthly.set_index("month_end")[["mrr"]])
st.subheader("Active customer trend")
st.line_chart(monthly.set_index("month_end")[["active_customers"]])
st.subheader("Cohort retention")
pivot=cohorts.pivot(index="cohort_month",columns="cohort_age_month",values="retention_rate")
st.dataframe(pivot,use_container_width=True)
st.subheader("Monthly KPI detail")
st.dataframe(monthly,use_container_width=True)
st.caption("ARR is an MRR run-rate, not recognized annual revenue. Synthetic data is illustrative.")
