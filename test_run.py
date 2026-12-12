import csv
import unittest

from run import reconcile


class Tests(unittest.TestCase):
    def setUp(self):
        with open("holdings.csv") as f:
            self.rows = list(csv.DictReader(f))

    def test_offset(self):
        r = reconcile(self.rows)
        self.assertEqual([x[4] for x in r], [0, 0, -1000, 1000])
        self.assertEqual(r[2][-1], "06,07")
        self.rows[6]["gbp"] = "13000"
        self.rows[7]["gbp"] = "30000"
        self.assertTrue(all(x[4] == 0 for x in reconcile(self.rows)))

    def test_reject(self):
        for key, v in [("id", "01"), ("item", "ROOT"), ("gbp", ""), ("parent", "orphan")]:
            with self.subTest(key=key), self.assertRaises(ValueError):
                reconcile(self.rows[:-1] + [dict(self.rows[-1], **{key: v})])

    def test_ambiguous(self):
        from trace import candidates

        rows = [dict(id="A", gbp=400), dict(id="B", gbp=600), dict(id="C", gbp=1000)]
        self.assertEqual(candidates(rows, -1000), [["C"], ["A", "B"]])
        with self.assertRaises(ValueError):
            candidates(rows * 6, 1000)
