from pathlib import Path
import streamlit as st
import pandas as pd
ROOT=Path(__file__).resolve().parent
st.set_page_config(page_title="Global Development Indicators",layout="wide")
st.title("Global Development & Digital Economy")
st.caption("World Bank public indicators · Country comparisons · Annual trends")
path=ROOT/"data/world_bank_indicators.csv"
if not path.exists():
    st.warning("Dataset not downloaded yet. Run python src/fetch_data.py from this project folder, then refresh.")
    st.markdown("[World Bank Indicators API](https://api.worldbank.org/)")
    st.stop()
data=pd.read_csv(path)
countries=sorted(data.country.dropna().unique())
selected=st.multiselect("Countries",countries,default=countries)
view=data[data.country.isin(selected)].sort_values("year")
latest=view.dropna(subset=["gdp_per_capita_usd","internet_users_pct"]).sort_values("year").groupby("country",as_index=False).tail(1)
a,b,c=st.columns(3)
a.metric("Countries selected",str(len(selected)))
b.metric("Country-year observations",str(len(view)))
c.metric("Latest year available",str(int(view.year.max())) if len(view) else "—")
st.subheader("GDP per capita (current US$)")
st.line_chart(view.pivot(index="year",columns="country",values="gdp_per_capita_usd"))
st.subheader("Internet usage (% of population)")
st.line_chart(view.pivot(index="year",columns="country",values="internet_users_pct"))
st.subheader("Latest available country snapshot")
st.dataframe(latest[["country","year","gdp_per_capita_usd","population","internet_users_pct","unemployment_pct"]],use_container_width=True)
st.subheader("GDP per capita vs internet adoption")
st.scatter_chart(latest,x="internet_users_pct",y="gdp_per_capita_usd",color="country")
st.caption("Current-US-dollar GDP per capita is not inflation-adjusted or PPP-adjusted. Association is not causation.")
