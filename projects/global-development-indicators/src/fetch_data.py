"""Fetch selected annual indicators from the World Bank public API."""
from pathlib import Path
from datetime import date
import requests
import pandas as pd

ROOT=Path(__file__).resolve().parents[1]
COUNTRIES=["IND","USA","CHN","DEU","BRA"]
INDICATORS={
    "NY.GDP.PCAP.CD":"gdp_per_capita_usd",
    "SP.POP.TOTL":"population",
    "IT.NET.USER.ZS":"internet_users_pct",
    "SL.UEM.TOTL.ZS":"unemployment_pct",
}

def fetch_indicator(indicator, label, start_year=2010, end_year=2023, session=requests):
    """Fetch every API page for one indicator and return normalized observations."""
    country=";".join(COUNTRIES)
    url=f"https://api.worldbank.org/v2/country/{country}/indicator/{indicator}"
    params={"date":f"{start_year}:{end_year}","format":"json","per_page":20000,"page":1}
    response=session.get(url,params=params,timeout=45)
    response.raise_for_status()
    payload=response.json()
    if not isinstance(payload,list) or len(payload)<2 or not isinstance(payload[0],dict):
        raise ValueError(f"Unexpected World Bank API response for {indicator}: {payload!r}")
    header=payload[0]
    pages=int(header.get("pages",1))
    rows=[]
    for page_number in range(1,pages+1):
        if page_number>1:
            params["page"]=page_number
            response=session.get(url,params=params,timeout=45)
            response.raise_for_status()
            payload=response.json()
        if not isinstance(payload,list) or len(payload)<2 or payload[1] is None:
            continue
        for item in payload[1]:
            rows.append({
                "country_code":item.get("countryiso3code"),
                "country":(item.get("country") or {}).get("value"),
                "year":int(item["date"]),
                "indicator":label,
                "value":item.get("value"),
            })
    if not rows:
        raise ValueError(f"No observations returned for {indicator}")
    return pd.DataFrame(rows)

def fetch_all(start_year=2010,end_year=2023,session=requests):
    frames=[fetch_indicator(code,label,start_year,end_year,session) for code,label in INDICATORS.items()]
    long=pd.concat(frames,ignore_index=True)
    wide=long.pivot_table(index=["country_code","country","year"],columns="indicator",values="value",aggfunc="first",dropna=False).reset_index()
    wide.columns.name=None
    return wide.sort_values(["country_code","year"]).reset_index(drop=True)

def run():
    data=fetch_all()
    if data.empty:
        raise RuntimeError("World Bank API returned an empty dataset")
    out=ROOT/"data"
    out.mkdir(parents=True,exist_ok=True)
    path=out/"world_bank_indicators.csv"
    data.to_csv(path,index=False)
    print(f"Saved {len(data)} country-year rows to {path} on {date.today().isoformat()}")
    print("Missing values by column:")
    print(data.isna().sum().to_string())

if __name__=="__main__":
    run()
