from pathlib import Path
import sys
import streamlit as st
import pandas as pd
ROOT=Path(__file__).resolve().parent
sys.path.insert(0,str(ROOT/"src"))
from generate_data import generate
from analyze import channel_metrics,experiment_metrics
st.set_page_config(page_title="Campaign Analytics",layout="wide")
st.title("Marketing Campaign Performance & Incrementality")
st.caption("Synthetic marketing and randomized experiment data")
if (ROOT/"data/campaign_users.csv").exists() and (ROOT/"data/experiment_users.csv").exists():
    campaign=pd.read_csv(ROOT/"data/campaign_users.csv")
    experiment=pd.read_csv(ROOT/"data/experiment_users.csv")
else:
    campaign,experiment=generate()
channels=channel_metrics(campaign)
test=experiment_metrics(experiment).iloc[0]
a,b,c,d=st.columns(4)
a.metric("Campaign spend","$ "+format(channels.spend.sum(),",.0f"))
b.metric("Attributed revenue","$ "+format(channels.attributed_revenue.sum(),",.0f"))
c.metric("Overall ROAS",format(channels.attributed_revenue.sum()/channels.spend.sum(),".2f")+"x")
d.metric("Experiment absolute lift",format(test.absolute_lift,".2%"))
st.subheader("Channel performance")
st.dataframe(channels,use_container_width=True)
st.bar_chart(channels.set_index("channel")[["roas","conversion_rate"]])
st.subheader("Randomized experiment")
st.write("Control conversion: "+format(test.control_conversion,".2%")+" · Treatment conversion: "+format(test.treatment_conversion,".2%"))
st.write("95% CI for absolute lift: "+format(test.ci95_lower,".2%")+" to "+format(test.ci95_upper,".2%"))
st.write("Two-sided z-test p-value: "+format(test.p_value_two_sided,".4f"))
if test.p_value_two_sided<0.05:
    st.success("The simulated experiment shows evidence of a conversion-rate difference at the 5% level.")
else:
    st.info("The simulated experiment does not show a statistically significant difference at the 5% level.")
st.caption("ROAS is attributed revenue divided by spend, not causal lift. Experiment data is simulated.")
