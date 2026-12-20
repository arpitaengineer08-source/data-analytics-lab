import sys
import unittest
from pathlib import Path

sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"src"))
from fetch_data import fetch_indicator

class FakeResponse:
    def __init__(self,payload): self.payload=payload
    def raise_for_status(self): pass
    def json(self): return self.payload

class FakeSession:
    def __init__(self): self.calls=[]
    def get(self,url,params,timeout):
        self.calls.append(dict(params))
        page=params["page"]
        if page==1:
            return FakeResponse([{"pages":2,"page":1},[
                {"countryiso3code":"IND","country":{"value":"India"},"date":"2020","value":10.0}
            ]])
        return FakeResponse([{"pages":2,"page":2},[
            {"countryiso3code":"IND","country":{"value":"India"},"date":"2021","value":12.0}
        ]])

class FetchIndicatorTests(unittest.TestCase):
    def test_fetches_all_pages_and_normalizes_rows(self):
        session=FakeSession()
        result=fetch_indicator("TEST.CODE","test_metric",2020,2021,session)
        self.assertEqual(len(session.calls),2)
        self.assertEqual(result["year"].tolist(),[2020,2021])
        self.assertEqual(result["value"].tolist(),[10.0,12.0])
        self.assertEqual(result["indicator"].unique().tolist(),["test_metric"])

if __name__=="__main__":
    unittest.main()
