import unittest
from io import BytesIO
from trace import candidates, relative_error_bp

from example import workbook
from excel_reader import _column_letter, read_sheet
from exposure import by_asset, futures_overlay
from look_through import leaves, review
from matching import suggest
from openpyxl import load_workbook
from report import issue


class WorkbookChecks(unittest.TestCase):
    def setUp(self):
        self.sheet = workbook().active

    def test_excel_round_trip(self):
        data = BytesIO()
        self.sheet.parent.save(data)
        data.seek(0)
        checks = review(read_sheet(load_workbook(data).active))
        self.assertEqual([c.gap for c in checks], [0, 0, -1000, 1000])
        self.assertEqual(checks[2].source, "Valuation!D8")
        self.assertEqual(checks[2].cells, "Valuation!D9, Valuation!D10")
        self.assertAlmostEqual(checks[2].bp, 10000 / 30)

    def test_column_moved(self):
        self.sheet.insert_cols(1, 24)
        self.assertEqual(_column_letter(28), "AB")
        self.assertEqual(review(read_sheet(self.sheet))[2].source, "Valuation!AB8")

    def test_reject_ambiguous_headers(self):
        self.sheet["F3"] = "Market value"
        with self.assertRaises(ValueError):
            read_sheet(self.sheet)

    def test_bad_cells(self):
        for cell, value in [("E5", 1.2), ("D4", "not a price"), ("D6", None), ("D7", "1,2")]:
            sheet = workbook().active
            sheet[cell] = value
            with self.subTest(cell=cell), self.assertRaises(ValueError):
                read_sheet(sheet)

    def test_cycle(self):
        self.sheet["B8"] = "Root"
        with self.assertRaisesRegex(ValueError, "Circular"):
            review(read_sheet(self.sheet))

    def test_typo_requires_review(self):
        self.assertEqual(suggest("Orchrd", ["Orchard", "North"])[0][1], "Orchard")
        self.sheet["B8"] = "Orchrd"
        with self.assertRaisesRegex(ValueError, "Missing"):
            review(read_sheet(self.sheet))

    def test_parent_and_child(self):
        rows = [dict(id="A", gbp=400), dict(id="B", gbp=600)]
        self.assertEqual(candidates(rows, 1000, {"B": {"A"}}), [])

    def test_exposure(self):
        totals = by_asset(leaves(read_sheet(self.sheet)))
        self.assertEqual(totals, {"Cash": 20000, "Bond": 32000, "Equity": 48000})
        risk = futures_overlay(totals["Equity"], -2, 1000, 5, 1500)
        self.assertEqual(risk["Net equity notional"], 38000)
        self.assertEqual(sum(totals.values()), 100000)

    def test_display(self):
        self.assertEqual(relative_error_bp(99, 100), 100)
        check = review(read_sheet(self.sheet))[2]
        self.assertNotIn("<script>", issue(check._replace(path="<script>")))

    def test_candidate_amounts_keep_pence(self):
        rows = [dict(id="A", gbp="3.25"), dict(id="B", gbp="6.75")]
        self.assertEqual(candidates(rows, 10), [["A", "B"]])
        self.assertEqual(candidates(rows, 9), [])
