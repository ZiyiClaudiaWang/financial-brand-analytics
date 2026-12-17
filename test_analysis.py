import unittest
import pandas as pd
from analyze import ROOT, scan


class LandscapeTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.counts = pd.read_csv(ROOT / "inputs/counts.csv")
        cls.results = scan(cls.counts)

    def test_design(self):
        r = self.results
        self.assertEqual(len(r), 30 * 8 * 6)
        self.assertEqual(r.p.isna().sum(), 44)
        self.assertEqual((r.holm_p < .05).sum(), 120)
        self.assertEqual(r.priority.sum(), 117)
        self.assertEqual(r[r.priority].brand.nunique(), 23)
        self.assertTrue((r.dropna().holm_p >= r.dropna().p).all())

    def test_current_use(self):
        r = self.results
        gaps = r[(r.metric == "Current_use") & (r["first"] == "Gen Z") &
                 (r.second == "Baby Boomers")].set_index("brand").gap_pp
        self.assertAlmostEqual(gaps["Cash App"], 40.48, places=2)
        self.assertAlmostEqual(gaps["Visa"], -20.86, places=2)

    def test_duplicates(self):
        with self.assertRaises(ValueError):
            scan(pd.concat([self.counts, self.counts.iloc[:1]]))
