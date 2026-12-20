from pathlib import Path
import sys
import streamlit as st
import pandas as pd
ROOT=Path(__file__).resolve().parent
sys.path.insert(0,str(ROOT/"src"))
from generate_data import generate
from analyze import build_inventory_risk
st.set_page_config(page_title="Inventory Risk Intelligence",layout="wide")
st.title("Inventory Demand & Stockout Intelligence")
st.caption("Synthetic SKU demand and inventory · Replenishment decision support")
if (ROOT/"data/products.csv").exists() and (ROOT/"data/daily_demand.csv").exists():
    products=pd.read_csv(ROOT/"data/products.csv")
    demand=pd.read_csv(ROOT/"data/daily_demand.csv",parse_dates=["date"])
else:
    products,demand=generate()
z=st.slider("Safety-stock z factor",0.5,2.5,1.65,0.05)
risk=build_inventory_risk(products,demand,z)
due=risk[risk.estimated_shortfall_units>0]
a,b,c=st.columns(3)
a.metric("SKUs analysed",str(len(risk)))
b.metric("SKUs at/below reorder point",str(len(due)))
c.metric("Estimated replenishment shortfall",str(int(due.estimated_shortfall_units.sum()))+" units")
st.subheader("Highest replenishment priorities")
st.dataframe(risk[["sku","category","on_hand","avg_daily_demand","lead_time_days","reorder_point","estimated_shortfall_units","stockout_risk"]].head(20),use_container_width=True)
st.subheader("Risk by category")
summary=risk.assign(reorder_due=risk.estimated_shortfall_units.gt(0)).groupby("category").agg(skus=("sku","count"),reorder_due=("reorder_due","sum"),estimated_shortfall=("estimated_shortfall_units","sum"))
st.bar_chart(summary[["reorder_due","estimated_shortfall"]])
st.subheader("Demand history for a SKU")
sku=st.selectbox("Choose SKU",sorted(demand.sku.unique()))
st.line_chart(demand[demand.sku==sku].set_index("date")[["units_sold"]])
st.caption("Reorder point is an illustrative heuristic, not a validated demand forecast.")
