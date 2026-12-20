"""Compute channel performance and treatment/control conversion lift."""
from pathlib import Path
import numpy as np
import pandas as pd
from scipy.stats import norm
ROOT=Path(__file__).resolve().parents[1]

def channel_metrics(data):
    x=data.groupby("channel",as_index=False).agg(
        users=("user_id","nunique"), conversions=("converted","sum"),
        attributed_revenue=("revenue","sum"), spend=("allocated_cost","sum"))
    x["conversion_rate"]=x.conversions/x.users
    x["cpa"]=x.spend/x.conversions.replace(0,np.nan)
    x["roas"]=x.attributed_revenue/x.spend.replace(0,np.nan)
    return x.sort_values("roas",ascending=False)

def experiment_metrics(data):
    g=data.groupby("treatment").converted.agg(["sum","count"])
    c,nc=int(g.loc[0,"sum"]),int(g.loc[0,"count"])
    t,nt=int(g.loc[1,"sum"]),int(g.loc[1,"count"])
    pc,pt=c/nc,t/nt
    pooled=(c+t)/(nc+nt)
    se=np.sqrt(pooled*(1-pooled)*(1/nc+1/nt))
    z=(pt-pc)/se if se else 0.0
    lift=pt-pc
    unpooled=np.sqrt(pt*(1-pt)/nt+pc*(1-pc)/nc)
    return pd.DataFrame([{"control_users":nc,"treatment_users":nt,
        "control_conversion":pc,"treatment_conversion":pt,
        "absolute_lift":lift,"relative_lift":lift/pc if pc else np.nan,
        "z_statistic":z,"p_value_two_sided":2*norm.sf(abs(z)),
        "ci95_lower":lift-1.96*unpooled,"ci95_upper":lift+1.96*unpooled}])

def run():
    data=pd.read_csv(ROOT/"data/campaign_users.csv")
    exp=pd.read_csv(ROOT/"data/experiment_users.csv")
    out=ROOT/"outputs"; out.mkdir(exist_ok=True)
    channel_metrics(data).to_csv(out/"channel_performance.csv",index=False)
    experiment_metrics(exp).to_csv(out/"experiment_results.csv",index=False)
    print(channel_metrics(data).to_string(index=False))
    print(experiment_metrics(exp).to_string(index=False))

if __name__=="__main__": run()
