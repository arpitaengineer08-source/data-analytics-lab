import sys, unittest
from pathlib import Path
import pandas as pd
sys.path.insert(0, str(Path(__file__).resolve().parents[1]/"src"))
from analyze import build_inventory_risk

class InventoryTests(unittest.TestCase):
    def test_reorder_point_and_shortfall(self):
        products = pd.DataFrame([{"sku":"A","category":"Home","unit_price":10,"lead_time_days":5,"on_hand":10}])
        demand = pd.DataFrame({"sku":["A"]*4,"units_sold":[10,10,10,10]})
        result = build_inventory_risk(products,demand)
        self.assertAlmostEqual(result.iloc[0].reorder_point,50)
        self.assertEqual(result.iloc[0].estimated_shortfall_units,40)
    def test_stock_above_reorder_point(self):
        products = pd.DataFrame([{"sku":"B","category":"Tech","unit_price":20,"lead_time_days":2,"on_hand":100}])
        demand = pd.DataFrame({"sku":["B"]*3,"units_sold":[5,5,5]})
        result = build_inventory_risk(products,demand)
        self.assertEqual(result.iloc[0].estimated_shortfall_units,0)

if __name__=="__main__": unittest.main()
