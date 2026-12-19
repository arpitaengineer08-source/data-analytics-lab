"""Customer cohort retention analysis for the UCI Online Retail dataset."""
from __future__ import annotations
import argparse
from pathlib import Path
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

ROOT=Path(__file__).resolve().parents[3]
OUT=Path(__file__).resolve().parents[1]/"outputs"

def load_and_prepare(path: Path) -> pd.DataFrame:
    if not path.exists():
        raise FileNotFoundError(path)
    df=pd.read_excel(path,engine="openpyxl")
    df.columns=[str(c).strip().replace(" ","") for c in df.columns]
    required={"InvoiceNo","InvoiceDate","Quantity","UnitPrice","CustomerID"}
    missing=required.difference(df.columns)
    if missing: raise ValueError(f"Missing required columns: {sorted(missing)}")
    df["InvoiceNo"]=df["InvoiceNo"].astype("string").str.strip()
    df["InvoiceDate"]=pd.to_datetime(df["InvoiceDate"],errors="coerce")
    df["CustomerID"]=pd.to_numeric(df["CustomerID"],errors="coerce")
    df["Quantity"]=pd.to_numeric(df["Quantity"],errors="coerce")
    df["UnitPrice"]=pd.to_numeric(df["UnitPrice"],errors="coerce")
    df=df.drop_duplicates()
    valid=(~df["InvoiceNo"].str.startswith("C",na=False)) & df["InvoiceDate"].notna() & df["CustomerID"].notna() & (df["Quantity"]>0) & (df["UnitPrice"]>0)
    sales=df.loc[valid,["InvoiceNo","InvoiceDate","CustomerID","Quantity","UnitPrice"]].copy()
    sales["CustomerID"]=sales["CustomerID"].astype("int64")
    sales["InvoiceMonth"]=sales["InvoiceDate"].dt.to_period("M")
    sales["CohortMonth"]=sales.groupby("CustomerID")["InvoiceMonth"].transform("min")
    sales["CohortIndex"]=(sales["InvoiceMonth"].dt.year-sales["CohortMonth"].dt.year)*12+(sales["InvoiceMonth"].dt.month-sales["CohortMonth"].dt.month)+1
    sales["Revenue"]=sales["Quantity"]*sales["UnitPrice"]
    return sales

def build_cohorts(sales: pd.DataFrame) -> tuple[pd.DataFrame,pd.DataFrame]:
    counts=(sales.groupby(["CohortMonth","CohortIndex"])["CustomerID"].nunique().reset_index(name="Customers"))
    counts["CohortMonth"]=counts["CohortMonth"].astype(str)
    sizes=counts[counts["CohortIndex"]==1][["CohortMonth","Customers"]].rename(columns={"Customers":"CohortSize"})
    counts=counts.merge(sizes,on="CohortMonth",how="left")
    counts["RetentionRate"]=counts["Customers"]/counts["CohortSize"]
    pivot=counts.pivot(index="CohortMonth",columns="CohortIndex",values="RetentionRate").sort_index()
    return counts,pivot

def main():
    p=argparse.ArgumentParser(description="Customer cohort retention analysis")
    p.add_argument("--input",type=Path,default=ROOT/"data"/"Online Retail.xlsx")
    p.add_argument("--output",type=Path,default=OUT)
    a=p.parse_args()
    sales=load_and_prepare(a.input)
    counts,pivot=build_cohorts(sales)
    a.output.mkdir(parents=True,exist_ok=True)
    counts.to_csv(a.output/"cohort_retention_long.csv",index=False)
    pivot.to_csv(a.output/"cohort_retention_matrix.csv")
    fig,ax=plt.subplots(figsize=(12,7))
    im=ax.imshow(pivot.to_numpy(),aspect="auto",vmin=0,vmax=1,cmap="Blues")
    ax.set_title("Monthly Customer Cohort Retention")
    ax.set_xlabel("Months since first purchase"); ax.set_ylabel("Acquisition cohort")
    ax.set_xticks(range(len(pivot.columns)),[str(x) for x in pivot.columns])
    ax.set_yticks(range(len(pivot.index)),pivot.index)
    fig.colorbar(im,ax=ax,label="Retention rate")
    fig.tight_layout(); fig.savefig(a.output/"cohort_retention_heatmap.png",dpi=160); plt.close(fig)
    print(f"Identified customers: {sales.CustomerID.nunique():,}")
    print(f"Cohorts: {sales.CohortMonth.nunique():,}")
    print(f"Outputs: {a.output}")

if __name__=="__main__": main()
