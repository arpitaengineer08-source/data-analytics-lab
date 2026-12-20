import sys, unittest
from pathlib import Path
import pandas as pd
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"src"))
from analyze import validate,latest_country_snapshot,yearly_global_summary

class IndicatorTests(unittest.TestCase):
    def setUp(self):
        self.data=pd.DataFrame([
            {"country_code":"IND","country":"India","year":2020,"gdp_per_capita_usd":1900.0,"population":1.3e9,"internet_users_pct":45.0,"unemployment_pct":7.0},
            {"country_code":"IND","country":"India","year":2021,"gdp_per_capita_usd":2100.0,"population":1.32e9,"internet_users_pct":50.0,"unemployment_pct":6.5},
            {"country_code":"USA","country":"United States","year":2021,"gdp_per_capita_usd":70000.0,"population":3.3e8,"internet_users_pct":90.0,"unemployment_pct":5.0},
        ])
    def test_latest_snapshot(self):
        result=latest_country_snapshot(self.data)
        india=result[result.country_code=="IND"].iloc[0]
        self.assertEqual(india.year,2021)
        self.assertEqual(india.internet_users_pct,50.0)
    def test_year_summary(self):
        result=yearly_global_summary(self.data)
        self.assertEqual(int(result.loc[result.year==2021,"countries_reporting"].iloc[0]),2)
    def test_duplicate_country_year_rejected(self):
        with self.assertRaises(ValueError): validate(pd.concat([self.data,self.data.iloc[[0]]],ignore_index=True))
    def test_percentage_range_rejected(self):
        bad=self.data.copy(); bad.loc[0,"internet_users_pct"]=120
        with self.assertRaises(ValueError): validate(bad)

if __name__=="__main__": unittest.main()
