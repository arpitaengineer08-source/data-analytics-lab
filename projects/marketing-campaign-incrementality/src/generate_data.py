"""Generate deterministic synthetic channel and randomized test data."""
from pathlib import Path
import numpy as np
import pandas as pd
ROOT=Path(__file__).resolve().parents[1]

def generate(seed=29, users=12000):
    rng=np.random.default_rng(seed)
    channels=np.array(["Search","Social","Email","Affiliate"])
    spend={"Search":42000,"Social":36000,"Email":8000,"Affiliate":14000}
    rows=[]
    for ch in channels:
        n=users//4
        p={"Search":0.085,"Social":0.052,"Email":0.11,"Affiliate":0.064}[ch]
        conv=rng.binomial(1,p,n)
        revenue=np.where(conv==1,rng.gamma(2.2,75,n),0).round(2)
        rows.extend((ch, f"{ch[:2].upper()}{i:05d}", int(c), float(r), spend[ch]/n)
                    for i,(c,r) in enumerate(zip(conv,revenue)))
    campaigns=pd.DataFrame(rows,columns=["channel","user_id","converted","revenue","allocated_cost"])
    exp_n=users
    treatment=rng.binomial(1,0.5,exp_n)
    prob=np.where(treatment==1,0.082,0.070)
    converted=rng.binomial(1,prob)
    experiment=pd.DataFrame({"user_id":[f"EXP{i:06d}" for i in range(exp_n)],
                             "treatment":treatment,"converted":converted})
    return campaigns,experiment

if __name__=="__main__":
    (ROOT/"data").mkdir(exist_ok=True)
    c,e=generate()
    c.to_csv(ROOT/"data/campaign_users.csv",index=False)
    e.to_csv(ROOT/"data/experiment_users.csv",index=False)
    print(f"Generated {len(c)} campaign-user rows and {len(e)} experiment assignments")
