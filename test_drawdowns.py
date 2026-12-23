import unittest
import copy
from decimal import Decimal
from drawdowns import analyze

class TestAudit(unittest.TestCase):
    def runit(self,*vals):
        return analyze({"observations":[{"date":f"2026-01-{i:02d}","value":v} for i,v in enumerate(vals,1)]})
    def test_completed(self):
        a=self.runit(100,80,60,100)
        e=a["episodes"][0];self.assertEqual(e["depth"],Decimal("-.4"));self.assertTrue(e["recovered"]);self.assertEqual(e["days_underwater"],3)
    def test_ongoing(self):
        e=self.runit(100,95,98)["episodes"][0];self.assertFalse(e["recovered"]);self.assertIsNone(e["days_from_trough_to_recovery"])
    def test_no_loss(self):self.assertEqual(self.runit(100,100,105)["episodes"],[])
    def test_repeated_peak(self):
        e=self.runit(100,100,80,101)["episodes"][0];self.assertEqual(e["peak_date"],"2026-01-02")
    def test_multiple(self):
        a=self.runit(100,90,110,80,120,100);self.assertEqual(len(a["episodes"]),3);self.assertEqual(a["max_drawdown"],Decimal(80)/110-1)
    def test_zero(self):
        with self.assertRaises(ValueError):self.runit(100,0)
    def test_duplicate(self):
        with self.assertRaises(ValueError):analyze({"observations":[{"date":"2026-01-01","value":100}]*2})

if __name__ == "__main__":
    unittest.main()
